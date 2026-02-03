#!/usr/bin/env python3
"""
Strip all columns except dialogue text from a character-specific file.

- Reads characters.txt (must contain exactly one character name).
- Uses that name (lowercased) + ".txt" as both input and output filename.
- Input file is expected to be a CSV with a 'line' column.
- Output file will be plain text, one dialogue line per line.
"""

import csv
import sys
import os

CHAR_FILE = "characters.txt"

def main():
    # Load character name
    with open(CHAR_FILE, "r", encoding="utf-8") as f:
        names = [line.strip() for line in f if line.strip()]

    if len(names) != 1:
        sys.exit(f"Error: {CHAR_FILE} must contain exactly one character name, found {len(names)}")

    char_name = names[0]
    filename = f"{char_name.lower()}.csv"

    if not os.path.exists(filename):
        sys.exit(f"Error: Input file {filename} not found")

    # Read CSV and extract only dialogue lines
    lines = []
    with open(filename, "r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        if "line" not in reader.fieldnames:
            sys.exit("Error: Input file must be a CSV with a 'line' column")
        for row in reader:
            text = row["line"].strip()
            if text:
                lines.append(text)

    # Overwrite the same file with plain text lines
    with open(filename, "w", encoding="utf-8") as outfile:
        for line in lines:
            outfile.write(line + "\n")

    print(f"Processed {len(lines)} dialogue lines for {char_name}, written to {filename}")

if __name__ == "__main__":
    main()