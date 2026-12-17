"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence to /output/entry.txt: the message
the fridge drops in the family group chat on the fourth door opening.
"""

import os

LINE = (
    "Family update, 2 AM, fourth opening: "
    "the mustard has seen more of you tonight than your pillow has."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
