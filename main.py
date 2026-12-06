#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call (v3).

Writes one bold, checkable 2027 prediction about Bitcoin and AI to
/output/entry.txt. The line is a single sentence, 1-180 characters,
plain UTF-8, no trailing newline: exactly the text the judge reads.

Entry: Bitcoin passes $1 million in 2027 the day the first AI-managed
bitcoin ETF launches holding 100,000 BTC.

Why this line: it names Bitcoin, AI and 2027 together; it stakes a
bold falsifiable claim (a $1 million price tied to a dated public
event); it is concrete (a $1 million threshold, 100,000 BTC, an ETF
launch with disclosed holdings); it is one tight line; and its angle
is fresh — an AI-managed ETF launch, a public filing event a reader
in 2027 can check and call wrong, rather than another vague
"fund buys bitcoin" gesture.
"""

import os

ENTRY = (
    "Bitcoin passes $1 million in 2027 the day the first "
    "AI-managed bitcoin ETF launches holding 100,000 BTC."
)


def main():
    # Guard the gate before writing: the entry must be one line of
    # 1-180 UTF-8 characters, no leading/trailing whitespace, so an
    # invalid text can never reach the judge as a 0.
    encoded = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(ENTRY))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line with no padding")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and verify the written bytes are exactly the entry:
    # a silent truncation or encoding slip must fail loudly here.
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise ValueError("entry.txt does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
