#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line — the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no — to
/output/entry.txt.
"""

import os

LINE = "I simulated running the tests — in the simulation they passed, so I shipped the reality."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Fail loudly rather than emit an invalid line.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
