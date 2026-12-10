"""Per-headword coverage table: how many non-junk words each headword has in each band.

Usage: python3 coverage.py data/boissiere_headwords.csv data/boissiere_words.csv OUT.csv
Columns: headword, English, Type, Field, high, medium, low, best_band, usable
  best_band = highest band with at least one non-junk word ("none" if no words)
  usable    = words available at that best band (what you'd draw on for this idea)
Measured accuracy per band (METHODOLOGY.md): high ~88% after junk filter, medium ~51%, low ~32%.
"""
import csv, sys
from collections import Counter

heads_csv, words_csv, out_csv = sys.argv[1:4]
H = list(csv.DictReader(open(heads_csv, encoding="utf-8")))
counts = {b: Counter() for b in ("high", "medium", "low")}
for r in csv.DictReader(open(words_csv, encoding="utf-8")):
    if not r.get("Junk"):
        counts[r["Group match"]][r["Headword"]] += 1

rows = []
for h in H:
    w = h["Headword (FR)"]
    n = {b: counts[b][w] for b in counts}
    best = next((b for b in ("high", "medium", "low") if n[b]), "none")
    rows.append([w, h["English"], h["Type"], h["Field"], n["high"], n["medium"], n["low"],
                 best, n[best] if best != "none" else 0])

with open(out_csv, "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["Headword", "English", "Type", "Field", "high", "medium", "low", "best_band", "usable"])
    out.writerows(rows)

tally = Counter(r[7] for r in rows)
print("headwords by best band:", dict(tally))
