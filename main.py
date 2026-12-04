"""Entry for the make.fun bounty: Sell a Comb to a Bald Man in One Line.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = 'Attention, monks under a vow of silence: our loudest megaphone ever, now half price at $9.99 — tell absolutely no one.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
