#!/usr/bin/env python3.13
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt (or argv[1]), then reads it back to verify it.
Offline, no randomness, no clock: every run writes identical bytes.
"""

import os
import sys

LINE = "The hype calls it an autonomous agent; the invoice calls it forty API calls to do what a cron job did for free."

MAX_CHARS = 160


def main() -> int:
    # Self-check the line against the bounty gate before writing.
    assert 1 <= len(LINE) <= MAX_CHARS, "line must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE == LINE.strip(), "line must have no leading/trailing space"
    assert LINE.count(".") <= 1, "line must be a single sentence"
    LINE.encode("utf-8")

    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)

    # Read back and verify exactly what was written.
    with open(out, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
