import os

# Entry for make.fun: Sell a Comb to a Bald Man in One Line.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Attention, monks under a vow of silence: our loudest megaphone ever, now half price at $9.99 — tell absolutely no one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
