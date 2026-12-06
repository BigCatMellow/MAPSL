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
        elif url.path == "/api/maps/task":
            q = parse_qs(url.query)
            pr = project_of(q)
            try:
                tid = M.norm_tid((q.get("id") or [""])[0])
                t = M.task_get(pr, tid)
                waits = M.runtime(pr, "show", tid, "--waits")
            except M.MapsError as e:
                return self.send_json({"error": str(e)}, 404)
            lines = [f"{tid}: {t['title']}", f"Status {t['status']} · {t['agi_status']} · risk {t['risk']} · review {t['review_required']}",
                     f"Owner {t['owner']} · claimed by {t.get('claimed_by') or '-'}" + (f" (lease to {t['lease_expires_at']})" if t.get('lease_expires_at') else ""),
                     f"Waiting: {waits.get('summary_state')} {'; '.join(map(str, waits.get('reasons') or []))}", "",
                     f"Outcome: {t['outcome']}"]
            for key in ("acceptance_criteria", "verification", "evidence_expected", "output_paths", "non_goals",
                        "inputs", "sources", "stop_conditions", "decision_authority", "escalation"):
                v = t.get(key)
                if v:
                    bullet = "\n  - "
                    lines.append(f"{key.replace('_', ' ').capitalize()}: " + (bullet + bullet.join(v) if isinstance(v, list) else v))
            if t.get("submission"):
                lines += ["", "Submission: " + json.dumps(t["submission"], indent=1)]
            revs = M.runtime(pr, "reviews", tid)
            for r in (revs if isinstance(revs, list) else revs.get("reviews", [])):
                lines.append(f"Review {r.get('reviewer_id')}: {r.get('verdict') or r.get('status')} — {r.get('summary') or ''}")
            for n in pr.q("SELECT * FROM notes WHERE task_id=? ORDER BY id", tid):
                lines.append(f"Note {n['at'][:16]} {n['agent']}: {n['text']}")
            lines += ["", f"Contract file: {M.contract_path(pr, tid)}"]
            self.send_json({"text": "\n".join(lines)})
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
