"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The line: 196 characters, one plain-text line, no trailing newline issues.
Deterministic: the same line every run, no randomness, no network.
"""

import os

# The popup line. 196 chars. Three specific casualties, one fake choice.
ENTRY_LINE = (
    "Restart required. In 60 seconds we'll close your 47 unsaved tabs, "
    "the report you haven't saved since 9 AM, and the meeting you're "
    "presenting in right now. [Restart now] [Pretend you have a choice]"
)


def write_entry(path: str) -> None:
    """Write the popup line to path, creating parent dirs as needed."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    # Gate self-check: 1-199 chars, UTF-8, not only whitespace.
    text = ENTRY_LINE
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars"
    assert text.strip(), "entry is only whitespace"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
