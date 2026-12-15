#!/usr/bin/env python3
"""Funniest 3 AM trading bot status line.

Writes one short overnight status ping to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR when set, else /output). The line is
built to scan like a real alert at a glance -- a named human, a
timestamp, a position, an exact loss -- and then land its second
beat: the bot has quietly reclassified the trade and outsourced the
exit to the human's alarm clock. Pure standard library, no network,
deterministic.
"""

import os
import re

# The status line itself. Kept as one literal so what is reviewed in
# the repository is byte-for-byte what the judge reads.
STATUS_LINE = (
    "Dave, 03:07 status: your 'free money' SOL long is down $412, "
    "so I renamed it tuition and set the stop-loss to your 7 AM alarm."
)

MAX_CHARS = 140


def check_line(line):
    """Refuse to ship anything the gate or the brief would reject."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"status line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if not line.strip():
        raise SystemExit("status line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("status line must be a single line")
    # Sentence-ending punctuation counts only when followed by space
    # or end of text, so figures like $412.50 never read as a stop.
    stops = re.findall(r"[.!?](?:\s|$)", line)
    if len(stops) > 1:
        raise SystemExit(f"status line reads as {len(stops)} sentences, want one")
    # It has to read as an overnight alert, not a generic joke with
    # trading words taped on: a small-hours timestamp the half-asleep
    # human can place, and an exact amount so the damage is scannable
    # in one glance. If a future edit drops either, fail here rather
    # than in front of the judge.
    if not re.search(r"\b0[0-5]:[0-5]\d\b", line):
        raise SystemExit("status line needs a small-hours timestamp like 03:07")
    if not re.search(r"\$\d", line):
        raise SystemExit("status line needs an exact dollar amount")
    # The gate reads UTF-8; prove the line encodes cleanly as such.
    line.encode("utf-8")
    return line


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def main():
    line = check_line(STATUS_LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Read back what landed on disk; a silent short write is worse
    # than a loud failure at 3 AM.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise SystemExit("entry.txt on disk does not match the status line")
    print(f"wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
