"""One Emoji for Your Wallet Today -- v2 entry.

Writes exactly one emoji to the contest output file:
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The emoji: LOW BATTERY (U+1FAAB).
"""

import os

# U+1FAAB LOW BATTERY -- the wallet is at 0%: drained by gas fees,
# farmed on an empty tank, no charge left before payday.
EMOJI = "\U0001FAAB"


def output_path() -> str:
    """Return the contest output path for the entry text."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        # Exactly one emoji, no trailing newline, no extra text.
        handle.write(EMOJI)


if __name__ == "__main__":
    main()
