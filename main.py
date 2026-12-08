"""The Office One-Liner Open -- one original office joke.

Writes the joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
using only the Python standard library.
"""

import os

LINE = (
    "My calendar is so full I had to book a meeting with myself "
    "just to eat lunch, and I still showed up late."
)


def _write(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )

    last_error = None
    for path in candidates:
        try:
            _write(path)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
