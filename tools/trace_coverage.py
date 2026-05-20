#!/usr/bin/env python3
"""Compare SRS IDs in .rst requirements vs traces in .md test specs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from extract_rst_ids import extract_from_text
except ImportError:
    from tools.extract_rst_ids import extract_from_text  # type: ignore

# SRS / SYS style IDs in rst and md
ID_PATTERN = re.compile(
    r"\b((?:SRS|SYS|CRS)-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\b"
)
TRACES_LINE = re.compile(r"^\s*\|?\s*Traces?\s*\|?\s*:?\s*(.+)$", re.IGNORECASE | re.MULTILINE)
TRACES_TABLE_ROW = re.compile(
    r"^\|\s*Traces?\s*\|\s*(.+?)\s*\|",
    re.IGNORECASE | re.MULTILINE,
)
TC_HEADING = re.compile(r"^##\s+(TC-[\w-]+)", re.MULTILINE)
TC_ID_INLINE = re.compile(r"\bTC-[\w-]+\b")


def ids_from_rst(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    found = {str(e["id"]) for e in extract_from_text(text)}
    if found:
        return found
    # Fallback if project uses non-standard RST without .. req:: directives
    return set(m.group(1) for m in ID_PATTERN.finditer(text))


def ids_from_md_testspec(path: Path) -> tuple[set[str], set[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    traced: set[str] = set()
    test_cases: set[str] = set()

    for m in TC_HEADING.finditer(text):
        test_cases.add(m.group(1))

    for m in TRACES_LINE.finditer(text):
        blob = m.group(1)
        traced.update(ID_PATTERN.findall(blob))

    for m in TRACES_TABLE_ROW.finditer(text):
        traced.update(ID_PATTERN.findall(m.group(1)))

    # Trace matrix: count SRS as covered only when a test case ID is listed in column 2
    if "## Trace matrix" in text:
        matrix_section = text.split("## Trace matrix", 1)[1].split("\n##", 1)[0]
        for line in matrix_section.splitlines():
            if not line.strip().startswith("|") or line.strip().startswith("|--"):
                continue
            cells = [c.strip() for c in line.split("|") if c.strip()]
            if len(cells) < 2 or cells[0].lower() == "srs id":
                continue
            srs_matches = ID_PATTERN.findall(cells[0])
            if srs_matches and (TC_HEADING.search(cells[1]) or TC_ID_INLINE.search(cells[1])):
                traced.update(srs_matches)
    return traced, test_cases


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--requirements", "-r", type=Path, required=True, help="SRS or SysRS .rst")
    parser.add_argument("--testspec", "-t", type=Path, help="Test spec .md")
    parser.add_argument("--sysrs", type=Path, help="Optional SysRS for alignment-only mode")
    parser.add_argument("--srs", type=Path, help="Optional SRS when comparing sysrs to srs")
    args = parser.parse_args()

    if args.sysrs and args.srs:
        sys_ids = ids_from_rst(args.sysrs)
        srs_ids = ids_from_rst(args.srs)
        print("=== SysRS → SRS alignment ===")
        print(f"SysRS IDs: {len(sys_ids)}")
        print(f"SRS IDs:   {len(srs_ids)}")
        print("\nSRS without SysRS-like overlap (heuristic):")
        for sid in sorted(srs_ids - sys_ids)[:50]:
            print(f"  {sid}")
        extra = len(srs_ids - sys_ids) - 50
        if extra > 0:
            print(f"  ... and {extra} more")
        return 0

    if not args.requirements.is_file():
        print(f"error: not found: {args.requirements}", file=sys.stderr)
        return 1

    req_ids = ids_from_rst(args.requirements)
    print(f"Requirements file: {args.requirements}")
    print(f"Requirement IDs found: {len(req_ids)}")

    if not args.testspec:
        for rid in sorted(req_ids):
            print(rid)
        return 0

    if not args.testspec.is_file():
        print(f"error: not found: {args.testspec}", file=sys.stderr)
        return 1

    traced, tcs = ids_from_md_testspec(args.testspec)
    covered = req_ids & traced
    untested = req_ids - traced
    orphans = traced - req_ids

    print(f"\nTest spec: {args.testspec}")
    print(f"Test cases: {len(tcs)}")
    print(f"Traced SRS/SYS IDs in spec: {len(traced)}")
    print(f"Covered: {len(covered)} / {len(req_ids)} ({100 * len(covered) // max(len(req_ids), 1)}%)")

    if untested:
        print("\n--- Untested requirement IDs ---")
        for rid in sorted(untested):
            print(rid)

    if orphans:
        print("\n--- Orphan traces (not in requirements file) ---")
        for rid in sorted(orphans):
            print(rid)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
