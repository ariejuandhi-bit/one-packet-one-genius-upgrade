"""One Packet, One Genius Upgrade — make.fun bounty entry.

Writes the single-sentence entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Crisp the drained noodles in a hot pan with their seasoning until lacy "
    "and golden, then splash back a little broth so crisp edges meet silky, "
    "savory strands."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
