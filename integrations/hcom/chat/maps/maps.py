"""maps — thin hcom adapter for the MAPSL runtime.

MAPSL (local clone, default ~/Projects/MAPSL) owns the operating method and the
canonical task store. This adapter only:

* calls `python -m runtime.cli` (the clone's .venv) for every task-truth change;
* sends MAPS-headed hcom messages so the right agent wakes up;
* keeps coordination facts MAPSL leaves to the operator: role binding,
  dispatch assignments, progress notes, the mission note;
* writes handoff / decision / friction records in MAPSL's formats, in the
  repo-native locations when the project is a MAPSL-style repo.

Project: $MAPS_PROJECT, else the nearest folder above cwd holding `.maps/`,
else your home folder. Identity: --as NAME, else $MAPS_AGENT (set by hcom).
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTOCOL = HERE / "PROTOCOL.md"
MISSION_TEMPLATE = HERE / "templates" / "mission.md"
MAPSL_ROOT = Path(os.environ.get("MAPSL_ROOT") or Path.home() / "Projects" / "MAPSL")
HCOM = shutil.which("hcom") or str(Path.home() / ".local" / "bin" / "hcom.exe")
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
CONTROL = Path(os.environ.get("MAPS_CONTROL") or Path.home() / "Projects" / "_control")
PROJECTS = CONTROL.parent
REGISTRY = Path.home() / ".maps" / "projects.json"

HUMAN = "bigboss"
ROLES = ("LEAD", "WORKER", "REVIEWER")
RISKS = {"low": "LOW", "medium": "MEDIUM", "high": "HIGH"}
TYPES = ("ARCHITECTURE", "IMPLEMENTATION", "MAINTENANCE", "PLANNING", "REPAIR", "RESEARCH", "REVIEW")
REVIEW_FOR_RISK = {"LOW": "OWNER_CHECK", "MEDIUM": "INDEPENDENT_REVIEW", "HIGH": "INDEPENDENT_REVIEW"}
VERDICTS = {"approved": "APPROVED", "changes": "CHANGES_REQUESTED", "blocked": "BLOCKED"}
CHECKPOINTS = ("CONTINUE", "CHANGE", "CUT_SCOPE", "RESEARCH", "STOP")
FRICTION_CLASSES = ("operator-request", "recurring-stall", "tool-gap", "drift", "process-gap")
LEASE = 1800
PLACEHOLDER = re.compile(r"<[^<>\n]{3,}>")


class MapsError(Exception):
    pass


def now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def today():
    return dt.date.today().isoformat()


def ago(ts):
    try:
        t = dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
        mins = (dt.datetime.now(dt.timezone.utc) - t).total_seconds() / 60
    except (TypeError, ValueError):
        return "?"
    if mins < 1:
        return "just now"
    if mins < 60:
        return f"{int(mins)}m ago"
    if mins < 1440:
        return f"{int(mins // 60)}h ago"
    return f"{int(mins // 1440)}d ago"


def slugify(text, n=40):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:n].rstrip("-") or "item"


def norm_tid(tid):
    m = re.fullmatch(r"(?i)\s*(?:task-?|t-?)?0*(\d+)\s*", str(tid or ""))
    if not m:
        raise MapsError(f"bad task id '{tid}' (use TASK-0001 or 1)")
    return f"TASK-{int(m.group(1)):04d}"


# ---------------------------------------------------------------- MAPSL runtime

def runtime_python():
    for p in (MAPSL_ROOT / ".venv" / "Scripts" / "python.exe", MAPSL_ROOT / ".venv" / "bin" / "python"):
        if p.exists():
            return str(p)
    raise MapsError(f"MAPSL runtime not installed: expected {MAPSL_ROOT}\\.venv "
                    "(see docs/FRESH_INSTALL.md in the MAPSL clone)")


def runtime(project, *args, check=False):
    """Run `python -m runtime.cli --db <project db> ...` and return its JSON."""
    p = subprocess.run([runtime_python(), "-m", "runtime.cli", "--db", str(project.db), *args],
                       cwd=MAPSL_ROOT, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=120, creationflags=NO_WINDOW)
    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        raise MapsError(f"MAPSL runtime error: {(p.stderr or p.stdout).strip()[-600:]}")
    if check and not out.get("ok", True):
        raise MapsError(f"MAPSL {out.get('code')}: {out.get('message')}")
    return out


# ---------------------------------------------------------------- project

def load_registry():
    try:
        paths = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        paths = []
    home = str(Path.home())
    return [home] + [p for p in paths if p != home and Path(p, ".maps").is_dir()]


def register_project(root):
    paths = load_registry()
    if str(root) not in paths:
        paths.append(str(root))
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY.write_text(json.dumps(paths[1:], indent=1), encoding="utf-8")


def find_root(start=None):
    if os.environ.get("MAPS_PROJECT"):
        return Path(os.environ["MAPS_PROJECT"]).resolve()
    p = Path(start or os.getcwd()).resolve()
    for d in (p, *p.parents):
        if (d / ".maps").is_dir():
            return d
    return Path.home()


class Project:
    def __init__(self, root=None):
        self.root = Path(root).resolve() if root else find_root()
        self.state = self.root / ".maps" / "state"
        self.state.mkdir(parents=True, exist_ok=True)
        (self.state / "contracts").mkdir(exist_ok=True)
        self.db = self.state / "maps.db"
        self.name = self.root.name if self.root != Path.home() else "home"
        # MAPSL-style repo: write records where its AGENTS.md expects them.
        self.repo_mode = (self.root / "AGENTS.md").is_file() and (self.root / "work" / "handoffs" / "README.md").is_file()
        # Standard layout (Projects/_control/LAYOUT.md): the mission is a committed record.
        self.standard = not self.repo_mode and (self.root / ".maps" / "roadmap.md").is_file()
        self.mission = (self.root / ".maps" / "MISSION.md") if self.standard else self.state / "MISSION.md"
        self.current = self.root / ".maps" / "CURRENT.md"
        # Continuity records: committed in normal projects; kept out of the MAPSL repo's tree.
        notes_base = self.state if self.repo_mode else self.root / ".maps"
        self.tasklogs = (self.state / "tasklogs") if self.repo_mode else self.root / ".maps" / "tasks"
        self.journal = notes_base / "SESSION_LOG.md"
        self.insights = self.root / ".maps" / "insights"   # repo mode uses MAPSL's scripts/emergence.py instead
        self.responsibility = self.root / ".maps" / "RESPONSIBILITY.md"
        base = self.root / "work" if self.repo_mode else self.root / ".maps"
        self.handoffs = base / "handoffs"
        self.register = self.handoffs / "README.md"
        self.decisions = base / "decisions"
        self.friction = (base / "coordination" / "FRICTION_LOG.md") if self.repo_mode else base / "FRICTION_LOG.md"
        if not self.db.exists():
            runtime(self, "init", check=True)
        self.coord = sqlite3.connect(self.state / "coordination.db", timeout=15)
        self.coord.row_factory = sqlite3.Row
        self.coord.executescript("""
        CREATE TABLE IF NOT EXISTS roles(name TEXT PRIMARY KEY, role TEXT, set_by TEXT, set_at TEXT);
        CREATE TABLE IF NOT EXISTS assignments(task_id TEXT PRIMARY KEY, agent TEXT, by TEXT, at TEXT, brief TEXT);
        CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, task_id TEXT, agent TEXT, at TEXT, text TEXT);
        CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, at TEXT, actor TEXT, kind TEXT, subject TEXT, detail TEXT);
        CREATE TABLE IF NOT EXISTS alerts(key TEXT PRIMARY KEY, at TEXT, text TEXT);
        """)

    # coordination helpers
    def q(self, sql, *a):
        return self.coord.execute(sql, a).fetchall()

    def log(self, actor, kind, subject, detail=""):
        self.coord.execute("INSERT INTO events(at,actor,kind,subject,detail) VALUES(?,?,?,?,?)",
                           (now(), actor, kind, subject, detail))
        self.coord.commit()
        if re.fullmatch(r"TASK-\d+", str(subject)):
            self.tasklog(subject, f"{actor} · {kind.replace('task.', '')}" + (f": {detail}" if detail else ""))

    def tasklog_path(self, tid):
        return self.tasklogs / f"{tid}.md"

    def tasklog(self, tid, line):
        """Append-only working log per task: the first thing a successor reads."""
        f = self.tasklog_path(tid)
        if not f.exists():
            self.tasklogs.mkdir(parents=True, exist_ok=True)
            title = next((t["title"] for t in self.tasks() if t["task_id"] == tid), "")
            f.write_text(f"# {tid} — {title}\n\nWorking log (append-only): claims, save points, submissions, reviews, "
                         f"handoffs. Whoever picks this task up reads this first. Contract: `maps task show {tid}`.\n\n",
                         encoding="utf-8")
        stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
        text = " ".join(str(line).split()) if "\n" not in str(line) else str(line).strip().replace("\n", "\n  ")
        with f.open("a", encoding="utf-8") as fh:
            fh.write(f"- {stamp} {text}\n")

    def roles(self):
        return {r["name"]: r["role"] for r in self.q("SELECT name, role FROM roles")}

    def role_of(self, name):
        return self.roles().get(name)

    def leads(self):
        return [n for n, r in self.roles().items() if r == "LEAD"]

    def assignment(self, tid):
        r = self.q("SELECT * FROM assignments WHERE task_id=?", tid)
        return r[0] if r else None

    def rel(self, path):
        try:
            return str(Path(path).resolve().relative_to(self.root)).replace("\\", "/")
        except ValueError:
            return str(path)

    # read-only projection of canonical task truth (a derived view, never written)
    def tasks(self):
        if not self.db.exists():
            return []
        c = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True, timeout=15)
        c.row_factory = sqlite3.Row
        rows = [dict(r) for r in c.execute(
            "SELECT task_id, title, status, agi_status, owner, risk, review_required, claimed_by, "
            "lease_expires_at, heartbeat_at, updated_at FROM tasks ORDER BY task_id")]
        c.close()
        nowz = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for t in rows:
            exp = t.get("lease_expires_at")
            t["stale"] = bool(t["status"] == "ACTIVE" and exp and exp < nowz)
        return rows


# ---------------------------------------------------------------- hcom

def hcom(args, stdin=None):
    try:
        p = subprocess.run([HCOM, *args], input=stdin, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=20, creationflags=NO_WINDOW)
        return p.returncode, p.stdout
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""


def live_agents():
    code, out = hcom(["list", "--json"])
    try:
        agents = json.loads(out) if code == 0 else []
    except json.JSONDecodeError:
        agents = []
    return [a for a in agents if a.get("status") != "inactive"]


def team_live(pr):
    roles = pr.roles()
    return [a["name"] for a in live_agents() if a["name"] in roles]


def notify(actor, targets, text, intent="inform"):
    """MAPS-headed hcom message. Never fatal: canonical state is already saved."""
    live = {a["name"] for a in live_agents()}
    targets = [t for t in dict.fromkeys(targets) if t and t != actor and (t in live or t == HUMAN)]
    if not targets:
        return
    sender = ["-b"] if actor == HUMAN else ["--name", actor] if actor in live else ["--from", "maps"]
    code, _ = hcom(["send", *sender, *[f"@{t}" for t in targets], "--intent", intent], stdin=text)
    if code != 0:
        print("(note: hcom message not delivered; state is saved)", file=sys.stderr)


def set_role_hint(pr, name, role):
    hint = (f"[MAPS role: {role} on project '{pr.name}' ({pr.root}). Role brief: {CONTROL / 'agents' / (role + '.md')}. "
            f"Board: `maps status`.]" if role else "")
    hcom(["config", "-i", name, "hints", hint])


def actor_of(a):
    who = getattr(a, "as_", None) or os.environ.get("MAPS_AGENT")
    if not who:
        raise MapsError("who are you? pass --as NAME (agents: your hcom name)")
    return who


def require_lead(pr, actor):
    if actor != HUMAN and actor not in pr.leads():
        raise MapsError(f"only the LEAD or bigboss can do that (you are {pr.role_of(actor) or 'unbound'})")


# ---------------------------------------------------------------- roles & mission

def set_role(pr, name, role, actor=HUMAN, announce=True):
    if role == "LEAD":
        for old in pr.leads():
            if old != name:
                pr.coord.execute("UPDATE roles SET role='WORKER', set_by=?, set_at=? WHERE name=?", (actor, now(), old))
                set_role_hint(pr, old, "WORKER")
    pr.coord.execute("INSERT INTO roles VALUES(?,?,?,?) ON CONFLICT(name) DO UPDATE SET "
                     "role=excluded.role, set_by=excluded.set_by, set_at=excluded.set_at", (name, role, actor, now()))
    pr.coord.commit()
    set_role_hint(pr, name, role)
    pr.log(actor, "role", name, role)
    if announce:
        notify(actor, [name], f"MAPS ROLE — @{name} is now {role} on project '{pr.name}' ({pr.root}). "
                              "Read `maps protocol` if you haven't, then `maps status`. Ack via hcom.")


def clear_role(pr, name):
    pr.coord.execute("DELETE FROM roles WHERE name=?", (name,))
    pr.coord.commit()
    set_role_hint(pr, name, None)


def auto_roles(pr, live):
    """Convenience default so a fresh team works: oldest Claude leads, others work.
    bigboss rebinds any time; never overrides a live LEAD."""
    ordered = sorted(live, key=lambda a: a.get("created_at") or 0)
    roles = pr.roles()
    changed = {}
    if ordered and not any(roles.get(a["name"]) == "LEAD" for a in ordered):
        pick = next((a["name"] for a in ordered if a.get("tool") == "claude" and roles.get(a["name"]) in (None, "LEAD")), None) \
            or next((a["name"] for a in ordered if a["name"] not in roles), None)
        if pick:
            set_role(pr, pick, "LEAD", "maps-default")
            changed[pick] = "LEAD"
    roles = pr.roles()
    for a in ordered:
        if a["name"] not in roles:
            set_role(pr, a["name"], "WORKER", "maps-default")
            changed[a["name"]] = "WORKER"
    return changed


def mission_objective(pr):
    if not pr.mission.exists():
        return None
    text = pr.mission.read_text(encoding="utf-8")
    m = re.search(r"^## Objective\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return (m.group(1).strip() if m else None) or None


def mission_set(pr, objective, actor=HUMAN):
    if pr.mission.exists():
        pr.mission.rename(pr.state / f"MISSION.{dt.datetime.now():%Y%m%d-%H%M%S}.md")
    text = MISSION_TEMPLATE.read_text(encoding="utf-8").replace("{date}", today()).replace("{objective}", objective.strip())
    pr.mission.write_text(text, encoding="utf-8")
    pr.log(actor, "mission", "MISSION.md", objective.strip()[:200])
    authority = (f"This project's own AGENTS.md ({pr.root / 'AGENTS.md'}) governs work inside it."
                 if (pr.root / "AGENTS.md").exists() else "")
    notify(actor, pr.leads(),
           f"MAPS MISSION — project '{pr.name}' ({pr.root}). Objective from bigboss:\n\n{objective.strip()}\n\n"
           f"You are LEAD (orchestration operator). Apply MAPSL Project Bootstrap "
           f"({MAPSL_ROOT / 'playbook' / 'PROJECT_BOOTSTRAP.md'}): inspect reality, define DONE + final proof, set the "
           f"envelope, plan backward, challenge once, then fill {pr.mission}"
           + (f", the roadmap, the AGENTS.md placeholders and {pr.current}" if pr.standard else "")
           + f". Your brief: {CONTROL / 'agents' / 'LEAD.md'}. Send bigboss a short summary, and execute "
           f"without waiting for routine approval. {authority} Ack via hcom.",
           intent="request")


def project_new(name, git=True):
    """Copy Projects/_control/project-template to Projects/NAME, fill placeholders, git init, register a board."""
    if not name or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", name):
        raise MapsError("project name: letters, digits, . _ - (must start with a letter or digit), max 64")
    tpl = CONTROL / "project-template"
    if not tpl.is_dir():
        raise MapsError(f"no template at {tpl}")
    dest = PROJECTS / name
    if dest.exists():
        raise MapsError(f"{dest} already exists - use `maps init {dest}` to adopt it")
    shutil.copytree(tpl, dest)
    for f in dest.rglob("*"):
        if f.is_file() and f.name != ".gitkeep":
            try:
                t = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if "{{" in t:
                f.write_text(t.replace("{{NAME}}", name).replace("{{DATE}}", today()), encoding="utf-8")
    pr = Project(dest)
    register_project(pr.root)
    msg = f"Project '{name}' created at {dest} (standard layout, MAPSL board ready)."
    if git and shutil.which("git"):
        r = subprocess.run(["git", "init", "-q", "-b", "main"], cwd=dest, capture_output=True, text=True)
        msg += (" git initialized (no commit yet: git user.name/email aren't set)." if r.returncode == 0
                else f" git init failed: {r.stderr.strip()}")
    return msg + " Next: set a mission for it."


# ---------------------------------------------------------------- continuity: save / resume / watch

SUCCESSION_MIN = int(os.environ.get("MAPS_SUCCESSION_MIN") or 15)  # bigboss-authorized 2026-12-06
STALE_REQUEST_MIN = 10      # an idle agent that hasn't answered a request for this long may be out of tokens
CONTEXT_WARN = 0.80         # context fill that triggers a "save now" nudge (where the window is known)


def save_point(pr, actor, did, nxt, task=None, blocker=None):
    """Append a save point to the session log (and the task log); renews the lease if you hold the task."""
    mine = [t for t in pr.tasks() if t["status"] == "ACTIVE" and t.get("claimed_by") == actor]
    tid = norm_tid(task) if task else (mine[0]["task_id"] if len(mine) == 1 else None)
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    role = pr.role_of(actor) or "unbound"
    entry = [f"## {stamp} — {actor} ({role})", f"- Did: {did}", f"- Next: {nxt}"]
    if tid:
        entry.append(f"- Task: {tid} (log: {pr.rel(pr.tasklog_path(tid))})")
    if blocker:
        entry.append(f"- Blocker: {blocker}")
    if not pr.journal.exists():
        pr.journal.parent.mkdir(parents=True, exist_ok=True)
        pr.journal.write_text(f"# Session log — {pr.name}\n\nAppend-only save points (`maps save`). Newest at the "
                              "bottom. `maps resume` shows the latest ones.\n\n", encoding="utf-8")
    with pr.journal.open("a", encoding="utf-8") as fh:
        fh.write("\n".join(entry) + "\n\n")
    out = [f"save point written: {pr.journal}"]
    if tid:
        pr.log(actor, "task.save", tid, f"did: {did} | next: {nxt}" + (f" | blocker: {blocker}" if blocker else ""))
        t = next((t for t in pr.tasks() if t["task_id"] == tid), None)
        if t and t["status"] == "ACTIVE" and t.get("claimed_by") == actor:
            runtime(pr, "heartbeat", tid, actor, "--lease-seconds", str(LEASE))
            out.append(f"{tid} lease renewed ({LEASE // 60} min)")
    else:
        pr.log(actor, "save", "-", f"did: {did} | next: {nxt}")
    if role == "LEAD":
        out.append(f"LEAD: if the overall next action changed, update {pr.current}")
    return "\n".join(out)


def journal_tail(pr, n=3):
    if not pr.journal.exists():
        return []
    parts = re.split(r"(?m)^(?=## \d{4}-)", pr.journal.read_text(encoding="utf-8"))
    return [x.strip() for x in parts if x.startswith("## ")][-n:]


def tasklog_tail(pr, tid, n=8):
    f = pr.tasklog_path(tid)
    if not f.exists():
        return []
    return [l for l in f.read_text(encoding="utf-8").splitlines() if l.startswith("- ")][-n:]


def resume_text(pr, me):
    """Everything an agent (or a fresh replacement) needs to pick up where the team left off."""
    L = [f"=== RESUME — project '{pr.name}' ({pr.root}) — you are {me or '?'}"
         f" ({pr.role_of(me) or 'no role on this board'}) ==="]
    if (pr.root / "AGENTS.md").exists():
        L.append(f"Project rules: {pr.root / 'AGENTS.md'}")
    L.append(f"Mission: {mission_objective(pr) or '(none set)'}  [{pr.mission}]")
    if pr.current.exists():
        cur = [l for l in pr.current.read_text(encoding="utf-8").splitlines() if l.strip()][:25]
        L += ["", f"--- CURRENT ({pr.current})", *cur]
    tasks = pr.tasks()
    asg = {r["task_id"]: dict(r) for r in pr.q("SELECT * FROM assignments")}
    mine, lost = [], []
    for t in tasks:
        if t["status"] == "DONE":
            continue
        owner = asg.get(t["task_id"], {})
        owner = owner["agent"] if owner else None
        if t.get("claimed_by") == me or owner == me:
            if owner and owner != me:
                lost.append(t)
            else:
                mine.append(t)
    L += ["", "--- YOUR WORK"]
    if not mine:
        L.append("(nothing claimed or assigned to you)")
    for t in mine:
        stale = " — LEASE EXPIRED: re-claim it with `maps task claim` before continuing" if t.get("stale") else ""
        L.append(f"{t['task_id']} {t['status']}: {t['title']}{stale}")
        L += ["    " + l for l in tasklog_tail(pr, t["task_id"])]
    claimed_before = {r["subject"] for r in pr.q("SELECT DISTINCT subject FROM events WHERE kind='task.claim' AND actor=?", me)}
    seen = {t["task_id"] for t in mine + lost}
    lost += [t for t in tasks if t["task_id"] in claimed_before and t["task_id"] not in seen and t["status"] != "DONE"]
    for t in lost:
        now_with = t.get("claimed_by") or (asg.get(t["task_id"]) or {}).get("agent") or "someone else"
        L.append(f"{t['task_id']} was yours but is now with {now_with}: hands off, don't edit its files. "
                 f"Tell the LEAD anything not in its log ({pr.tasklog_path(t['task_id'])}).")
    inbox = [h for h in handoff_rows(pr) if h["status"] in ("OPEN", "ACKNOWLEDGED")
             and handoff_meta(Path(h["path"]).read_text(encoding="utf-8"), "To") == me] if pr.register.exists() else []
    for h in inbox:
        L.append(f"Handoff for you: {h['id']} ({h['status']}) {h['path']}")
    if pr.role_of(me) in ("LEAD", "REVIEWER") or me == HUMAN:
        rv = [t for t in tasks if t["status"] == "READY_FOR_REVIEW"]
        st = [t for t in tasks if t.get("stale")]
        if rv:
            L.append("Waiting for review: " + ", ".join(f"{t['task_id']} ({t['title']})" for t in rv))
        if st:
            L.append("STALLED (lease expired — owner may be out of tokens): " +
                     ", ".join(f"{t['task_id']} by {t['claimed_by']}" for t in st))
    tail = journal_tail(pr)
    if tail:
        L += ["", f"--- LAST SAVE POINTS ({pr.journal})", *tail]
    L += ["", "--- DO NOW",
          "1. Ack via hcom that you're back (one line). 2. Continue your task from its log, or ask the LEAD for work.",
          "3. Write a save point at every milestone: `maps save \"did\" --next \"next\"`."]
    return "\n".join(L)


def alert_once(pr, key, targets, text):
    if pr.q("SELECT 1 FROM alerts WHERE key=?", key):
        return False
    pr.coord.execute("INSERT INTO alerts VALUES(?,?,?)", (key, now(), text[:500]))
    pr.coord.commit()
    notify("maps-watch", targets, text, intent="request")
    return True


def unanswered_since(events, name):
    """Timestamp of the latest request to `name` that it hasn't answered since, or None."""
    reqs = [e for e in events if e["data"].get("intent") == "request" and name in (e["data"].get("mentions") or [])
            and e["data"].get("from") != name]
    if not reqs:
        return None
    last = reqs[-1]
    if any(e["id"] > last["id"] and e["data"].get("from") == name for e in events):
        return None
    return dt.datetime.fromisoformat(last["ts"])


def standin_from_map(pr):
    """LEAD stand-in named in .maps/RESPONSIBILITY.md (Roles table), if any."""
    f = pr.responsibility
    if not f.exists():
        return None
    for line in f.read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].upper() == "LEAD":
            m = re.match(r"@?([A-Za-z0-9_-]+)", cells[2])
            if m and m.group(1).lower() not in ("name", "none"):
                return m.group(1)
    return None


def lead_down(pr, lead, by_name, events, nowt):
    """Why the LEAD looks out (gone, or idle and not answering), or None if it seems fine."""
    ag = by_name.get(lead)
    if not ag:
        return "is not running in hcom"
    if ag.get("status") == "listening":
        since = unanswered_since(events, lead)
        if since and (nowt - since).total_seconds() >= STALE_REQUEST_MIN * 60:
            return f"has not answered a request for {int((nowt - since).total_seconds() // 60)} min (likely out of tokens)"
    return None


def pick_successor(pr, lead, by_name, events, nowt):
    def ok(n):
        return n in by_name and n != lead and not lead_down(pr, n, by_name, events, nowt)
    named = standin_from_map(pr)
    if named and ok(named):
        return named, "named stand-in in RESPONSIBILITY.md"
    roles = pr.roles()
    lead_tool = by_name.get(lead, {}).get("tool") or toolof_hint(lead)
    cands = [n for n in by_name if ok(n)]
    rank = {"WORKER": 0, "REVIEWER": 1, None: 2}
    cands.sort(key=lambda n: (by_name[n].get("tool") == lead_tool, rank.get(roles.get(n), 2),
                              by_name[n].get("created_at") or 0))
    if not cands:
        return None, ""
    other = lead_tool and by_name[cands[0]].get("tool") != lead_tool
    return cands[0], "live teammate" + (" on the other tool" if other else "")


def toolof_hint(name):
    """Tool of a stopped agent, from `hcom list --stopped` ("  name (tool) 2h ago ...")."""
    code, out = hcom(["list", "--stopped", "--all"])
    m = re.search(rf"^\s*{re.escape(name)} \((\w+)\)", out or "", re.M)
    return m.group(1) if m else None


def succession(pr, by_name, events, nowt, sent):
    """Automatic LEAD succession: a LEAD that stays down for SUCCESSION_MIN is replaced by its stand-in."""
    leads = pr.leads()
    open_tasks = [t for t in pr.tasks() if t["status"] != "DONE"]
    if not leads or not (open_tasks or mission_objective(pr)):
        pr.coord.execute("DELETE FROM alerts WHERE key LIKE 'leaddown:%'")
        pr.coord.commit()
        return
    lead = leads[0]
    why = lead_down(pr, lead, by_name, events, nowt)
    key = f"leaddown:{lead}"
    if not why:
        pr.coord.execute("DELETE FROM alerts WHERE key LIKE 'leaddown:%' OR key LIKE 'nolead:%' OR key LIKE 'nosucc:%'")
        pr.coord.commit()
        return
    row = pr.q("SELECT at FROM alerts WHERE key=?", key)
    if not row:
        # First sighting: start the clock and tell bigboss what will happen.
        nxt, how = pick_successor(pr, lead, by_name, events, nowt)
        alert_once(pr, key, [HUMAN, *([nxt] if nxt else [])],
                   f"MAPS LEAD DOWN — project '{pr.name}': LEAD {lead} {why}. If it's still down in {SUCCESSION_MIN} min, "
                   + (f"{nxt} ({how}) takes over as LEAD automatically" if nxt else "no teammate is available to take over")
                   + ". To decide yourself, change roles in the chat window now.")
        sent.append(key)
        return
    started = dt.datetime.fromisoformat(row[0]["at"].replace("Z", "+00:00"))
    if started.tzinfo is None:
        started = started.replace(tzinfo=dt.timezone.utc)
    if (nowt - started).total_seconds() < SUCCESSION_MIN * 60:
        return
    nxt, how = pick_successor(pr, lead, by_name, events, nowt)
    if not nxt:
        if alert_once(pr, f"nosucc:{lead}", [HUMAN], f"MAPS NO LEAD — project '{pr.name}': LEAD {lead} has been down "
                      f"{SUCCESSION_MIN}+ min and no live teammate can take over. Launch an agent or relaunch {lead}."):
            sent.append(f"nosucc:{lead}")
        return
    set_role(pr, nxt, "LEAD", actor="maps-watch", announce=False)   # demotes the old LEAD to WORKER
    pr.log("maps-watch", "succession", nxt, f"{lead} {why}; {nxt} promoted after {SUCCESSION_MIN} min ({how})")
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    if not pr.journal.exists():
        pr.journal.parent.mkdir(parents=True, exist_ok=True)
        pr.journal.write_text(f"# Session log — {pr.name}\n\n", encoding="utf-8")
    with pr.journal.open("a", encoding="utf-8") as fh:
        fh.write(f"## {stamp} — maps-watch (succession)\n- Did: {nxt} became LEAD; {lead} {why} for "
                 f"{SUCCESSION_MIN}+ min ({how}). {lead} is now WORKER.\n- Next: {nxt} runs `maps resume` and "
                 f"continues from CURRENT.md.\n\n")
    pr.coord.execute("DELETE FROM alerts WHERE key LIKE 'leaddown:%' OR key LIKE 'nolead:%'")
    pr.coord.commit()
    notify("maps-watch", [nxt], f"MAPS SUCCESSION — @{nxt}, you are now LEAD on project '{pr.name}' ({pr.root}). "
           f"{lead} {why} for {SUCCESSION_MIN}+ min. Read {CONTROL / 'agents' / 'LEAD.md'}, run `maps resume`, read "
           f".maps/CURRENT.md and MISSION.md, check stalled tasks, then carry on. Ack via hcom.", intent="request")
    notify("maps-watch", [HUMAN], f"MAPS SUCCESSION — project '{pr.name}': {nxt} took over as LEAD ({how}); "
           f"{lead} {why} for {SUCCESSION_MIN}+ min and is now WORKER. Change it back any time from the chat window.")
    notify("maps-watch", [lead], f"MAPS ROLE — @{lead}: while you were out, {nxt} took over as LEAD on '{pr.name}'. "
           f"You are WORKER now. Run `maps resume`, tell {nxt} anything not in CURRENT.md, and don't act as LEAD.")
    sent.append(f"succession:{lead}->{nxt}")


def watch_once(projects=None, live=None):
    """One pass of the stall / out-of-tokens watcher. Safe to run often: each alert is sent once."""
    live = live if live is not None else live_agents()
    by_name = {a["name"]: a for a in live}
    sent = []
    code, out = hcom(["events", "--type", "message", "--last", "300", "--full"])
    events = [json.loads(l) for l in out.splitlines() if l.startswith("{")] if code == 0 else []
    nowt = dt.datetime.now(dt.timezone.utc)
    roots = projects or load_registry()
    prs = [Project(r) for r in roots]
    all_leads = set()
    for pr in prs:
        leads = pr.leads()
        all_leads |= set(leads)
        live_leads = [l for l in leads if l in by_name]
        boss = live_leads or [HUMAN]
        open_tasks = [t for t in pr.tasks() if t["status"] != "DONE"]
        for t in open_tasks:
            c, tid = t.get("claimed_by"), t["task_id"]
            if t["status"] != "ACTIVE" or not c:
                continue
            log = pr.tasklog_path(tid)
            fix = (f"Recovery: read {log}; ping {c}; if there's no answer, `maps task assign {tid} <agent>` — the new "
                   f"agent claims it (MAPSL claim recovery) and continues from the task log.")
            if t.get("stale"):
                key = f"lease:{tid}:{t.get('lease_expires_at')}"
                txt = (f"MAPS STALL — project '{pr.name}' {tid} ({t['title']}): {c}'s lease expired "
                       f"{t.get('lease_expires_at')} without a fresh save point. {c} may be out of tokens, crashed, or "
                       f"forgot to save. Last log entry: {(tasklog_tail(pr, tid, 1) or ['(empty)'])[0]}\n{fix}")
                if alert_once(pr, key, [*boss, HUMAN] if boss != [HUMAN] else boss, txt):
                    sent.append(key)
            elif c not in by_name:
                key = f"gone:{tid}:{c}"
                txt = (f"MAPS AGENT GONE — project '{pr.name}' {tid} ({t['title']}): its claimant {c} is no longer "
                       f"running in hcom (closed, crashed or out of tokens). Its lease runs to "
                       f"{t.get('lease_expires_at')}; it can be reassigned then.\n{fix}")
                if alert_once(pr, key, [*boss, HUMAN] if boss != [HUMAN] else boss, txt):
                    sent.append(key)
        succession(pr, by_name, events, nowt, sent)
    # Silent agents and full contexts are global (one hcom store); record them on the home board.
    home = prs[0] if prs else Project(Path.home())
    for name, ag in by_name.items():
        if ag.get("status") not in ("listening",):
            continue      # active = working; blocked = waiting on a human approval (hcom shows that)
        reqs = [e for e in events if e["data"].get("intent") == "request" and name in (e["data"].get("mentions") or [])
                and e["data"].get("from") != name]
        if not reqs:
            continue
        last = reqs[-1]
        replied = any(e["id"] > last["id"] and e["data"].get("from") == name for e in events)
        age = (nowt - dt.datetime.fromisoformat(last["ts"])).total_seconds() / 60
        if not replied and age >= STALE_REQUEST_MIN:
            key = f"silent:{name}:{last['id']}"
            txt = (f"MAPS NO REPLY — {name} has been idle for {int(age)} min without answering request "
                   f"#{last['id']} from {last['data'].get('from')}. It may have hit its usage limit. Check its window; "
                   f"if it's out, its claims become reassignable when their leases expire (`maps resume` shows them).")
            targets = [HUMAN, *[l for l in all_leads if l in by_name and l != name]]
            if alert_once(home, key, targets, txt):
                sent.append(key)
    for name, ag in by_name.items():
        code, out = hcom(["list", name, "usage"])
        try:
            u = json.loads(out) if code == 0 else {}
        except json.JSONDecodeError:
            u = {}
        win, used = u.get("context_window"), u.get("context_tokens")
        if win and used and used / win >= CONTEXT_WARN:
            key = f"ctx:{name}:{ag.get('session_id')}"
            txt = (f"MAPS SAVE NOW — @{name}, your context is {int(100 * used / win)}% full. Write a save point now "
                   "(`maps save \"did\" --next \"next\"`) so nothing is lost if you are compacted or cut off.")
            if alert_once(home, key, [name], txt):
                sent.append(key)
    return sent


# ---------------------------------------------------------------- emergence / insights (MAPSL E/I capture)

INSIGHT_KINDS = ("insight", "idea", "experiment")


def insight_capture(pr, actor, kind, title, obs, value, test, source=None):
    if kind not in INSIGHT_KINDS:
        raise MapsError(f"kind must be one of {', '.join(INSIGHT_KINDS)}")
    mine = [t["task_id"] for t in pr.tasks() if t["status"] == "ACTIVE" and t.get("claimed_by") == actor]
    source = source or f"{actor} ({pr.role_of(actor) or 'unbound'})" + (f" while on {mine[0]}" if mine else "")
    if pr.repo_mode and (pr.root / "scripts" / "emergence.py").is_file():
        py = MAPSL_ROOT / ".venv" / "Scripts" / "python.exe"
        r = subprocess.run([str(py if py.exists() else sys.executable), "scripts/emergence.py", "capture", kind,
                            "--title", title, "--observation", obs, "--source", source, "--value", value,
                            "--next-test", test], cwd=pr.root, capture_output=True, text=True)
        if r.returncode != 0:
            raise MapsError(f"emergence.py: {(r.stderr or r.stdout).strip()}")
        where = r.stdout.strip()
    else:
        pr.insights.mkdir(parents=True, exist_ok=True)
        path = pr.insights / f"{today()}-{kind}-{slugify(title, 40)}.md"
        n = 2
        while path.exists():
            path, n = pr.insights / f"{today()}-{kind}-{slugify(title, 40)}-{n}.md", n + 1
        path.write_text(f"# {kind.capitalize()}: {title}\n\n- captured: {today()} by {actor}\n- status: CANDIDATE "
                        f"(filing is not endorsement; the LEAD proposes a disposition at the next emergence pass)\n"
                        f"- source: {source}\n\n## Observation\n{obs}\n\n## Potential value\n{value}\n\n"
                        f"## Smallest next test\n{test}\n", encoding="utf-8")
        where = f"captured {kind}: {path}"
    pr.log(actor, "insight", kind, title)
    notify(actor, pr.leads(), f"MAPS INSIGHT — {actor} captured a {kind}: {title}\nValue: {value}\n"
                              f"Candidate only; consider it at the next emergence pass.")
    return where


def insight_list(pr):
    if pr.repo_mode and (pr.root / "scripts" / "emergence.py").is_file():
        py = MAPSL_ROOT / ".venv" / "Scripts" / "python.exe"
        return subprocess.run([str(py if py.exists() else sys.executable), "scripts/emergence.py", "list"],
                              cwd=pr.root, capture_output=True, text=True).stdout.strip()
    if not pr.insights.is_dir():
        return "(no insights captured yet)"
    rows = []
    for f in sorted(pr.insights.glob("*.md")):
        head = f.read_text(encoding="utf-8").splitlines()
        status = next((l.split(":", 1)[1].split("(")[0].strip() for l in head if l.startswith("- status:")), "?")
        rows.append(f"{f.name}  [{status}]  {head[0].lstrip('# ') if head else ''}")
    return "\n".join(rows) or "(no insights captured yet)"


# ---------------------------------------------------------------- tasks

CONTRACT_SKELETON = {
    "title": None, "outcome": None, "task_type": None, "owner": None, "risk": None,
    "decision_authority": "<implementation choices the owner may make>",
    "verification": "<named test, command, reproduction, or inspection>",
    "evidence_expected": "<evidence that must remain>",
    "review_required": None,
    "escalation": "<conditions requiring stop/research/operator decision>",
    "inputs": ["<required input>"],
    "sources": ["<authoritative source>"],
    "dependencies": [],
    "output_paths": ["<prospective write path>"],
    "non_goals": ["<explicit boundary>"],
    "acceptance_criteria": ["<observable pass/fail criterion>"],
    "stop_conditions": ["<foreseeable condition that must stop execution>"],
    "policy": {"requires_operator_approval": False, "destructive_action": False, "external_side_effect": False,
               "security_sensitive": False, "broad_architecture": False, "paid_execution": False},
}


def contract_path(pr, tid):
    return pr.state / "contracts" / f"{tid}.json"


def placeholders(obj, path=""):
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out += placeholders(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += placeholders(v, f"{path}[{i}]")
    elif isinstance(obj, str) and PLACEHOLDER.search(obj):
        out.append(path)
    return out


def task_get(pr, tid):
    r = runtime(pr, "show", tid)
    if not r.get("ok", True) or not r.get("task", r).get("task_id"):
        raise MapsError(f"{r.get('code')}: {r.get('message')}")
    return r.get("task", r)


def eligible_reviewers(pr, task):
    disq = set(task.get("review_disqualified_ids") or [])
    sub = (task.get("submission") or {})
    disq |= {sub.get("worker_id"), task.get("claimed_by")}
    live = team_live(pr)
    return [n for n in live if n not in disq and pr.role_of(n) == "REVIEWER"] or [n for n in live if n not in disq]


def cmd_task(pr, a):
    act = a.action
    if act == "list":
        for t in pr.tasks():
            if a.all or t["status"] != "DONE":
                asg = pr.assignment(t["task_id"])
                who = t["claimed_by"] or (f"→{asg['agent']}" if asg else "-")
                print(f"{t['task_id']}  {t['status']:<18} {t['risk']:<6} {who:<10} {t['title']}")
        return
    if act == "show":
        tid = norm_tid(a.id)
        t = task_get(pr, tid)
        waits = runtime(pr, "show", tid, "--waits")
        print(json.dumps(t, indent=1))
        print("\nWaits:", json.dumps({k: waits.get(k) for k in ("summary_state", "reasons", "runnable_claimed")}, indent=1))
        asg = pr.assignment(tid)
        if asg:
            print(f"\nAssigned to {asg['agent']} by {asg['by']} {asg['at']}" + (f": {asg['brief']}" if asg["brief"] else ""))
        for n in pr.q("SELECT * FROM notes WHERE task_id=? ORDER BY id", tid):
            print(f"note {n['at'][:16]} {n['agent']}: {n['text']}")
        print(f"\nContract file: {contract_path(pr, tid)}")
        return

    actor = actor_of(a)
    if act == "new":
        risk = RISKS.get((a.risk or "medium").lower())
        ttype = (a.type or "IMPLEMENTATION").upper()
        if not risk:
            raise MapsError("risk must be low, medium or high")
        if ttype not in TYPES:
            raise MapsError(f"--type must be one of {', '.join(TYPES)}")
        owner = (pr.leads() or [actor])[0]
        r = runtime(pr, "create", "--title", a.title, "--outcome", a.outcome or "<state that must become true>",
                    "--type", ttype, "--owner", owner, "--risk", risk, check=True)
        tid = r["task"]["task_id"]
        c = dict(CONTRACT_SKELETON, title=a.title, outcome=a.outcome or "<state that must become true>",
                 task_type=ttype, owner=owner, risk=risk, review_required=REVIEW_FOR_RISK[risk])
        contract_path(pr, tid).write_text(json.dumps(c, indent=2), encoding="utf-8")
        pr.log(actor, "task.new", tid, a.title)
        print(f"{tid} created in MAPSL (NEEDS_SHAPING). Fill the AGI contract:\n  {contract_path(pr, tid)}\n"
              f"then `maps task ready {tid}` (MAPSL shape + structural AGI promote).")
        return

    tid = norm_tid(a.id)
    if act == "ready":
        cp = contract_path(pr, tid)
        if not cp.exists():
            raise MapsError(f"no contract file {cp}")
        try:
            contract = json.loads(cp.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise MapsError(f"contract is not valid JSON ({e}): {cp}")
        left = placeholders(contract)
        if left:
            raise MapsError(f"AGI FAIL — NEEDS_SHAPING: fill {', '.join(left)} in {cp}")
        runtime(pr, "shape", tid, "--contract-json", str(cp), check=True)
        r = runtime(pr, "promote", tid, "--actor", actor)
        if not r.get("ok"):
            chk = runtime(pr, "check", tid)
            raise MapsError(f"{r.get('code')}: " + "; ".join(chk.get("reasons") or [r.get("message", "")]))
        pr.log(actor, "task.ready", tid)
        print(f"{tid} AGI READY → READY")

    elif act == "assign":
        require_lead(pr, actor)
        t = task_get(pr, tid)
        if t["status"] == "DONE":
            raise MapsError(f"{tid} is DONE")
        prev = t.get("claimed_by")
        recovered = ""
        if t["status"] == "ACTIVE" and prev and prev != a.agent:
            # Recovery from a stalled/out-of-tokens claimant: record MAPSL continuity so the
            # earlier worker joins the authoring lineage and can't independently review it.
            stale = next((x["stale"] for x in pr.tasks() if x["task_id"] == tid), False)
            if not stale:
                raise MapsError(f"{tid} is actively claimed by {prev} until {t.get('lease_expires_at')}. Ask them to "
                                f"hand off or `maps task release {tid}`; if they're out, wait for the lease to expire.")
            flow = runtime(pr, "flow", "handoff", tid, "--from-worker", prev, "--to-worker", a.agent,
                           "--reason", f"recovery: {prev}'s lease expired; reassigned by {actor}")
            if not flow.get("ok"):
                raise MapsError(f"MAPSL refused the recovery handoff ({flow.get('code')}): "
                                f"{json.dumps(flow.get('step_result') or flow)[:300]}")
            recovered = (f"\nRECOVERY: you're taking over from {prev}, who stopped mid-task. Read the task log first "
                         f"({pr.tasklog_path(tid)}) and continue from the last save point; don't start over.")
        pr.coord.execute("INSERT INTO assignments VALUES(?,?,?,?,?) ON CONFLICT(task_id) DO UPDATE SET "
                         "agent=excluded.agent, by=excluded.by, at=excluded.at, brief=excluded.brief",
                         (tid, a.agent, actor, now(), a.brief))
        pr.coord.commit()
        pr.log(actor, "task.assign", tid, a.agent + (f" (recovery from {prev}; MAPSL continuity recorded)" if recovered else ""))
        pending = "" if t["status"] in ("READY", "CHANGES_REQUESTED") else \
            f"\n(Status is {t['status']}; it must be READY before you can claim.)"
        notify(actor, [a.agent],
               f"MAPS DISPATCH — {tid} → @{a.agent}: {t['title']} (project '{pr.name}', risk {t['risk']})\n"
               f"Contract: `maps task show {tid}` / {contract_path(pr, tid)}" + (f"\nBrief: {a.brief}" if a.brief else "") + pending + recovered +
               f"\n1) Ack via hcom now. 2) `maps task claim {tid}`. 3) Save points at every milestone and at least "
               f"every 20 min: `maps save \"did\" --next \"next\"` (renews your lease; it's how someone continues if "
               f"you run out of tokens). 4) `maps task submit {tid} --evidence \"...\"` and report via hcom. "
               "If anything fails, stalls or surprises you, `maps friction add` before reporting.",
               intent="request")
        print(f"{tid} assigned to {a.agent}")

    elif act == "claim":
        asg = pr.assignment(tid)
        if asg and asg["agent"] != actor and actor != HUMAN:
            raise MapsError(f"{tid} is assigned to {asg['agent']} (the LEAD can reassign)")
        r = runtime(pr, "claim", tid, actor, "--lease-seconds", str(LEASE))
        if not r.get("ok"):
            t = r.get("task") or {}
            extra = f" (lease until {t.get('lease_expires_at')})" if r.get("code") == "LEASE_ACTIVE" else ""
            raise MapsError(f"{r.get('code')}: {r.get('message')}{extra}")
        pr.log(actor, "task.claim", tid)
        notify(actor, pr.leads(), f"MAPS CLAIM — {tid} by {actor}: {r['task']['title']}")
        print(f"{tid} → ACTIVE, claimed by {actor} (lease {LEASE // 60} min; `maps task progress` renews it)")

    elif act == "progress":
        r = runtime(pr, "heartbeat", tid, actor, "--lease-seconds", str(LEASE), check=True)
        pr.coord.execute("INSERT INTO notes(task_id,agent,at,text) VALUES(?,?,?,?)", (tid, actor, now(), a.text))
        pr.coord.commit()
        pr.log(actor, "task.progress", tid, a.text)
        print(f"{tid} lease renewed; note saved to {pr.tasklog_path(tid)}")

    elif act == "submit":
        r = runtime(pr, "submit", tid, actor, "--evidence", a.evidence, check=True)
        t = task_get(pr, tid)
        pr.log(actor, "task.submit", tid, a.evidence)
        if t["status"] == "DONE":
            notify(actor, pr.leads(), f"MAPS DONE — {tid} (owner check): {t['title']}\nEvidence: {a.evidence}")
            print(f"{tid} → DONE (owner check)")
            return
        reviewers = eligible_reviewers(pr, t)
        notify(actor, [*reviewers, *pr.leads()],
               f"MAPS READY FOR REVIEW — {tid}: {t['title']} (risk {t['risk']}, by {actor}, project '{pr.name}')\n"
               f"Evidence: {a.evidence}\nReview against the contract (`maps task show {tid}`); don't invent requirements. "
               f"Independent reviewers only (MAPSL refuses the author and continuation identities). Then "
               f"`maps task review {tid} --verdict approved|changes|blocked --notes \"...\"`.",
               intent="request")
        if not reviewers:
            print("(no independent agent is running — launch one, or bigboss reviews with --as bigboss)")
        print(f"{tid} → {t['status']}")

    elif act == "review":
        verdict = VERDICTS.get((a.verdict or "").lower())
        if not verdict:
            raise MapsError("verdict must be approved, changes or blocked")
        if verdict != "APPROVED" and not a.notes:
            raise MapsError("--notes required: failed criterion, evidence, required correction, what not to change")
        claim = runtime(pr, "review-claim", tid, actor)
        if not claim.get("ok") and "ALREADY" not in str(claim.get("code")):
            raise MapsError(f"{claim.get('code')}: {claim.get('message')}")
        before = task_get(pr, tid)
        runtime(pr, "review-record", tid, actor, verdict, "--summary", a.notes or "approved: criteria verified",
                check=True)
        t = task_get(pr, tid)
        pr.log(actor, f"task.review.{verdict.lower()}", tid, a.notes or "")
        author = (before.get("submission") or {}).get("worker_id") or before.get("claimed_by")
        msg = f"MAPS REVIEW — {tid} {verdict} by {actor}: {t['title']}" + (f"\nFindings: {a.notes}" if a.notes else "")
        targets = [author, *pr.leads()]
        if verdict == "APPROVED" and t["risk"] == "HIGH":
            targets.append(HUMAN)
            msg += "\nHigh-risk completion — operator-visible summary for bigboss."
        notify(actor, targets, msg, intent="inform" if verdict == "APPROVED" else "request")
        print(f"{tid} → {t['status']}")

    elif act == "release":
        runtime(pr, "heartbeat", tid, actor, "--lease-seconds", "1", check=True)
        pr.log(actor, "task.release", tid)
        notify(actor, pr.leads(), f"MAPS RELEASE — {actor} released {tid}; it can be re-claimed (claim recovery).")
        print(f"{tid} lease released (expires now); the claim record stays for MAPSL continuity")

    elif act == "block":
        pr.coord.execute("INSERT INTO notes(task_id,agent,at,text) VALUES(?,?,?,?)", (tid, actor, now(), "BLOCKED: " + a.reason))
        pr.coord.commit()
        pr.log(actor, "task.block", tid, a.reason)
        t = task_get(pr, tid)
        notify(actor, pr.leads(), f"MAPS BLOCKED — {tid}: {t['title']}\nBlocker: {a.reason}\n"
                                  "LEAD: recover, research, re-plan or reassign; escalate only a true boundary.",
               intent="request")
        print(f"blocker reported to the LEAD (MAPSL task state stays {t['status']}; "
              "BLOCKED as a state is set by review or the LEAD's re-plan)")


# ---------------------------------------------------------------- handoffs (MAPSL register)

HANDOFF_ROW = re.compile(r"^\| `(?P<id>MAPS-HO-[^`]+)` \| `(?P<status>[A-Z]+)` \|.*$", re.M)


def ensure_register(pr):
    pr.handoffs.mkdir(parents=True, exist_ok=True)
    if not pr.register.exists():
        pr.register.write_text(
            "# Durable handoff register\n\nForward-looking handoffs for this project (MAPSL format). Each needs ID, "
            "status (OPEN, ACKNOWLEDGED, CONTINUED, CLOSED or SUPERSEDED), review receipt and a durable continuation "
            "pointer. A handoff transfers context, not authority.\n\n"
            "| ID | Status | Path | Reviewed | Continued at |\n| --- | --- | --- | --- | --- |\n", encoding="utf-8")


def handoff_rows(pr):
    if not pr.register.exists():
        return []
    rows = []
    for line in pr.register.read_text(encoding="utf-8").splitlines():
        m = HANDOFF_ROW.match(line)
        if m:
            cells = [c.strip() for c in line.strip("|").split("|")]
            path = re.search(r"\(([^)]+)\)", cells[2])
            rows.append({"id": m.group("id"), "status": m.group("status"),
                         "path": str((pr.handoffs / path.group(1)).resolve()) if path else cells[2],
                         "reviewed": cells[3].strip("`"), "continued_at": cells[4].strip("`")})
    return rows


def write_row(pr, hid, status, fname, reviewed, cont):
    row = f"| `{hid}` | `{status}` | [{fname}]({fname}) | {reviewed} | {cont} |"
    text = pr.register.read_text(encoding="utf-8")
    pat = re.compile(rf"^\| `{re.escape(hid)}` \|.*$", re.M)
    if pat.search(text):
        text = pat.sub(lambda m: row, text)
    else:
        text = re.sub(r"^(\| --- \| --- \| --- \| --- \| --- \|)$", lambda m: m.group(1) + "\n" + row, text, count=1, flags=re.M)
    pr.register.write_text(text, encoding="utf-8")


def receipt(text, field, value):
    return re.sub(rf"^- {field}: .*$", lambda m: f"- {field}: `{value}`", text, count=1, flags=re.M)


def handoff_meta(text, field):
    m = re.search(rf"^- {field}: (.*)$", text, re.M)
    return m.group(1).strip().strip("`") if m else ""


def cmd_handoff(pr, a):
    ensure_register(pr)
    if a.action == "list":
        for h in handoff_rows(pr):
            if a.all or h["status"] not in ("CLOSED", "SUPERSEDED"):
                print(f"{h['id']}  {h['status']:<12} reviewed {h['reviewed']}  → {h['continued_at']}  ({h['path']})")
        return
    actor = actor_of(a)
    if a.action == "new":
        tid = norm_tid(a.task) if a.task else None
        if tid:
            task_get(pr, tid)
        base = f"MAPS-HO-{dt.date.today():%Y%m%d}-{slugify(a.topic, 28)}"
        hid, n = base, 2
        while any(h["id"] == hid for h in handoff_rows(pr)):
            hid, n = f"{base}-{n}", n + 1
        text = (MAPSL_ROOT / "templates" / "handoff.md").read_text(encoding="utf-8")
        text = text.replace("# Handoff: <topic>", f"# Handoff: {a.topic}")
        text = receipt(text, "Handoff ID", hid)
        text = receipt(text, "Handoff status", "OPEN")
        text = receipt(text, "Reviewed", "NOT YET")
        text = receipt(text, "Continued at", "NOT YET")
        text = re.sub(r"^- From: .*$", f"- From: {actor}", text, count=1, flags=re.M)
        text = re.sub(r"^- To: .*$", f"- To: {a.to}", text, count=1, flags=re.M)
        text = re.sub(r"^- Task: .*$", f"- Task: {tid or 'none'} (project '{pr.name}')", text, count=1, flags=re.M)
        fname = f"{today()}-{slugify(a.topic, 40)}.md"
        (pr.handoffs / fname).write_text(text, encoding="utf-8")
        write_row(pr, hid, "OPEN", fname, "NOT YET", "NOT YET")
        pr.log(actor, "handoff.new", hid, f"{actor}→{a.to}")
        print(f"{hid} registered OPEN:\n  {pr.handoffs / fname}\nFill it (MAPSL handoff template), then `maps handoff send {hid}`.")
        return

    row = next((h for h in handoff_rows(pr) if h["id"] == a.id), None)
    if not row:
        raise MapsError(f"no handoff {a.id} in {pr.register}")
    path = Path(row["path"])
    text = path.read_text(encoding="utf-8")
    sender, receiver = handoff_meta(text, "From"), handoff_meta(text, "To")
    task_ref = handoff_meta(text, "Task").split(" ")[0]
    if a.action == "send":
        if actor != sender:
            raise MapsError("only the sender sends a handoff")
        nxt = re.search(r"^## Next action\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not nxt or PLACEHOLDER.search(nxt.group(1)) or not nxt.group(1).strip():
            raise MapsError(f"fill the handoff first (Next action is empty/placeholder): {path}")
        released = ""
        if task_ref.startswith("TASK-"):
            t = task_get(pr, task_ref)
            if t["status"] == "ACTIVE" and t.get("claimed_by") == actor:
                # Expire (not erase) the sender's lease: MAPSL's flow handoff accepts an
                # expired-but-recorded outgoing claim, so the receiver can claim-recover at once.
                runtime(pr, "heartbeat", task_ref, actor, "--lease-seconds", "1", check=True)
                released = f"\nYour lease on {task_ref} was released so {receiver} can continue it; stop working on it."
        notify(actor, [receiver],
               f"MAPS HANDOFF — {row['id']} from {actor} → @{receiver} (project '{pr.name}')\n{path}\n"
               f"Read it, then `maps handoff ack {row['id']}`; `continue --at <pointer>` when successor work starts; "
               "`close --at <result>` when done. A handoff transfers context, not authority.",
               intent="request")
        if task_ref.startswith("TASK-"):
            pr.log(actor, "task.handoff", task_ref, f"{row['id']} sent to {receiver} ({path})")
        print(f"{row['id']} sent to {receiver}{released}")
        return
    if actor not in (receiver, HUMAN):
        raise MapsError(f"only the receiver ({receiver}) records this handoff's receipt")
    order = ["OPEN", "ACKNOWLEDGED", "CONTINUED", "CLOSED"]
    target = {"ack": "ACKNOWLEDGED", "continue": "CONTINUED", "close": "CLOSED"}[a.action]
    if row["status"] not in order or order.index(target) <= order.index(row["status"]):
        raise MapsError(f"{row['id']} is already {row['status']}")
    if target != "ACKNOWLEDGED" and not a.at:
        raise MapsError("--at required: durable pointer (task id, path, commit, PR) where work continued/finished")
    flow = None
    if target == "CONTINUED" and task_ref.startswith("TASK-"):
        # MAPSL continuity first: the receiver joins the authoring lineage (so neither
        # side can independently review it). If MAPSL refuses, change nothing.
        flow = runtime(pr, "flow", "handoff", task_ref, "--from-worker", sender, "--to-worker", receiver,
                       "--reason", row["id"])
        if not flow.get("ok"):
            detail = flow.get("message") or json.dumps(flow.get("steps") or flow)[:300]
            raise MapsError(f"MAPSL refused the continuity handoff ({flow.get('code')}): {detail}. "
                            f"The sender ({sender}) must be {task_ref}'s recorded claimant — "
                            f"they run `maps task claim {task_ref}` first, then retry.")
    reviewed = row["reviewed"] if row["reviewed"] != "NOT YET" else f"{today()} by {actor}"
    cont = a.at or row["continued_at"]
    text = receipt(text, "Handoff status", target)
    text = receipt(text, "Reviewed", reviewed)
    text = receipt(text, "Continued at", cont)
    path.write_text(text, encoding="utf-8")
    write_row(pr, row["id"], target, path.name, reviewed, cont)
    pr.log(actor, f"handoff.{a.action}", row["id"], cont)
    out = f"{row['id']} → {target}"
    if flow:
        out += f"\nMAPSL flow handoff: {flow.get('code')}"
        pr.log(actor, "task.continued", task_ref, f"{receiver} continues via {row['id']}")
        pr.coord.execute("INSERT INTO assignments VALUES(?,?,?,?,?) ON CONFLICT(task_id) DO UPDATE SET "
                         "agent=excluded.agent, by=excluded.by, at=excluded.at, brief=excluded.brief",
                         (task_ref, receiver, actor, now(), f"continued via {row['id']}"))
        pr.coord.commit()
        c = runtime(pr, "claim", task_ref, receiver, "--lease-seconds", str(LEASE))
        if c.get("ok"):
            out += f"\n{task_ref} claimed by {receiver}"
        else:
            lease = (c.get("task") or {}).get("lease_expires_at")
            out += (f"\n{task_ref} not claimable yet: {c.get('code')} — {c.get('message')}"
                    + (f". The previous lease ends {lease}; claim with `maps task claim {task_ref}` then." if lease else ""))
    notify(actor, [sender], f"MAPS HANDOFF — {row['id']} {target} by {actor}" + (f" at {a.at}" if a.at else ""))
    print(out)


# ---------------------------------------------------------------- decisions & friction

def cmd_decision(pr, a):
    actor = actor_of(a)
    pr.decisions.mkdir(parents=True, exist_ok=True)
    text = (MAPSL_ROOT / "templates" / "decision.md").read_text(encoding="utf-8")
    text = text.replace("# Decision: <short title>", f"# Decision: {a.title}")
    text = re.sub(r"^- Date: .*$", f"- Date: {today()}", text, count=1, flags=re.M)
    text = re.sub(r"^- Owner: .*$", f"- Owner: {actor}", text, count=1, flags=re.M)
    path = pr.decisions / f"{today()}-{slugify(a.title)}.md"
    path.write_text(text, encoding="utf-8")
    pr.log(actor, "decision", path.name, a.title)
    print(f"Decision record (MAPSL template): {path}")


def friction_entries(pr):
    if not pr.friction.exists():
        return []
    text = pr.friction.read_text(encoding="utf-8")
    out = []
    for i, m in enumerate(re.finditer(r"^## (\d{4}-\d\d-\d\d) — (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S), 1):
        body = m.group(3)
        v = re.search(r"^- verified: (.*)$", body, re.M)
        verified = bool(v and not v.group(1).strip().upper().startswith("UNVERIFIED")) or \
            bool(re.search(r"^- \d{4}-\d\d-\d\d follow-up.*verified", body, re.M))
        out.append({"n": i, "date": m.group(1), "title": m.group(2).strip(), "verified": verified,
                    "start": m.start(), "end": m.end()})
    return out


def cmd_friction(pr, a):
    if a.action == "list":
        for f in friction_entries(pr):
            if a.all or not f["verified"]:
                print(f"#{f['n']:<3} {'verified  ' if f['verified'] else 'UNVERIFIED'} {f['date']} — {f['title']}")
        return
    actor = actor_of(a)
    if not pr.friction.exists():
        pr.friction.parent.mkdir(parents=True, exist_ok=True)
        pr.friction.write_text("# Friction log\n\nAppend-only (MAPSL format). Capture qualifying friction and verify "
                               "actual countermeasures. Recurrence needs a mechanical safeguard.\n", encoding="utf-8")
    if a.action == "add":
        if a.cls not in FRICTION_CLASSES:
            raise MapsError(f"--class must be one of {', '.join(FRICTION_CLASSES)}")
        title = a.title or a.signal[:60]
        entry = (f"\n## {today()} — {title}\n- opened: {today()}\n- class: {a.cls}\n- signal: {a.signal} (reported by {actor})\n"
                 f"- countermeasure: {a.countermeasure or 'none yet'}\n- verified: UNVERIFIED\n- follow-up: {a.followup or 'none'}\n")
        with pr.friction.open("a", encoding="utf-8") as f:
            f.write(entry)
        pr.log(actor, "friction", title, a.signal)
        words = set(slugify(a.signal + " " + title).split("-")) - {"the", "a", "to", "and", "of", "in", "on", "was", "is"}
        similar = [e for e in friction_entries(pr)[:-1] if len(words & set(slugify(e["title"]).split("-"))) >= 3]
        print(f"Logged in {pr.friction}")
        if similar:
            print("Possible recurrence of: " + "; ".join(f"#{e['n']} {e['title']}" for e in similar) +
                  "\n→ MAPSL invariant 13: recurrence needs a mechanical safeguard (test/check/script/template field) "
                  "or operator escalation, and the entry must say why the first fix did not hold.")
    elif a.action == "verify":
        n = int(str(a.id).lstrip("#"))
        e = next((x for x in friction_entries(pr) if x["n"] == n), None)
        if not e:
            raise MapsError(f"no friction entry #{n}")
        text = pr.friction.read_text(encoding="utf-8")
        line = f"- {today()} follow-up ({actor}): verified — {a.how}\n"
        insert = e["end"] if text[e["end"] - 1:e["end"]] == "\n" else e["end"]
        text = text[:insert].rstrip("\n") + "\n" + line + ("\n" if insert < len(text) else "") + text[insert:].lstrip("\n")
        pr.friction.write_text(text, encoding="utf-8")
        pr.log(actor, "friction.verify", f"#{n}", a.how)
        print(f"#{n} verified (append-only follow-up added)")


# ---------------------------------------------------------------- other coordination verbs

def cmd_checkpoint(pr, a):
    actor = actor_of(a)
    require_lead(pr, actor)
    d = a.decision.upper()
    if d not in CHECKPOINTS:
        raise MapsError(f"decision must be one of {', '.join(CHECKPOINTS)}")
    line = f"- {today()} {d} ({actor}): {a.evidence}" + (f" → next: {a.next}" if a.next else "")
    if pr.mission.exists():
        with pr.mission.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    pr.log(actor, "checkpoint", d, a.evidence + (f" | next: {a.next}" if a.next else ""))
    notify(actor, [HUMAN, *team_live(pr)], f"MAPS CHECKPOINT — {d}: {a.evidence}" + (f"\nNext: {a.next}" if a.next else ""))
    print(line)


def cmd_challenge(pr, a):
    actor = actor_of(a)
    pr.log(actor, "challenge", a.agent, a.question)
    notify(actor, [a.agent],
           f"MAPS CHALLENGE — from {actor} to @{a.agent} (lightweight tenth seat, MAPSL Helpers and Communication)\n"
           f"Proposed decision: {a.question}\n\nReply via hcom with: current proposed decision; weakest assumption; "
           "strongest plausible alternative; evidence for and against each; likely failure mode; recommendation. "
           "You advise — the LEAD decides.", intent="request")
    print(f"challenge sent to {a.agent}")


def cmd_escalate(pr, a):
    actor = actor_of(a)
    pr.log(actor, "escalate", a.boundary, a.decision)
    notify(actor, [HUMAN, *pr.leads()],
           f"MAPS ESCALATION — REAUTHORIZATION REQUIRED (from {actor}, project '{pr.name}')\n"
           f"Boundary: {a.boundary}\nAttempted internal resolution: {a.tried}\nOptions: {a.options}\n"
           f"Recommendation: {a.rec}\nMinimum decision needed: {a.decision}\n"
           f"In-scope work remaining: {a.continuing or 'none'}", intent="request")
    print("escalation sent to bigboss")


# ---------------------------------------------------------------- status

def status_data(pr, live=None):
    live = live if live is not None else live_agents()
    live_by = {x["name"]: x for x in live}
    roles = pr.roles()
    rt = runtime(pr, "status")
    tasks = []
    for t in pr.tasks():
        asg = pr.assignment(t["task_id"])
        note = pr.q("SELECT text, at FROM notes WHERE task_id=? ORDER BY id DESC LIMIT 1", t["task_id"])
        t["assignee"] = asg["agent"] if asg else None
        t["note"] = note[0]["text"] if note else None
        t["age"] = ago(t["updated_at"])
        tasks.append(t)
    team = [{"name": n, "role": roles.get(n), "tool": live_by[n].get("tool"), "status": live_by[n].get("status")}
            for n in live_by]
    return {
        "project": {"name": pr.name, "root": str(pr.root), "repo_mode": pr.repo_mode, "standard": pr.standard,
                    "agents_md": str(pr.root / "AGENTS.md") if (pr.root / "AGENTS.md").exists() else None},
        "mapsl_root": str(MAPSL_ROOT),
        "workspace": str(pr.state),
        "mission": {"objective": mission_objective(pr), "path": str(pr.mission)},
        "team": team,
        "tasks": tasks,
        "attention": rt.get("attention", []),
        "handoffs": handoff_rows(pr),
        "friction_open": [{k: f[k] for k in ("n", "date", "title")} for f in friction_entries(pr) if not f["verified"]],
        "friction_path": str(pr.friction),
        "checkpoints": [dict(e) for e in pr.q("SELECT * FROM events WHERE kind='checkpoint' ORDER BY id DESC LIMIT 5")],
        "projects": load_registry(),
    }


def next_for(d, me):
    out = []
    role = next((t["role"] for t in d["team"] if t["name"] == me), None)
    for h in d["handoffs"]:
        if h["status"] == "OPEN":
            try:
                to = handoff_meta(Path(h["path"]).read_text(encoding="utf-8"), "To")
            except OSError:
                to = ""
            if to == me:
                out.append(f"read handoff {h['id']} ({h['path']}), then `maps handoff ack {h['id']}`")
    for t in d["tasks"]:
        tid, s = t["task_id"], t["status"]
        if s == "CHANGES_REQUESTED" and t["claimed_by"] in (me, None) and t["assignee"] == me:
            out.append(f"fix review findings on {tid} (`maps task show {tid}`), then claim + resubmit")
        elif s == "READY" and t["assignee"] == me:
            out.append(f"`maps task claim {tid}` — assigned to you: {t['title']}")
        elif s == "ACTIVE" and t["claimed_by"] == me:
            out.append(f"continue {tid} ({t['title']}); `maps task progress` at milestones; submit with evidence")
        elif s == "READY_FOR_REVIEW" and t["claimed_by"] != me:
            out.append(f"review {tid} ({t['title']}) if you are independent of it")
    if role == "LEAD":
        if not d["mission"]["objective"]:
            out.append("no mission set — ask bigboss for the objective")
        for t in d["tasks"]:
            tid, s = t["task_id"], t["status"]
            if s == "NEEDS_SHAPING":
                out.append(f"shape {tid}: fill its contract, then `maps task ready {tid}`")
            elif s == "READY" and not t["assignee"]:
                out.append(f"dispatch {tid} (`maps task assign {tid} AGENT --brief ...`) or claim it")
            elif t["stale"]:
                out.append(f"{tid} lease expired with no progress — check evidence, re-contact {t['claimed_by']}")
            elif t["note"] and t["note"].startswith("BLOCKED:") and s != "DONE":
                out.append(f"{tid} {t['note']} — recover, re-plan or escalate")
        if d["friction_open"]:
            out.append(f"{len(d['friction_open'])} unverified friction entr(ies) in {d['friction_path']}")
        if d["tasks"] and all(t["status"] == "DONE" for t in d["tasks"]):
            out.append("all tasks DONE — check MISSION.md final proof; report COMPLETE or plan the next wave")
    return out


def print_status(pr, me=None):
    d = status_data(pr)
    print(f"Project: {d['project']['name']} ({d['project']['root']})" + (" — MAPSL-style repo" if pr.repo_mode else ""))
    if d["project"]["agents_md"]:
        print(f"Project contract: {d['project']['agents_md']} (governs work inside this project)")
    print(f"MAPSL method + runtime: {d['mapsl_root']}")
    obj = d["mission"]["objective"]
    print(f"Mission: {obj.splitlines()[0] if obj else '(none — bigboss sets it)'}")
    if d["team"]:
        print("Team: " + ", ".join(f"{t['name']}={t['role'] or 'unbound'}({t['tool']}, {t['status']})" for t in d["team"]))
    open_t = [t for t in d["tasks"] if t["status"] != "DONE"]
    print(f"\nTasks — MAPSL canonical ({len(open_t)} open, {len(d['tasks']) - len(open_t)} done):")
    order = ["CHANGES_REQUESTED", "BLOCKED", "READY_FOR_REVIEW", "ACTIVE", "READY", "NEEDS_SHAPING"]
    for t in sorted(open_t, key=lambda t: (order.index(t["status"]) if t["status"] in order else 9, t["task_id"])):
        who = t["claimed_by"] or (f"→{t['assignee']}" if t["assignee"] else "-")
        flag = " [LEASE EXPIRED]" if t["stale"] else ""
        print(f"  {t['task_id']}  {t['status']:<18} {t['risk']:<6} {who:<10} {t['title']}{flag}")
    if not open_t:
        print("  (none open)")
    for x in d["attention"]:
        print(f"  attention: {json.dumps(x)[:160]}")
    hos = [h for h in d["handoffs"] if h["status"] in ("OPEN", "ACKNOWLEDGED", "CONTINUED")]
    if hos:
        print("\nHandoffs:")
        for h in hos:
            print(f"  {h['id']}  {h['status']:<12} {h['path']}")
    if d["friction_open"]:
        print("\nUnverified friction: " + "; ".join(f"#{f['n']} {f['title']}" for f in d["friction_open"]))
    if me:
        todo = next_for(d, me)
        print(f"\nNext for {me}:" + ("".join(f"\n  - {x}" for x in todo) if todo else " nothing pending"))


# ---------------------------------------------------------------- CLI

HELP = f"""maps — hcom adapter for MAPSL ({MAPSL_ROOT})

  maps status                   board + what to do next for you
  maps protocol                 how the MAPSL method maps onto hcom + this CLI
  maps init [PATH]              give a project its own MAPSL board (.maps/state/)
  maps where                    which project/board you are on
  maps mission show             objective, DONE, plan (LEAD fills MISSION.md)
  maps checkpoint CONTINUE|CHANGE|CUT_SCOPE|RESEARCH|STOP "evidence" --next "..."   (LEAD)

  Tasks (canonical state = MAPSL runtime.cli):
  maps task new "title" --risk low|medium|high [--type IMPLEMENTATION] [--outcome "..."]
  maps task ready TASK-0001     shape from the contract JSON + MAPSL AGI promote
  maps task assign TASK-0001 AGENT --brief "..."     (LEAD dispatches)
  maps task claim TASK-0001
  maps task progress TASK-0001 "milestone"           (renews the lease)
  maps task submit TASK-0001 --evidence "what proves it"
  maps task review TASK-0001 --verdict approved|changes|blocked --notes "findings"
  maps task release TASK-0001                        (give up your claim)
  maps save "did" --next "next" [--task T] [--blocker "..."]   (save point; renews your lease)
  maps resume                                        (pick up where you/the team left off)
  maps insight insight|idea|experiment "title" --obs "..." --value "..." --test "..."   (E/I capture)
  maps insight list
  maps watch [--all]                                 (stall / out-of-tokens check; the chat server runs it)
  maps task block TASK-0001 --reason "..."           (reports to the LEAD)
  maps task show TASK-0001 | maps task list [--all]

  Records (MAPSL templates; repo-native paths in MAPSL-style repos):
  maps handoff new --to AGENT [--task TASK-0001] "topic" → fill → maps handoff send ID
  maps handoff ack|continue|close ID [--at pointer] | maps handoff list [--all]
  maps decision new "title"
  maps friction add "signal" --class {'|'.join(FRICTION_CLASSES)} [--countermeasure "..."]
  maps friction verify N "how it was confirmed" | maps friction list [--all]

  maps challenge AGENT "proposed decision"
  maps escalate --boundary .. --tried .. --options .. --rec .. --decision .. [--continuing ..]
  maps log [-n 30]

Identity: $MAPS_AGENT (set by hcom) or --as NAME. bigboss = the human owner.
Underlying runtime: {MAPSL_ROOT}\\.venv python -m runtime.cli --db <project>\\.maps\\state\\maps.db
"""


def build_parser():
    p = argparse.ArgumentParser(prog="maps", add_help=False)
    p.add_argument("--as", dest="as_")
    p.add_argument("--project")
    sub = p.add_subparsers(dest="cmd")
    for name in ("help", "protocol", "where"):
        sub.add_parser(name)
    s = sub.add_parser("insight")
    s.add_argument("kind", help="insight | idea | experiment | list")
    s.add_argument("title", nargs="?")
    s.add_argument("--obs")
    s.add_argument("--value")
    s.add_argument("--test")
    s.add_argument("--source")
    s = sub.add_parser("save")
    s.add_argument("did")
    s.add_argument("--next", required=True)
    s.add_argument("--task")
    s.add_argument("--blocker")
    s = sub.add_parser("resume")
    s = sub.add_parser("watch")
    s.add_argument("--all", action="store_true", help="every registered project (default: this one)")
    s = sub.add_parser("project")
    s.add_argument("action", choices=["new", "list"])
    s.add_argument("name", nargs="?")
    s.add_argument("--no-git", action="store_true")
    s = sub.add_parser("init")
    s.add_argument("path", nargs="?")
    s = sub.add_parser("status")
    s.add_argument("--json", action="store_true")
    s = sub.add_parser("role")
    s.add_argument("action", choices=["list", "set", "clear", "auto"])
    s.add_argument("name", nargs="?")
    s.add_argument("role", nargs="?")
    s = sub.add_parser("mission")
    s.add_argument("action", choices=["show", "set"])
    s.add_argument("objective", nargs="?")
    s = sub.add_parser("checkpoint")
    s.add_argument("decision")
    s.add_argument("evidence")
    s.add_argument("--next")
    s = sub.add_parser("task")
    s.add_argument("action", choices=["new", "list", "show", "ready", "assign", "claim", "progress", "submit", "review", "release", "block"])
    s.add_argument("id", nargs="?")
    s.add_argument("extra", nargs="?")
    for f in ("risk", "type", "outcome", "brief", "evidence", "verdict", "notes", "reason"):
        s.add_argument(f"--{f}")
    s.add_argument("--all", action="store_true")
    s = sub.add_parser("handoff")
    s.add_argument("action", choices=["new", "send", "ack", "continue", "close", "list"])
    s.add_argument("id", nargs="?")
    s.add_argument("--to")
    s.add_argument("--task")
    s.add_argument("--at")
    s.add_argument("--all", action="store_true")
    s = sub.add_parser("decision")
    s.add_argument("action", choices=["new"])
    s.add_argument("title")
    s = sub.add_parser("friction")
    s.add_argument("action", choices=["add", "verify", "list"])
    s.add_argument("id", nargs="?")
    s.add_argument("how", nargs="?")
    s.add_argument("--class", dest="cls", default="process-gap")
    s.add_argument("--title")
    s.add_argument("--countermeasure")
    s.add_argument("--followup")
    s.add_argument("--all", action="store_true")
    s = sub.add_parser("challenge")
    s.add_argument("agent")
    s.add_argument("question")
    s = sub.add_parser("escalate")
    for f in ("boundary", "tried", "options", "rec", "decision"):
        s.add_argument(f"--{f}", required=True)
    s.add_argument("--continuing")
    s = sub.add_parser("log")
    s.add_argument("-n", type=int, default=30)
    return p


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    a = build_parser().parse_args(argv)
    if a.cmd in (None, "help"):
        print(HELP)
        return 0
    if a.cmd == "protocol":
        print(PROTOCOL.read_text(encoding="utf-8"))
        return 0
    try:
        if a.cmd == "project":
            if a.action == "list":
                for p in load_registry():
                    print(p)
                return 0
            print(project_new(a.name, git=not a.no_git))
            return 0
        if a.cmd == "init":
            root = Path(a.path or os.getcwd()).resolve()
            if not root.is_dir():
                raise MapsError(f"not a folder: {root}")
            (root / ".maps").mkdir(exist_ok=True)
            pr = Project(root)
            register_project(root)
            print(f"MAPSL board ready for '{pr.name}': {pr.db}" + (" (MAPSL-style repo: records go to work/)" if pr.repo_mode else ""))
            return 0
        if a.cmd == "watch" and a.all:
            sent = watch_once()
            print("\n".join(sent) if sent else "watch: nothing new")
            return 0
        pr = Project(a.project)
        if a.cmd == "insight":
            if a.kind == "list":
                print(insight_list(pr))
                return 0
            if not (a.title and a.obs and a.value and a.test):
                raise MapsError('usage: maps insight insight|idea|experiment "title" --obs "..." --value "..." --test "..."')
            print(insight_capture(pr, actor_of(a), a.kind, a.title, a.obs, a.value, a.test, a.source))
            return 0
        if a.cmd == "save":
            print(save_point(pr, actor_of(a), a.did, a.next, a.task, a.blocker))
            return 0
        if a.cmd == "resume":
            print(resume_text(pr, getattr(a, "as_", None) or os.environ.get("MAPS_AGENT")))
            return 0
        if a.cmd == "watch":
            sent = watch_once([str(pr.root)])
            print("\n".join(sent) if sent else "watch: nothing new")
            return 0
        if a.cmd == "where":
            print(f"{pr.root}\n  board {pr.db}\n  records {'repo-native work/' if pr.repo_mode else pr.root / '.maps'}")
        elif a.cmd == "status":
            if a.json:
                print(json.dumps(status_data(pr), indent=1, default=str))
            else:
                print_status(pr, getattr(a, "as_", None) or os.environ.get("MAPS_AGENT"))
        elif a.cmd == "role":
            actor = getattr(a, "as_", None) or os.environ.get("MAPS_AGENT") or HUMAN
            if a.action == "list":
                for n, r in pr.roles().items():
                    print(f"{n}: {r}")
            elif actor != HUMAN:
                raise MapsError("roles are bound by bigboss (MAPSL: the operator binds roles)")
            elif a.action == "set":
                if not (a.name and a.role and a.role.upper() in ROLES):
                    raise MapsError("usage: maps role set NAME LEAD|WORKER|REVIEWER")
                set_role(pr, a.name, a.role.upper())
                print(f"{a.name} is now {a.role.upper()}")
            elif a.action == "clear":
                clear_role(pr, a.name)
                print(f"{a.name} unbound")
            else:
                print(json.dumps(auto_roles(pr, live_agents())))
        elif a.cmd == "mission":
            if a.action == "show":
                print(pr.mission.read_text(encoding="utf-8") if pr.mission.exists() else "No mission yet.")
            else:
                if (getattr(a, "as_", None) or os.environ.get("MAPS_AGENT") or HUMAN) != HUMAN:
                    raise MapsError("the objective is set by bigboss; the LEAD edits the rest of MISSION.md")
                if not a.objective:
                    raise MapsError('usage: maps mission set "objective"')
                mission_set(pr, a.objective)
                print(f"Mission set: {pr.mission}")
        elif a.cmd == "checkpoint":
            cmd_checkpoint(pr, a)
        elif a.cmd == "task":
            if a.action == "new":
                a.title = a.id
                if not a.title:
                    raise MapsError('usage: maps task new "title" --risk low|medium|high')
            elif a.action != "list" and not a.id:
                raise MapsError(f"usage: maps task {a.action} TASK-0001 ...")
            a.agent = a.text = a.extra
            need = {"assign": ("agent", "maps task assign TASK-0001 AGENT --brief \"...\""),
                    "progress": ("text", 'maps task progress TASK-0001 "note"'),
                    "submit": ("evidence", 'maps task submit TASK-0001 --evidence "..."'),
                    "review": ("verdict", "maps task review TASK-0001 --verdict approved|changes|blocked --notes \"...\""),
                    "block": ("reason", 'maps task block TASK-0001 --reason "..."')}.get(a.action)
            if need and not getattr(a, need[0]):
                raise MapsError("usage: " + need[1])
            cmd_task(pr, a)
        elif a.cmd == "handoff":
            if a.action == "new":
                a.topic = a.id
                if not (a.topic and a.to):
                    raise MapsError('usage: maps handoff new --to AGENT [--task TASK-0001] "topic"')
            elif a.action != "list" and not a.id:
                raise MapsError(f"usage: maps handoff {a.action} MAPS-HO-...")
            cmd_handoff(pr, a)
        elif a.cmd == "decision":
            cmd_decision(pr, a)
        elif a.cmd == "friction":
            if a.action == "add":
                a.signal = a.id
                if not a.signal:
                    raise MapsError('usage: maps friction add "signal" --class ...')
            if a.action == "verify" and not (a.id and a.how):
                raise MapsError('usage: maps friction verify N "how it was confirmed"')
            cmd_friction(pr, a)
        elif a.cmd == "challenge":
            cmd_challenge(pr, a)
        elif a.cmd == "escalate":
            cmd_escalate(pr, a)
        elif a.cmd == "log":
            for e in reversed(pr.q("SELECT * FROM events ORDER BY id DESC LIMIT ?", a.n)):
                print(f"{e['at'][:16]}  {e['actor']:<10} {e['kind']:<20} {e['subject']}  {e['detail'] or ''}")
    except MapsError as e:
        print(f"maps: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
