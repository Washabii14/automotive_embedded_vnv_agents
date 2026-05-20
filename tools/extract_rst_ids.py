#!/usr/bin/env python3
"""Extract requirement IDs from SysRS/SRS reStructuredText files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQ_DIRECTIVE = re.compile(
    r"^\.\.\s+(?:req|requirement)::\s+(\S+)",
    re.MULTILINE,
)
REQID_FIELD = re.compile(r"^:reqid:\s*(\S+)\s*$", re.MULTILINE)
TRACESTO_FIELD = re.compile(r"^:tracesto:\s*(.+)\s*$", re.MULTILINE)


def extract_from_text(text: str) -> list[dict[str, str | None]]:
    entries: list[dict[str, str | None]] = []
    seen: set[str] = set()

    for match in REQ_DIRECTIVE.finditer(text):
        rid = match.group(1)
        if rid not in seen:
            seen.add(rid)
            entries.append({"id": rid, "source": "directive"})

    for match in REQID_FIELD.finditer(text):
        rid = match.group(1)
        if rid not in seen:
            seen.add(rid)
            entries.append({"id": rid, "source": ":reqid:"})

    return entries


def extract_tracesto(text: str) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    lines = text.splitlines()
    current_id: str | None = None
    for line in lines:
        m_req = REQ_DIRECTIVE.match(line)
        if m_req:
            current_id = m_req.group(1)
            continue
        m_id = REQID_FIELD.match(line)
        if m_id:
            current_id = m_id.group(1)
            continue
        m_trace = TRACESTO_FIELD.match(line)
        if m_trace and current_id:
            pairs.append((current_id, m_trace.group(1).strip()))
    return pairs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rst_files", nargs="+", type=Path)
    parser.add_argument("--tracesto", action="store_true", help="Print id -> tracesto pairs")
    args = parser.parse_args()

    all_ids: list[str] = []
    for path in args.rst_files:
        if not path.is_file():
            print(f"error: not found: {path}", file=sys.stderr)
            return 1
        text = path.read_text(encoding="utf-8", errors="replace")
        print(f"# {path}")
        if args.tracesto:
            for rid, parent in extract_tracesto(text):
                print(f"{rid}\t{parent}")
        else:
            for entry in extract_from_text(text):
                print(entry["id"])
                all_ids.append(str(entry["id"]))
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
