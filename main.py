#!/usr/bin/env python3
"""One-line forecast: Bitcoin and AI agents in 2027.

Writes a single honest, hedged, checkable prediction to /output/entry.txt.
Stdlib only, no network, no model calls. Writes only to /output.
"""

import os

LINE = "I reckon there's a 2-in-3 chance an AI agent makes its first million-dollar bitcoin trade on its own by the end of 2027."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
