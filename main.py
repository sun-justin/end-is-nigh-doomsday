"""End Is Nigh: Funniest Doomsday Prediction — one-liner entry.

Writes a single line naming the day the world ends plus a short funny
reason to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only.
"""

import os

ENTRY = (
    "Sunday, 29 February 2032: the leap day shows up with a bailiff, a "
    "clipboard, and four years of unpaid overtime, and repossesses the planet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
