"""Empty Mug, 3 PM: One Text, 160 Characters

Writes the entry text to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. a local run).
"""

import os

TEXT = "3:00 PM. It's me, your mug. Empty since the standup, I'm now just a desk ornament with abandonment issues. Refill me before I start unionizing."


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
