"""One-click start: Claude + Codex agents (if not already running), chat server, browser.

Run with pythonw so no console window appears.
"""
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = str(Path.home())
HCOM = shutil.which("hcom") or str(Path.home() / ".local" / "bin" / "hcom.exe")
URL = "http://127.0.0.1:8765"
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
DETACHED = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
AGENTS = ["claude", "codex"]


def running_tools():
    try:
        out = subprocess.run([HCOM, "list", "--json"], capture_output=True, text=True,
                             encoding="utf-8", timeout=20, creationflags=NO_WINDOW).stdout
        return {a.get("tool") for a in json.loads(out) if a.get("status") != "inactive"}
    except Exception:
        return set()


def server_up():
    try:
        urllib.request.urlopen(URL + "/api/agents", timeout=2)
        return True
    except Exception:
        return False


def main():
    have = running_tools()
    for tool in AGENTS:
        if tool not in have:
            subprocess.Popen([HCOM, tool], cwd=HOME, creationflags=NO_WINDOW,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    if not server_up():
        pyw = Path(sys.executable).with_name("pythonw.exe")
        subprocess.Popen([str(pyw if pyw.exists() else sys.executable), "-I",
                          str(HERE / "server.py"), "--no-browser"],
                         cwd=str(HERE), creationflags=NO_WINDOW | DETACHED,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(40):
            if server_up():
                break
            time.sleep(0.25)

    webbrowser.open(URL)


if __name__ == "__main__":
    main()
