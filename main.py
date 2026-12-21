"""Grandpa's Funniest One-Liner — make.fun bounty entry.

Gag choice: a classic grandpa setup (grandma says he needs a hobby)
escalates into a very specific, petty grievance against a named
squirrel. The humour comes from the deadpan specificity — Gerald is
not just named, he is in debt, and grandpa is keeping score. It reads
in one breath, needs no context, and lands on the last clause.

The program is deterministic and standard-library only: it validates
the fixed entry, then writes it verbatim — one line, no trailing
newline — to ``/output/entry.txt``.
"""

from pathlib import Path
from typing import Final

ENTRY: Final = 'Your grandma says I need a hobby, so I named the squirrels. Gerald owes me money and he knows it.'

MAX_LENGTH: Final = 200
OUTPUT_PATH: Final = Path('/output/entry.txt')

__all__ = ['ENTRY', 'MAX_LENGTH', 'OUTPUT_PATH', 'main', 'validate']


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it is a valid one-liner.

    A valid entry is a non-empty string of at most 200 characters,
    with no leading/trailing whitespace and exactly one line.

    Raises:
        ValueError: If any of those conditions is violated.
    """
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    # Reject every line-break character splitlines() recognises, not
    # just '\n', so no embedded break can slip through as "one line".
    if len(entry.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    return entry


def main() -> None:
    """Validate the entry and write it to /output/entry.txt.

    The file contains exactly the one line, with no trailing newline,
    so downstream scoring sees the entry exactly as written.
    """
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open('w', encoding='utf-8', newline='') as f:
        f.write(entry)


if __name__ == "__main__":
    main()
