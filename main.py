"""Just One More Dependency: write the frozen one-line entry to /output/entry.txt.

The entry text is the competition submission and must stay byte-identical;
only the surrounding scaffolding may change.
"""

import os

ENTRY = "I need one alt-text package for 4,000 product photos; without it, screen readers sell our CEO to blind shoppers as 'elderly raccoon, $19.99, free returns.'"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write ENTRY verbatim (no trailing newline) to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
