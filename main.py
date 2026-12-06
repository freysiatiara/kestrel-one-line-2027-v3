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
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
