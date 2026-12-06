"""hcom chat: one browser window to talk to all your hcom agents.

Run:  python server.py   (opens http://127.0.0.1:8765)
Only listens on localhost. Uses the hcom CLI for everything.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HOST, PORT = "127.0.0.1", int(os.environ.get("HCOM_CHAT_PORT", "8765"))
HERE = Path(__file__).resolve().parent
HCOM = shutil.which("hcom") or str(Path.home() / ".local" / "bin" / "hcom.exe")
LAUNCH_DIR = os.environ.get("HCOM_CHAT_DIR", str(Path.home()))
LAUNCHABLE = {"claude", "codex", "gemini", "opencode"}
NAME_RE = re.compile(r"^[A-Za-z0-9_\-:]{1,64}$")

sys.path.insert(0, str(HERE / "maps"))
import maps as M  # noqa: E402  (hcom adapter over the MAPSL runtime)


# MAPSL capabilities bigboss can invoke from the chat. key -> (stage, MAPSL name, playbook/doc path, what the LEAD does)
METHODS = {
    "think":      ("THINK", "THINK: reasoning and judgment", "playbook/DECISIONS_AND_SAFETY.md#think--reasoning-and-judgment",
                   "Reason it through: competing explanations, alternatives, counterexamples, whether the problem is framed right. Report your conclusion and confidence."),
    "research":   ("THINK", "Research", "playbook/RESEARCH.md",
                   "Answer this with sources: separate VERIFIED / REPORTED / ASSUMED / UNKNOWN, and say what would change the answer."),
    "replan":     ("PLAN", "Roadmap Trajectory Check", "playbook/ROADMAP_TRAJECTORY_CHECK.md",
                   "Recheck the plan against the evidence so far: is the roadmap still the right path to DONE? Propose any correction, then update MISSION/roadmap/CURRENT."),
    "next":       ("DO", "Program Steering", "playbook/PROGRAM_STEERING.md",
                   "Choose the highest-value next action inside the approved scope, and tell me what it is and why. Then do it."),
    "steer":      ("DO", "Checkpoint (CONTINUE / CHANGE / CUT_SCOPE / RESEARCH / STOP)", "playbook/PROGRAM_STEERING.md",
                   "Apply this checkpoint verdict from the owner: record it with `maps checkpoint`, update CURRENT.md, re-plan as needed, and confirm."),
    "challenge":  ("JUDGE", "Independent challenge / 10th Seat Review", "playbook/TENTH_SEAT_REVIEW.md",
                   "Have an agent that didn't make this call challenge it: strongest counter-case, failure modes, better alternatives. Use the formal 10th Seat protocol if the stakes are high. Report the outcome."),
    "progress":   ("DO", "Task Lifecycle: status check", "playbook/TASK_LIFECYCLE.md",
                   "Tell me where this stands: what's done, what's next, any blocker. Write a save point (`maps save`) too."),
    "ready":      ("PLAN", "AGI Standard (agent-ready check)", "playbook/AGI_STANDARD.md",
                   "Shape this task until it's AGI READY (fill the contract, `maps task ready`), then dispatch it."),
    "ideas":      ("LEARN", "Emergence pass (Imagine → Capture → Promote)", "playbook/EMERGENCE.md",
                   "Run an emergence pass now: the Imagine questions plus cross-task/cross-project synthesis. Capture candidates with `maps insight`, propose a disposition for each open one, and report the top 3."),
    "triage":     ("LEARN", "Repair and Learning (triage)", "playbook/REPAIR_AND_LEARNING.md",
                   "Triage the open friction entries: severity, recurrence, countermeasure (mechanical safeguard on recurrence), verify. Report what you closed and what's left."),
    "connections": ("LEARN", "Spiderweb Audit", "playbook/SPIDERWEB_AUDIT.md",
                    "Check the project's records for isolated, stale or unreconciled items and missing links between tasks, decisions, handoffs and evidence. Report and fix what's in scope."),
}


def project_of(q):
    """Resolve the requested project; only registered MAPS projects are allowed."""
    raw = q.get("project") if isinstance(q, dict) else None
    raw = raw[0] if isinstance(raw, list) else raw
    allowed = M.load_registry()
    root = raw if raw in allowed else allowed[0]
    return M.Project(root)
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def hcom(args, stdin=None, timeout=20):
    p = subprocess.run(
        [HCOM, *args],
        input=stdin,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        creationflags=NO_WINDOW,
        cwd=LAUNCH_DIR,
    )
    return p.returncode, p.stdout, p.stderr


_usage, _usage_lock = {}, threading.Lock()


def usage_of(name, ttl=30):
    """Context usage per agent (hcom list NAME usage), cached; None when unknown."""
    import time
    if not name or not NAME_RE.match(name):
        return None
    with _usage_lock:
        hit = _usage.get(name)
        if hit and time.time() - hit[0] < ttl:
            return hit[1]
    code, out, _ = hcom(["list", name, "usage"], timeout=10)
    try:
        u = json.loads(out) if code == 0 else None
    except json.JSONDecodeError:
        u = None
    with _usage_lock:
        _usage[name] = (time.time(), u)
    return u


def json_lines(text):
    out = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_body(self):
        n = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(n) or b"{}")
        except json.JSONDecodeError:
            return {}

    def same_origin(self):
        # Block other websites from driving your agents via this local server.
        origin = self.headers.get("Origin")
        return origin in (None, f"http://{HOST}:{PORT}", f"http://localhost:{PORT}")

    def do_GET(self):
        url = urlparse(self.path)
        if url.path in ("/", "/index.html"):
            body = (HERE / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
        elif url.path == "/api/agents":
            code, out, err = hcom(["list", "--json"])
            try:
                agents = json.loads(out) if code == 0 else []
            except json.JSONDecodeError:
                agents = []
            for a in agents:
                a["usage"] = usage_of(a.get("name"))
            self.send_json({"agents": agents, "error": err.strip() if code else ""})
        elif url.path == "/api/events":
            q = parse_qs(url.query)
            after = int((q.get("after") or ["0"])[0] or 0)
            args = ["events", "--type", "message", "--full"]
            args += ["--last", "300"] if after <= 0 else ["--last", "500", "--sql", f"id > {after}"]
            code, out, err = hcom(args)
            self.send_json({"events": json_lines(out), "error": err.strip() if code else ""})
        elif url.path == "/api/maps":
            try:
                pr = project_of(parse_qs(url.query))
                live = M.live_agents()
                M.auto_roles(pr, live)
                self.send_json(M.status_data(pr, live))
            except Exception as e:  # board problems must not break chat
                self.send_json({"error": str(e)}, 500)
        elif url.path == "/api/maps/file":
            q = parse_qs(url.query)
            pr = project_of(q)
            raw = (q.get("path") or [""])[0]
            target = (pr.root / raw).resolve()  # absolute paths are kept by pathlib
            if pr.root not in target.parents or target.suffix not in (".md", ".json") or not target.is_file():
                return self.send_json({"error": "not found"}, 404)
            self.send_json({"path": str(target), "text": target.read_text(encoding="utf-8")})
        elif url.path == "/api/term":
            # The agent's real terminal screen (hcom PTY mirror).
            name = (parse_qs(url.query).get("name") or [""])[0]
            if not NAME_RE.match(name):
                return self.send_json({"error": "bad name"}, 400)
            code, out, err = hcom(["term", name, "--json"], timeout=10)
            try:
                d = json.loads(out)
            except json.JSONDecodeError:
                return self.send_json({"error": (err or out).strip() or "Can't see this agent's window."}, 404)
            lines = d.get("lines") or []
            while lines and not lines[-1].strip():
                lines.pop()
            return self.send_json({"lines": lines, "ready": d.get("ready"), "input_text": d.get("input_text")})
        elif url.path == "/api/maps/task":
            q = parse_qs(url.query)
            pr = project_of(q)
            try:
                tid = M.norm_tid((q.get("id") or [""])[0])
                t = M.task_get(pr, tid)
                waits = M.runtime(pr, "show", tid, "--waits")
            except M.MapsError as e:
                return self.send_json({"error": str(e)}, 404)
            revs = M.runtime(pr, "reviews", tid)
            asg = pr.assignment(tid)
            logf = pr.tasklog_path(tid)
            self.send_json({
                "task": t, "stale": next((x["stale"] for x in pr.tasks() if x["task_id"] == tid), False),
                "waits": {k: waits.get(k) for k in ("summary_state", "reasons")},
                "reviews": revs if isinstance(revs, list) else revs.get("reviews", []),
                "assignment": dict(asg) if asg else None,
                "notes": [dict(n) for n in pr.q("SELECT * FROM notes WHERE task_id=? ORDER BY id", tid)],
                "log": logf.read_text(encoding="utf-8") if logf.exists() else "",
                "log_path": str(logf), "contract_path": str(M.contract_path(pr, tid)),
            })
        elif url.path == "/api/maps/activity":
            pr = project_of(parse_qs(url.query))
            ev = [dict(r) for r in pr.q("SELECT * FROM events ORDER BY id DESC LIMIT 200")]
            self.send_json({"events": ev, "saves": M.journal_tail(pr, 40)})
        elif url.path == "/api/maps/docs":
            pr = project_of(parse_qs(url.query))
            docs = []

            def add(group, path, title=None):
                path = Path(path)
                if path.is_file():
                    docs.append({"group": group, "title": title or path.name, "path": str(path)})

            add("Start here", pr.current, "CURRENT (where we are)")
            add("Start here", pr.mission, "MISSION")
            add("Start here", pr.root / ".maps" / "roadmap.md", "Roadmap")
            add("Start here", pr.root / "AGENTS.md", "AGENTS.md (project rules)")
            add("Start here", pr.root / "README.md", "README")
            add("Start here", pr.responsibility, "RESPONSIBILITY (who owns what)")
            add("Logs", pr.journal, "Session log (save points)")
            add("Logs", pr.friction, "Friction log")
            add("Logs", pr.register, "Handoff register")
            ins = [("Insights", pr.root / "work" / d) for d in ("insights", "ideas", "experiments")] if pr.repo_mode else [("Insights", pr.insights)]
            for group, folder in (*ins, ("Task logs", pr.tasklogs), ("Handoffs", pr.handoffs), ("Decisions", pr.decisions)):
                if folder.is_dir():
                    for f in sorted(folder.glob("*.md"), key=lambda f: f.stat().st_mtime, reverse=True)[:40]:
                        if f.name != "README.md":
                            add(group, f)
            self.send_json({"docs": docs, "root": str(pr.root)})
        else:
            self.send_json({"error": "not found"}, 404)

    def do_POST(self):
        if not self.same_origin():
            return self.send_json({"error": "forbidden"}, 403)
        url = urlparse(self.path)
        data = self.read_body()

        if url.path == "/api/send":
            text = str(data.get("text") or "").strip()
            targets = [t for t in data.get("targets") or [] if NAME_RE.match(str(t))]
            intent = data.get("intent") if data.get("intent") in ("request", "inform") else "request"
            if not text:
                return self.send_json({"ok": False, "error": "empty message"}, 400)
            args = ["send", "-b", *[f"@{t}" for t in targets], "--intent", intent]
            reply = str(data.get("reply_to") or "")
            if reply.isdigit():
                args += ["--reply-to", reply]
            code, out, err = hcom(args, stdin=text)
            return self.send_json({"ok": code == 0, "output": (out + err).strip()})

        if url.path == "/api/launch":
            tool = data.get("tool")
            if tool not in LAUNCHABLE:
                return self.send_json({"ok": False, "error": "unknown tool"}, 400)
            root = str(project_of(data).root)
            subprocess.Popen([HCOM, tool, "--dir", root], cwd=root, creationflags=NO_WINDOW,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return self.send_json({"ok": True, "dir": root})

        if url.path == "/api/role":
            name, role = str(data.get("name") or ""), str(data.get("role") or "").upper()
            if not NAME_RE.match(name):
                return self.send_json({"ok": False, "error": "bad name"}, 400)
            pr = project_of(data)
            if role in M.ROLES:
                M.set_role(pr, name, role, M.HUMAN)
            elif role == "":
                M.clear_role(pr, name)
            else:
                return self.send_json({"ok": False, "error": "bad role"}, 400)
            return self.send_json({"ok": True})

        if url.path == "/api/mission":
            objective = str(data.get("objective") or "").strip()
            if not objective:
                return self.send_json({"ok": False, "error": "empty objective"}, 400)
            pr = project_of(data)
            if not pr.leads():
                return self.send_json({"ok": False, "error": "Pick a LEAD first"}, 400)
            M.mission_set(pr, objective, M.HUMAN)
            return self.send_json({"ok": True})

        if url.path == "/api/project/new":
            try:
                msg = M.project_new(str(data.get("name") or "").strip())
            except M.MapsError as e:
                return self.send_json({"ok": False, "error": str(e)}, 400)
            return self.send_json({"ok": True, "message": msg,
                                   "root": str((M.PROJECTS / str(data["name"]).strip()).resolve())})

        if url.path == "/api/maps/ask":
            pr = project_of(data)
            key = data.get("method")
            if key not in METHODS:
                return self.send_json({"ok": False, "error": "unknown method"}, 400)
            stage, name, path, job = METHODS[key]
            text = str(data.get("text") or "").strip()
            tid = str(data.get("task") or "")
            to = [n for n in (data.get("to") or []) if NAME_RE.match(str(n))] or pr.leads()
            if not to:
                return self.send_json({"ok": False, "error": "Pick a lead first (click an agent's role badge)."}, 400)
            doc = M.MAPSL_ROOT / path.split("#")[0]
            msg = (f"MAPS REQUEST — {stage} · {name}" + (f" · {tid}" if re.fullmatch(r"TASK-\d+", tid) else "") +
                   f" (from bigboss, project '{pr.name}')\n" + (f"{text}\n\n" if text else "\n") +
                   f"{job}\nMethod: {doc}" + (f"#{path.split('#')[1]}" if "#" in path else "") +
                   "\nAck via hcom now, then report back via hcom.")
            code, out, err = hcom(["send", "-b", *[f"@{t}" for t in to], "--intent", "request"], stdin=msg)
            return self.send_json({"ok": code == 0, "output": (out + err).strip(), "to": to})

        if url.path == "/api/maps/do":
            pr = project_of(data)
            act = data.get("action")
            tid = str(data.get("task") or "")
            agent = str(data.get("agent") or "")
            if act == "task_new":
                title = str(data.get("title") or "").strip()
                if not title:
                    return self.send_json({"ok": False, "error": "title required"}, 400)
                args = ["task", "new", title, "--outcome", str(data.get("outcome") or title),
                        "--risk", data.get("risk") if data.get("risk") in ("low", "medium", "high") else "medium"]
            elif act == "assign" and NAME_RE.match(agent):
                args = ["task", "assign", tid, agent] + (["--brief", str(data["brief"])] if data.get("brief") else [])
            elif act == "review" and data.get("verdict") in ("approved", "changes", "blocked"):
                args = ["task", "review", tid, "--verdict", data["verdict"]] + (
                    ["--notes", str(data["notes"])] if data.get("notes") else [])
            elif act == "insight" and data.get("kind") in ("insight", "idea", "experiment"):
                f = {k: str(data.get(k) or "").strip() for k in ("title", "obs", "value", "test")}
                if not all(f.values()):
                    return self.send_json({"ok": False, "error": "title, observation, value and next test are all required"}, 400)
                args = ["insight", data["kind"], f["title"], "--obs", f["obs"], "--value", f["value"], "--test", f["test"]]
            elif act == "decision":
                title = str(data.get("title") or "").strip()
                if not title:
                    return self.send_json({"ok": False, "error": "title required"}, 400)
                args = ["decision", "new", title]
            elif act == "friction":
                args = ["friction", "add", str(data.get("signal") or "").strip() or "-", "--class", "operator-request"]
            else:
                return self.send_json({"ok": False, "error": "unknown action"}, 400)
            if act not in ("task_new", "friction", "insight", "decision") and not re.fullmatch(r"TASK-\d+", tid):
                return self.send_json({"ok": False, "error": "bad task id"}, 400)
            p = subprocess.run([sys.executable, "-I", str(HERE / "maps" / "maps.py"), "--as", M.HUMAN,
                                "--project", str(pr.root), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=180, creationflags=NO_WINDOW)
            out = (p.stdout + p.stderr).strip()
            if act == "task_new" and p.returncode == 0 and data.get("from_msg"):
                new = re.search(r"TASK-\d+", out)
                lead = pr.leads()
                if new and lead:
                    M.notify(M.HUMAN, lead, f"bigboss turned message #{data['from_msg']} into {new.group(0)}: {title}\n"
                             f"Shape it (`maps task show {new.group(0)}`, fill the contract, `maps task ready`), "
                             f"then dispatch.", intent="request")
            if act == "decision" and p.returncode == 0:
                m = re.search(r"Decision record \(MAPSL template\): (.+)", out)
                body = str(data.get("text") or "").strip()
                if m and body:
                    f = Path(m.group(1).strip())
                    f.write_text(f.read_text(encoding="utf-8") + f"\n## Owner's decision (bigboss)\n\n{body}\n", encoding="utf-8")
                if m and pr.leads():
                    M.notify(M.HUMAN, pr.leads(), f"MAPS DECISION — bigboss recorded a decision: {title}\n{body}\n"
                             f"Record: {m.group(1).strip()}\nComplete the MAPSL decision template (context, "
                             f"alternatives, consequences, reverse-if) and apply it to the plan. Ack via hcom.",
                             intent="request")
            return self.send_json({"ok": p.returncode == 0, "output": out})

        if url.path == "/api/term":
            # Type into the agent's real window, exactly as if bigboss were at its keyboard.
            name = str(data.get("name") or "")
            if not NAME_RE.match(name):
                return self.send_json({"ok": False, "error": "bad name"}, 400)
            keys = {"enter": "", "esc": "\x1b", "up": "\x1b[A", "down": "\x1b[B", "tab": "\t",
                    "backspace": "\x7f", "1": "1", "2": "2", "3": "3", "y": "y", "n": "n"}
            key = data.get("key")
            if key:
                if key not in keys:
                    return self.send_json({"ok": False, "error": "unknown key"}, 400)
                args = ["term", "inject", name] + ([keys[key]] if keys[key] else []) + (["--enter"] if key == "enter" else [])
            else:
                text = " ".join(str(data.get("text") or "").split())
                if not text:
                    return self.send_json({"ok": False, "error": "empty"}, 400)
                if text.startswith("-"):
                    text = " " + text  # never parsed as an hcom flag
                args = ["term", "inject", name, text, "--enter"]
            code, out, err = hcom(args, timeout=10)
            return self.send_json({"ok": code == 0, "error": (err or out).strip() if code else ""})

        if url.path == "/api/kill":
            name = str(data.get("name") or "")
            if not NAME_RE.match(name):
                return self.send_json({"ok": False, "error": "bad name"}, 400)
            code, out, err = hcom(["kill", name])
            return self.send_json({"ok": code == 0, "output": (out + err).strip()})

        self.send_json({"error": "not found"}, 404)


WATCH_EVERY = 60  # seconds


def watchdog():
    """Stall / out-of-tokens watcher (maps watch --all) while the chat is open. Each alert is sent once."""
    import time
    time.sleep(20)
    while True:
        try:
            M.watch_once()
        except Exception as e:  # never take the chat down
            print(f"watchdog: {e}", file=sys.stderr)
        time.sleep(WATCH_EVERY)


def main():
    try:
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError:
        # Already running: just open it.
        webbrowser.open(f"http://{HOST}:{PORT}")
        return
    url = f"http://{HOST}:{PORT}"
    print(f"hcom chat running at {url}  (Ctrl+C to stop)")
    if "--no-browser" not in sys.argv:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    threading.Thread(target=watchdog, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
