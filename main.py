"""Entry writer for the Just One More Dependency one-liner bounty.

The judged artifact is a single line of text. This module keeps that line
in one constant and writes it, unchanged, to the path the gate reads.
Nothing here may alter the entry wording: the tournament froze it, and
any edit to the line itself would ship an unjudged candidate.
"""

import os

# Frozen tournament winner (155 characters, one line, gate is 1-200).
ENTRY = "I need one alt-text package for 4,000 product photos; without it, screen readers sell our CEO to blind shoppers as 'elderly raccoon, $19.99, free returns.'"

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> int:
    """Write ENTRY to *path* as UTF-8 with no trailing newline.

    Returns the number of characters written so a caller (or a local
    gate check) can confirm the 1-200 character limit without
    re-reading the file.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return len(ENTRY)


def main() -> None:
    """Console entry point: emit the frozen line to the gate path.

    The character count is asserted here rather than printed, so a
    future edit that breaks the 1-200 gate fails loudly in local runs
    while the judged run stays silent and writes only the entry file.
    """
    written = write_entry()
    assert 1 <= written <= 200, f"entry length {written} outside gate"


if __name__ == "__main__":
    main()
