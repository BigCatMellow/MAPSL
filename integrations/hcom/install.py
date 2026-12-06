#!/usr/bin/env python3
"""Install the hcom team integration (chat window, `maps` adapter, Projects control folder).

Preview by default: nothing is written without --apply. Files you've changed
locally are reported as DIFFERS and left alone unless you also pass --force
(the old file is then kept as <name>.bak). `{{HOME}}` in the shipped files
becomes your home folder.

    python integrations/hcom/install.py            # preview
    python integrations/hcom/install.py --apply    # install / update
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
HOME = Path.home()

# shipped folder/file -> installed location
TARGETS = [
    (SRC / "chat", HOME / "hcom-chat"),
    (SRC / "control", HOME / "Projects" / "_control"),
    (SRC / "bin" / "maps.cmd", HOME / ".local" / "bin" / "maps.cmd"),
    (SRC / "bin" / "maps", HOME / ".local" / "bin" / "maps"),
    (SRC / "global" / "claude-CLAUDE.md", HOME / ".claude" / "CLAUDE.md"),
    (SRC / "global" / "codex-AGENTS.md", HOME / ".codex" / "AGENTS.md"),
]
EMPTY_DIRS = [HOME / "Projects" / "_worktrees", HOME / "Projects" / "_archive"]

HCOM_NOTES = (
    "You are on a MAPSL team coordinated through hcom (the human owner is bigboss). FIRST read "
    "{control}\\TEAM.md and follow its read-on-load order: your tool notes, your role brief once your role "
    "arrives ([MAPS role: ...] comes with every message), the project's AGENTS.md, then the MAPSL method as "
    "needed. Run `maps status` whenever you start, finish or get stuck. Ack via hcom, then report via hcom. "
    "If bigboss just asks you something directly, answer directly."
)


def render(path):
    data = path.read_bytes()
    try:
        return data.decode("utf-8").replace("{{HOME}}", str(HOME)).encode("utf-8")
    except UnicodeDecodeError:
        return data


def pairs():
    for src, dst in TARGETS:
        if src.is_dir():
            for f in sorted(src.rglob("*")):
                if f.is_file() and "__pycache__" not in f.parts:
                    yield f, dst / f.relative_to(src)
        else:
            yield src, dst


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="write files (default: preview only)")
    ap.add_argument("--force", action="store_true", help="also replace files that differ (keeps .bak)")
    a = ap.parse_args()
    counts = {}
    for src, dst in pairs():
        want = render(src)
        if not dst.exists():
            state = "CREATE"
        elif dst.read_bytes().replace(b"\r\n", b"\n") == want.replace(b"\r\n", b"\n"):  # ignore line endings
            state = "same"
        else:
            state = "REPLACE" if a.force else "DIFFERS"
        counts[state] = counts.get(state, 0) + 1
        if state != "same":
            print(f"{state:8} {dst}")
        if a.apply and state in ("CREATE", "REPLACE"):
            dst.parent.mkdir(parents=True, exist_ok=True)
            if state == "REPLACE":
                shutil.copy2(dst, dst.with_name(dst.name + ".bak"))
            dst.write_bytes(want)
    for d in EMPTY_DIRS:
        if not d.exists():
            print(f"{'CREATE':8} {d}\\")
            if a.apply:
                d.mkdir(parents=True)
    desktop = HOME / "Desktop"
    lnk = desktop / "hcom Chat.lnk"
    if desktop.is_dir() and not lnk.exists():
        # One click: starts missing Claude/Codex agents, the chat server, and opens the chat window.
        pyw = Path(sys.executable).with_name("pythonw.exe")
        print(f"{'CREATE':8} {lnk}  (launches agents + server + chat)")
        if a.apply:
            ps = (f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut('{lnk}');"
                  f"$s.TargetPath='{pyw}';$s.Arguments='-I \"{HOME / 'hcom-chat' / 'launch.py'}\"';"
                  f"$s.WorkingDirectory='{HOME / 'hcom-chat'}';$s.Save()")
            psexe = shutil.which("powershell") or str(Path(os.environ.get("SystemRoot", r"C:\Windows"))
                                                     / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe")
            if Path(psexe).exists():
                subprocess.run([psexe, "-NoProfile", "-Command", ps], capture_output=True)
            else:
                print("  (PowerShell not found: create the shortcut by hand, target pythonw launch.py)")
    hcom = shutil.which("hcom")
    if hcom:
        notes = HCOM_NOTES.format(control=HOME / "Projects" / "_control")
        if a.apply:
            subprocess.run([hcom, "config", "name_export", "MAPS_AGENT"], capture_output=True)
            subprocess.run([hcom, "config", "notes", notes], capture_output=True)
            print("hcom config: name_export=MAPS_AGENT, notes -> _control\\TEAM.md")
        else:
            print("hcom config would be set: name_export=MAPS_AGENT, notes -> _control\\TEAM.md")
    else:
        print("hcom not found on PATH: install hcom, then rerun with --apply to set its config")
    summary = ", ".join(f"{k.lower()} {v}" for k, v in sorted(counts.items()))
    print(f"\n{'Applied' if a.apply else 'Preview'}: {summary}"
          + ("" if a.apply else "\nNothing written. Rerun with --apply (add --force to replace DIFFERS files)."))
    if counts.get("DIFFERS"):
        print("DIFFERS = your installed copy has local changes; compare before using --force.")


if __name__ == "__main__":
    main()
