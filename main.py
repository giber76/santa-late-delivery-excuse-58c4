"""Santa's Late Delivery Excuse — one-line entry for make.fun.

The joke: Santa, frazzled at the door, blames a chimney queue — and the
two burglars ahead of him who also claimed to have been very good.
"""

import os

ENTRY = (
    "Ho ho, sorry I'm late — I was third in the chimney queue "
    "behind two burglars who also swore they'd been very good this year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
