#!/usr/bin/env python3
"""
Filter dialogue CSV by characters listed in a config file.

Usage:
    1. Create a config file (e.g. characters.txt) with one character name per line.
       Example:
           Paimon
           Boatman
           Zhongli

    2. Run this script in the same folder as genshin_dialogue.csv and characters.txt:
           python filter_dialogue.py

    3. It will produce filtered_dialogue.csv containing only those characters' lines.
"""

import csv

INPUT_FILE = "genshin_dialogue.csv"
CONFIG_FILE = "characters.txt"
OUTPUT_FILE = "filtered_dialogue.csv"


def load_characters(config_file):
    """Read character names from config file (one per line)."""
    with open(config_file, "r", encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def filter_dialogue(input_file, characters):
    """Yield rows from input_file where speaker is in characters set."""
    with open(input_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["speaker"] in characters:
                yield row


def save_filtered(rows, output_file):
    """Write filtered rows to a new CSV."""
    rows = list(rows)
    if not rows:
        print("No matching lines found.")
        return
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    characters = load_characters(CONFIG_FILE)
    print(f"Loaded {len(characters)} characters from {CONFIG_FILE}: {characters}")

    filtered_rows = list(filter_dialogue(INPUT_FILE, characters))
    print(f"Found {len(filtered_rows)} matching lines.")

    save_filtered(filtered_rows, OUTPUT_FILE)
    print(f"Filtered dialogue written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()