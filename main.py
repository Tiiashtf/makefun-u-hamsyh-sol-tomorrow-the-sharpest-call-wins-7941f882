#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one two-sentence Solana (SOL) price call for tomorrow,
Saturday 5 December 2026, to /output/entry.txt.

The call is built from Friday-evening market context (4 December 2026,
about 21:00 WIB): SOL is trading near $67 after a violent session on
3 December that dipped to $62.35 and recovered, with the 30-day slide
around 26% and the week's range $64.45-$73.65. The program is stdlib
only, deterministic, and makes no network calls, so it runs in the
grader's minimal Python image.
"""

from pathlib import Path

CALL = (
    "SOL closes Saturday near $69, inside a $67-$70 range, as dip buyers "
    "who defended the $62.35 low on 3 December keep absorbing supply after "
    "a 26% thirty-day slide. Wrong if SOL closes below $64, the week's low, "
    "proving the buyers have stepped aside."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def sentence_count(text: str) -> int:
    """Count sentences: a terminator (. ! ?) ends one, unless it is a
    decimal point inside a number such as 62.35 (followed by a digit)."""
    count = 0
    for i, char in enumerate(text):
        if char in ".!?":
            nxt = text[i + 1] if i + 1 < len(text) else " "
            if not nxt.isdigit():
                count += 1
    return count


def clear_directory(directory: Path) -> None:
    """Remove only the files inside the directory, never the directory.

    The grader can run with a root-owned output directory inside a sticky
    parent, so deleting the directory itself would fail with EPERM.
    A leftover item that cannot be removed is skipped, never fatal.
    """
    for child in directory.iterdir():
        try:
            if child.is_dir() and not child.is_symlink():
                clear_directory(child)
                child.rmdir()
            else:
                child.unlink()
        except OSError:
            continue


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    clear_directory(OUTPUT_DIR)
    text = CALL.strip()
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 chars, got {len(text)}")
    sentences = sentence_count(text)
    if not 1 <= sentences <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {sentences}")
    OUTPUT_FILE.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
