"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup line
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

# The honest popup: 40 unsaved tabs, three days of snoozing, a 2 a.m. deadline.
ENTRY = (
    "Restart Required: your 40 unsaved tabs will not survive this update. "
    "We've waited 3 days \u2014 your 2 a.m. deadline can wait, Windows cannot."
)


def main() -> None:
    if not ENTRY or len(ENTRY) > 199 or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one non-empty line of 1-199 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
