import re
import random
import sys
from collections import Counter
import pyperclip  # pip install pyperclip

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z0-9' ]", "", text)  # keep alphanumeric + apostrophes
    return text

def analyze_dialogue(file_path, top_n_words=20, sample_size=5):
    # Read file as plain text, one line = one dialogue entry
    with open(file_path, encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    clean_lines = [clean_text(l) for l in lines]

    # Word frequency
    words = " ".join(clean_lines).split()
    freq = Counter(words).most_common(top_n_words)

    # Style summary
    avg_len = sum(len(l.split()) for l in clean_lines) / max(1, len(clean_lines))
    num_questions = sum(1 for l in lines if "?" in l)
    num_exclaims = sum(1 for l in lines if "!" in l)
    style_summary = {
        "num_lines": len(lines),
        "avg_words_per_line": round(avg_len, 2),
        "percent_questions": round(100 * num_questions / max(1, len(lines)), 1),
        "percent_exclaims": round(100 * num_exclaims / max(1, len(lines)), 1),
    }

    # Representative samples
    shortest = min(lines, key=lambda l: len(l.split())) if lines else ""
    longest = max(lines, key=lambda l: len(l.split())) if lines else ""
    samples = random.sample(lines, min(sample_size, len(lines)))

    # Build output string
    output = []
    output.append(f"=== ANALYSIS OF {file_path} ===")
    output.append(f"Style Summary: {style_summary}")
    output.append(f"Top Words: {freq}")
    output.append(f"Shortest Line: {shortest}")
    output.append(f"Longest Line: {longest}")
    output.append(f"Sample Lines: {samples}")
    result_text = "\n".join(output)

    # Print to console
    print(result_text)

    # Copy to clipboard
    pyperclip.copy(result_text)
    print("\n(All results copied to clipboard.)")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_dialogue.py <text_file>")
        sys.exit(1)
    file_path = sys.argv[1]
    analyze_dialogue(file_path)