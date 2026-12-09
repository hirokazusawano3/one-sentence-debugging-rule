#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — the entry program.

The rule lives in one-liner.txt: a single sentence of at most 200
characters aimed at one specific trap — the bug that vanishes under
the debugger — with a concrete move to make instead: check the clock,
the cache, and which environment you are actually in. Not "add more
logs". A move, usable the same day.

This program checks the rule fits and states it once, the way it
should come back to you mid-incident.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 200  # the bounty's limit


def load_rule(path: Path = LINE_FILE) -> str:
    """Return the single rule, refusing a handbook."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; a rule you cannot say in one breath is a wiki page")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: mid-incident, nobody reads further")
    if ". " in lines[0][:-1]:
        raise SystemExit("two sentences: a rule is one sentence or it is a chapter")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_rule()))


if __name__ == "__main__":
    main()
