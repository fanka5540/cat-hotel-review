"""Entry for the make.fun contest "Cat Hotel Review: One Line, No Mercy".

Writes a single-line cat hotel review to /output/entry.txt.
"""

import os

LINE = "The staff opened my can four minutes late. I have informed the authorities. One star."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
