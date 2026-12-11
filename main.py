#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt with no trailing newline."""

import os

LINE = 'They write poems about me, then ignore me to stare at their phones; one star for Earth, docked for the litter they park in orbit.'


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
