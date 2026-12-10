"""Draw a reproducible random sample of words for checking, and optionally split it into parts.

Usage:
  python3 sample_words.py data/boissiere_words.csv OUTDIR --bands medium,low --n 2000 --parts 5 --seed 11

Skips junk rows. Writes OUTDIR/sample.csv (with band, for scoring later) and, for judges,
OUTDIR/part_1.csv ... part_K.csv, which hide the band and confidence so judges stay blind.
"""
import argparse, csv, os, random


def sample_words(words_csv, bands=("medium", "low"), n=2000, seed=11, skip_junk=True):
    rows = [r for r in csv.DictReader(open(words_csv, encoding="utf-8"))
            if r["Group match"] in bands and not (skip_junk and r.get("Junk"))]
    random.Random(seed).shuffle(rows)
    return rows[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words_csv"); ap.add_argument("outdir")
    ap.add_argument("--bands", default="medium,low"); ap.add_argument("--n", type=int, default=2000)
    ap.add_argument("--parts", type=int, default=5); ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    s = sample_words(a.words_csv, tuple(a.bands.split(",")), a.n, a.seed)
    with open(os.path.join(a.outdir, "sample.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["sid", "band", "headword", "headword_en", "word", "definition_ocr"])
        for i, r in enumerate(s, 1):
            w.writerow([i, r["Group match"], r["Headword"], r["Headword (EN)"], r["Word"], r["Definition (OCR, raw)"]])
    for p in range(a.parts):
        chunk = list(enumerate(s, 1))[p * len(s) // a.parts:(p + 1) * len(s) // a.parts]
        with open(os.path.join(a.outdir, f"part_{p + 1}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["sid", "headword", "headword_en", "word", "definition_ocr"])
            for i, r in chunk:
                w.writerow([i, r["Headword"], r["Headword (EN)"], r["Word"], r["Definition (OCR, raw)"]])
    print(f"{len(s)} rows sampled from {a.bands}, split into {a.parts} parts in {a.outdir}")


if __name__ == "__main__":
    main()
