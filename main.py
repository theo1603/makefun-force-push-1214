#!/usr/bin/env python3
"""Write one Friday force-push excuse to /output/entry.txt.

Falls back to ./output/entry.txt when /output is not writable.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Sorry — I force-pushed main this Friday at 98% confidence; "
    "the other 2% was your weekend, now recoverable only via reflog."
)


def main() -> None:
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
