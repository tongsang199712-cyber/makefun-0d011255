"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's plea to /output/entry.txt, falling back to ./entry.txt
beside the script when /output is not writable.
"""

import os
import sys

TEXT = (
    "3:00 PM. It's me, your mug. Empty since the standup, I'm now just a "
    "desk ornament with abandonment issues. Refill me before I unionize."
)


def target_path():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    # One text, 160 characters max: guard both so an edit cannot break it.
    assert "\n" not in TEXT
    assert len(TEXT) <= 160, len(TEXT)
    path = target_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    # Echo to stdout so a local run shows the entry without opening files.
    print(TEXT)
    print(f"({len(TEXT)} characters, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
