#!/usr/bin/env python3
"""Pre-dispatch freshness check for roadmap-row task briefs.

Before dispatching a task framed as "do X per row <N>" or "implement note
<path>", run this to catch the recurring failure mode where the dispatch
brief cites a design/exercise note as "current state" while the roadmap row
itself has a *later* "Updated <date>" entry the brief never read — i.e. the
work the brief wants done was already done. See memory
feedback_dispatched_already_merged_work.md (3 occurrences: session 13, 27,
and the 6.22 withhold/deny dispatch this script exists because of).

This is a read-only dispatch/intake check, not a merge or CI gate — there's no way to know
a dispatch brief's cited note automatically, so it's meant to be run by
hand (or by an agent) immediately before dispatching, not wired into CI.

Usage:
    scripts/check_dispatch_freshness.py <row-id> [--cited-note PATH]
    scripts/check_dispatch_freshness.py --expected-revision SHA --returned-revision SHA

Examples:
    scripts/check_dispatch_freshness.py 6.22
    scripts/check_dispatch_freshness.py 6.4 --cited-note work/notes/2026-09-09-6.4-destructive-action-first-exposure.md

Behavior:
    - Extracts the target row from work/roadmaps/CAPABILITY_CHECKLIST.md.
    - Finds every "Updated YYYY-MM-DD" (or "Re-verified YYYY-MM-DD")
      occurrence within that row's cell, prints them in order, and reports
      the latest one.
    - If --cited-note is given, parses the date out of its filename
      (YYYY-MM-DD prefix convention) and compares: if the row has an
      "Updated" entry dated *after* the note, prints a loud warning to read
      that update before dispatching anything from the note.
    - Roadmap mode: exit 1 on stale evidence, unavailable/missing rows, or
      invalid/missing dates in cited-note comparisons. Bare-row success means
      retrieval only, not freshness verification; invalid row dates fail.
    - Revision mode: compare the exact full commit IDs for a dispatched review
      and its returned result. Exit 1 on invalid/missing or mismatched IDs;
      preserve the returned evidence but do not consume it as current review.
      This checks subject freshness only, not review quality or independence.
      Obtain the expected subject from live authority, not the returned report.
"""
import argparse
from datetime import date
import re
import sys
from pathlib import Path

CHECKLIST = Path(__file__).resolve().parent.parent / "work/roadmaps/CAPABILITY_CHECKLIST.md"
DATE_RE = re.compile(r"\b(?:Updated|Re-verified)\s+(\d{4}[\d-]*)\b")
NOTE_DATE_RE = re.compile(r"(?<!\d)(\d{4}-\d+-\d+)(?!\d)")


def calendar_date(value: str) -> date:
    """Parse a canonical ISO calendar date, rejecting malformed evidence."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError(value)
    return date.fromisoformat(value)


def find_row_cell(text: str, row_id: str) -> str | None:
    for line in text.splitlines():
        match = re.match(r"^\|\s*(?:\[([^\]]+)\]\([^)]*\)|([^|]+))\s*\|", line)
        if match and (match.group(1) or match.group(2)).strip() == row_id:
            return line
    return None


def revision_matches(expected: str, returned: str) -> bool:
    """Strict comparison of full Git SHA-1 commit IDs, not proof of authority."""
    return bool(
        re.fullmatch(r"[0-9a-f]{40}", expected)
        and re.fullmatch(r"[0-9a-f]{40}", returned)
        and expected == returned
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("row_id", nargs="?", help='Roadmap row id, e.g. "6.22"')
    ap.add_argument("--cited-note", help="Path to the note a dispatch brief cites as current state")
    ap.add_argument("--expected-revision", help="Full live substantive commit ID")
    ap.add_argument("--returned-revision", help="Full commit ID named by returned review")
    args = ap.parse_args()

    if args.expected_revision is not None or args.returned_revision is not None:
        if args.row_id or args.cited_note:
            ap.error("revision mode and roadmap mode are separate")
        if not revision_matches(args.expected_revision or "", args.returned_revision or ""):
            print("STALE_OR_UNKNOWN_SUBJECT: do not consume as current review", file=sys.stderr)
            return 1
        print("SUBJECT_MATCH: exact revision IDs agree; review other criteria separately")
        return 0
    if not args.row_id:
        ap.error("provide a roadmap row or both revision IDs")

    if not CHECKLIST.exists():
        print(f"[advisory] {CHECKLIST} not found — freshness UNKNOWN.", file=sys.stderr)
        return 1

    text = CHECKLIST.read_text()
    cell = find_row_cell(text, args.row_id)
    if cell is None:
        print(f"[advisory] row '{args.row_id}' not found in {CHECKLIST.name} — freshness UNKNOWN.", file=sys.stderr)
        return 1

    raw_dates = DATE_RE.findall(cell)
    cells = [value.strip() for value in cell.strip("|").split("|")]
    if len(cells) == 6:
        print(f"Row {args.row_id} — source status: {cells[2]}; successor evidence: {cells[3]}")
    else:
        status = cells[2] if len(cells) > 2 else "?"
        print(f"Row {args.row_id} — status: {status}")
    try:
        dates = [calendar_date(value) for value in raw_dates]
    except ValueError as exc:
        print(f"Invalid roadmap date ({exc}); freshness UNKNOWN.", file=sys.stderr)
        return 1
    if dates:
        print(f"Update dates found in row (in document order): {', '.join(map(str, dates))}")
        print(f"LATEST update in row: {max(dates)}")
    else:
        print("No 'Updated <date>' / 'Re-verified <date>' markers found in this row.")

    if args.cited_note:
        note_path = Path(args.cited_note)
        note_dates = NOTE_DATE_RE.findall(note_path.name)
        if not note_dates:
            print(f"[advisory] could not parse a date out of note filename '{note_path.name}'; freshness UNKNOWN.", file=sys.stderr)
            return 1
        try:
            note_date = [calendar_date(value) for value in note_dates][0]
        except ValueError as exc:
            print(f"Invalid cited-note date ({exc}); freshness UNKNOWN.", file=sys.stderr)
            return 1
        print(f"Cited note date (from filename): {note_date}")
        later = [d for d in dates if d > note_date]
        if later:
            print(
                f"\n*** WARNING: row {args.row_id} has update(s) dated AFTER the cited note "
                f"({', '.join(map(str, later))} > {note_date}). Read that later update in the row "
                f"before dispatching anything from the note — the work it describes may "
                f"already be done. ***",
                file=sys.stderr,
            )
            return 1
        if not dates:
            print("No dated update markers: freshness UNKNOWN; inspect row and live evidence.", file=sys.stderr)
            return 1
        print("Cited note is at or after the row's latest dated update; inspect live evidence.")
    else:
        print("Row retrieved; freshness not assessed without a cited note.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
