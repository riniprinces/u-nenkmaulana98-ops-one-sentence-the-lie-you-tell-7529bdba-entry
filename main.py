#!/usr/bin/env python3
"""Emit the morning lie this entry is built around.

Gate contract (from the kit rules): a program writes one text to
/output/entry.txt, UTF-8, 1 to 240 characters. The judge brief adds the
harder part: one single sentence, no explanation, no second sentence,
and a specific remembered detail in a human voice beats a slogan.

So the line is a promise everyone makes at the bathroom mirror, told to
a face with toothpaste on its chin, while the evidence against it is
last night's 1:47 a.m. scroll ending on a stranger fixing a sink.
"""

import re
import sys
from pathlib import Path

LINE = (
    "I'll go to bed early tonight, I tell the mirror, toothpaste on my "
    "chin, as if the 1:47 a.m. scroll that ended on a stranger fixing a "
    "sink was just a one-off."
)

LIMIT = 240
DESTINATION = Path("/output/entry.txt")
TERMINATORS = re.compile(r"[.!?]")


def check(line):
    """Return a list of gate problems; empty means the line is valid."""
    problems = []
    if not line.strip():
        problems.append("blank entry")
    if len(line) > LIMIT:
        problems.append(f"{len(line)} characters exceeds {LIMIT}")
    if len(line.splitlines()) != 1:
        problems.append("entry spans more than one line")
    # Count sentence endings, ignoring the dots inside "a.m." so the
    # remembered timestamp does not read as extra sentences.
    endings = TERMINATORS.findall(line.replace("a.m.", "am"))
    if endings != ["."]:
        problems.append(f"expected one sentence, found endings {endings}")
    return problems


def emit(line, destination=DESTINATION):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


def main(argv=None):
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    emit(LINE)
    print(LINE)
    print(f"wrote {len(LINE)} characters to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
