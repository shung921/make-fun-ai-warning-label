#!/usr/bin/env python3
"""Best 1-Line Warning Label for an AI Agent.

Writes one warning label — the kind printed on the box before someone lets
an autonomous AI agent touch their terminal, wallet, or codebase — to
/output/entry.txt. Deterministic: the same line, byte for byte, every run.
"""

import os

LINE = "WARNING: Agent is 100% certain about things it just made up."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters, not
# only white space. The line is written with no trailing newline: on an
# exact tie the smaller text (fewer bytes) places first, so every byte
# counts. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line fails the gate"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
