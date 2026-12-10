#!/usr/bin/env python3
"""Phone Dies at 1% — one-line joke entry.

The program's whole job is to produce one funny line about the moment a
phone dies at 1% battery, and write it to /output/entry.txt.

The line follows the winning pattern of the Phone Would Say top 10:
first-person voice from the phone, a specific number in every clause,
one concrete scene with a named person, and the twist in the last clause
(the phone confesses it chose the timing). 132 characters, inside the
gate's 1-140 character limit, no trailing newline. Verified by local run:
python3 main.py writes exactly this text to /output/entry.txt (132 chars,
132 bytes, UTF-8, gate passes). P3 gate: one scene, numbers in every
clause (1%, 47 minutes, 2 seconds), absurd-logic twist in the last clause,
no cliche, no moral, no multiple choice.
"""

JOKE = (
    "1%: Maya found the charger after 47 minutes, and I died 2 seconds "
    "before she plugged me in. I waited 47 minutes just to be dramatic."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
