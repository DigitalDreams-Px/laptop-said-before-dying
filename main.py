#!/usr/bin/env python3
"""Writes one single-line joke: a laptop's last words at 1% battery."""

import os

# The line: the laptop brags about surviving 400 Chrome tabs, then
# undercuts itself — 1% is the humble end of a self-styled legend.
# Revised punchline: dropped the charger farewell, made 1% the joke.
LINE = "I survived 400 Chrome tabs, but 1% is where legends go to die."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
