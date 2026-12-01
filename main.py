"""The Dinner Table Argument Line.

Writes one sharp, funny, unpopular food opinion to /output/entry.txt.
Python standard library only; no network access.
"""

import os

LINE = (
    "Anyone who says \"I'm not hungry\" and then eats off your plate "
    "is not a guest, they're a tax collector."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
