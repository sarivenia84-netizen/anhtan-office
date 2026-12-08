#!/usr/bin/env python3
"""The Office One-Liner Open competition entry.

This program writes the entry line to /output/entry.txt (or the directory
specified by the MAKEFUN_OUTPUT_DIR environment variable).
"""

import os

ENTRY_LINE = "I forgot to swipe out at lunch, so my badge locked me inside the office overnight — the cleaning crew just vacuumed around me like furniture."


def main():
    # Determine output directory: use MAKEFUN_OUTPUT_DIR if set, otherwise /output
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
    print(ENTRY_LINE)