"""Sell Sunscreen to a Vampire — one-line entry for make.fun.

Writes a single sales line (at most 199 characters) to /output/entry.txt.
Pure standard library, fully deterministic.
"""

import os

LINE = (
    "Six centuries of dodging sunrise ends today: SPF 50, blood-orange "
    "scent, no mirror required — eternity is too long to spend indoors, "
    "and the beach is finally on the menu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
