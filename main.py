#!/usr/bin/env python3
"""GPS Lost Line - make.fun entry.

Writes one joke line, spoken by a GPS unit to a driver who is lost,
to /output/entry.txt.
"""

import os

LINE = "Make a U-turn when possible. If possible never comes, just keep driving \u2014 I will pretend this was the route all along."


def main() -> None:
    if not LINE or not LINE.strip():
        raise SystemExit("entry line is empty")
    if len(LINE) > 200:
        raise SystemExit("entry line is %d characters, over the 200 limit" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what was written and confirm it is exactly the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the entry line")


if __name__ == "__main__":
    main()
