"""The Houseplant's Long Memory — backhanded concern, nine days dry.

One line only: courtesy on the surface, the knife in the final clause.
"""

import os

LINE = (
    "Please don't worry about me — worry about yourself; "
    "anyone who forgets my water for nine days must be "
    "terribly thirsty too by now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
