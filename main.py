#!/usr/bin/env python3
"""Write one roast of overhyped AI agents to /output/entry.txt.

Entry for the make.fun bounty "Best One-Line Roast of AI Agents Wins"
($2, https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line, at most 160
characters, roasting overhyped AI agents. The joke aims at the hype
itself -- the pitch promised an employee that never sleeps, and what
arrived is an intern that never stops, never doubts itself, and bills
by the token. One sentence, one breath, no setup needing a second line.
"""

import os
from pathlib import Path

LINE = (
    "We were promised an employee that never sleeps; we got an intern "
    "that never stops, never doubts itself, and bills by the token."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
