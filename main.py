#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Deterministic entry writer: writes the final formula text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only. No network, no randomness, no time, no file reads.
The output is a fixed string, so two runs are byte-identical.
A gate self-check runs before every write: the entry must be 1-280
non-blank characters, or the program fails loudly instead of writing
an invalid entry.
"""

import os

ENTRY = (
    "HOOK 0-2s: 06:00 alarm, wallet $412>$438; VO 'I slept, my AI farmed\u2014' "
    "+ loop '03:30 broke'. CAP word-by-word, bold white, $/time yellow, low. "
    "RET 2-8s 02:00/03:30/05:00; 12s re-hook 'broke trade paid best'; "
    "24s bal; 28s 'tmw: cash out?' TOOLS 11Labs v3, CapCut, 9:16. Locks daily."
)


def main() -> None:
    # Gate self-check: fail loudly rather than write an invalid entry.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry must be 1-280 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, so the file must hold
    # exactly the entry text (280 chars) and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
