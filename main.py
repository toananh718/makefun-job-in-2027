#!/usr/bin/env python3
"""My job in 2027, in one sharp line.

By then the AI does the coding, the reviewing, and — when something
breaks — the blaming. The human's remaining job is taking the fall.
(And, apparently, still reading the ticket it filed against them.)
The entry is written to /output/entry.txt for the make.fun bounty.
"""

from pathlib import Path

LINE = (
    "By 2027 my AI will write the code, review its own code, and "
    "file a ticket blaming me for the bug it introduced."
)

DESTINATION = Path("/output/entry.txt")


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
