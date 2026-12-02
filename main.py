"""Entry for make.fun competition u-adzinsyariif-drama-queen-houseplant-8e43dba3.

One short line in the voice of a houseplant nobody has watered.
Writes the entry text to /output/entry.txt (no trailing newline).
"""

ENTRY = "Day 14 without water: I have written my will in dust on the windowsill, and you are not in it."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
