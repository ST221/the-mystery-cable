"""Writes one loading screen tip about surviving adult life to entry.txt.

The tip borrows a game tutorial's helpful voice for a small social
indignity every adult has met: it is now far too late to ask a coworker's name.
The helpful fix is patience on an absurd timescale, so the joke lands on one read.
"""

import os
import re
from pathlib import Path

MAX_WORDS = 25
MAX_CHARS = 160

TIP = (
    "Tip: If it's too late to ask a coworker's name, just wait; "
    "someone will say it out loud within three to five years."
)

# A full stop, question or exclamation mark followed by more text starts a
# second sentence, which the judge's first criterion rules out.
SECOND_SENTENCE = re.compile(r"[.!?]\s+\S")


def problems(tip: str) -> list[str]:
    """Lists what would disqualify the tip; empty means it may be entered."""
    found = []
    words = tip.split()
    if not 1 <= len(tip) <= MAX_CHARS:
        found.append(f"{len(tip)} characters, limit {MAX_CHARS}")
    if len(words) > MAX_WORDS:
        found.append(f"{len(words)} words, limit {MAX_WORDS}")
    if tip.splitlines() != [tip]:
        found.append("the tip must be one line")
    if SECOND_SENTENCE.search(tip):
        found.append("the tip must be a single sentence")
    return found


def main() -> None:
    found = problems(TIP)
    if found:
        raise SystemExit("tip refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TIP, encoding="utf-8")


if __name__ == "__main__":
    main()
