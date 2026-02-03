#!/usr/bin/env python3
"""
Scrape Genshin Impact Fandom Dialogue pages into a CSV file.
Captures only non-Traveler lines (those with bolded speaker names).
Logs progress with page names and speaker snippets.

Requirements:
    pip install requests beautifulsoup4
"""

import requests
from bs4 import BeautifulSoup
import csv
import time

API = "https://genshin-impact.fandom.com/api.php"
OUTPUT_FILE = "genshin_dialogue.csv"


def list_dialogue_pages():
    """Return a list of all pages in Category:Dialogue."""
    pages = []
    cont = {}
    while True:
        params = {
            "action": "query",
            "format": "json",
            "list": "categorymembers",
            "cmtitle": "Category:Dialogue",
            "cmlimit": "500",
            **cont
        }
        r = requests.get(API, params=params, timeout=30)
        r.raise_for_status()
        data = r.json()
        pages.extend(data["query"]["categorymembers"])
        if "continue" in data:
            cont = data["continue"]
        else:
            break
    return pages


def fetch_html(title):
    """Fetch parsed HTML for a given page title."""
    params = {
        "action": "parse",
        "format": "json",
        "page": title,
        "prop": "text"
    }
    r = requests.get(API, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    return data["parse"]["text"]["*"]


def extract_lines(html, page_title):
    """Extract speaker/line pairs from <div class="dialogue"> blocks."""
    soup = BeautifulSoup(html, "html.parser")
    utterances = []

    for dialogue_block in soup.select("div.dialogue dl"):
        for dd in dialogue_block.find_all("dd", recursive=False):
            bold = dd.find("b")
            if not bold:
                # Skip Traveler lines (no bold speaker)
                continue

            speaker = bold.get_text(strip=True).strip(":").strip('"')
            bold.extract()  # remove the <b> so text is just the line
            text = dd.get_text(" ", strip=True)

            if speaker and text:
                utterances.append({
                    "page": page_title,
                    "speaker": speaker,
                    "line": text
                })

    return utterances


def save_to_csv(rows, filename=OUTPUT_FILE):
    """Write utterances to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["page", "speaker", "line"])
        writer.writeheader()
        writer.writerows(rows)


def snippet(text, max_chars=40):
    """Return a short snippet of ~5 words (capped by characters)."""
    words = text.split()
    short = " ".join(words[:5])
    if len(short) > max_chars:
        short = short[:max_chars] + "..."
    return short


def main():
    print("Discovering dialogue pages...")
    pages = list_dialogue_pages()
    print(f"Found {len(pages)} dialogue pages.\n")

    all_rows = []
    seen_speakers = set()

    for idx, p in enumerate(pages, start=1):
        title = p["title"]
        print(f"[{idx}/{len(pages)}] Parsing page: {title}")
        try:
            html = fetch_html(title)
            rows = extract_lines(html, title)
            all_rows.extend(rows)
            print(f"  → Extracted {len(rows)} non-Traveler lines")

            # Log new speakers with snippet
            for r in rows:
                if r["speaker"] not in seen_speakers:
                    seen_speakers.add(r["speaker"])
                    print(f"    New speaker: {r['speaker']} | \"{snippet(r['line'])}\"")

        except Exception as e:
            print(f"  !! Error parsing {title}: {e}")
        time.sleep(1)  # be polite to the server

    print(f"\nWriting {len(all_rows)} utterances to {OUTPUT_FILE}...")
    save_to_csv(all_rows)
    print("Done.")


if __name__ == "__main__":
    main()