#!/usr/bin/env python3
"""
Clean dialogue CSV by removing embedded .ogg Media references,
even when they are directly followed by dialogue text.
"""

import csv
import re

INPUT_FILE = "genshin_dialogue.csv"
OUTPUT_FILE = "genshin_dialogue_clean.csv"

# Regex: match Media:...ogg (non-greedy up to .ogg), possibly followed by whitespace
OGG_PATTERN = re.compile(r"Media:.*?\.ogg\s*", re.IGNORECASE)

def clean_line(text: str) -> str:
    """Remove Media:...ogg references from a text string."""
    return OGG_PATTERN.sub("", text).strip()

def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as infile, \
         open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:

        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
        writer.writeheader()

        removed_count = 0
        total = 0

        for row in reader:
            total += 1
            original = row["line"]
            cleaned = clean_line(original)
            if cleaned != original:
                removed_count += 1
            row["line"] = cleaned
            writer.writerow(row)

    print(f"Processed {total} rows. Removed {removed_count} Media:...ogg references.")
    print(f"Cleaned CSV written to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()