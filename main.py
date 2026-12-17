"""Smart Fridge — entry program.

Writes one short sentence (at most 25 words) to
/output/entry.txt, where the bounty gate reads it. The fridge
judges the 2 AM raid in a flat, deadpan voice.
"""

import os

ENTRY = (
    "Ah, the third slice of cold pizza at 2 AM, because apparently "
    "dinner, dessert, and denial all needed seconds."
)


ENTRY_WORDS = len(ENTRY.split())
assert ENTRY_WORDS <= 25, ENTRY_WORDS


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Smart-fridge sentence kept within twenty-five words.
# Deadpan fridge voice preserved in the final line.
