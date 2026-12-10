"""Flag rows of the word table that are OCR junk rather than real dictionary entries.

Usage: python3 junk_filter.py data/boissiere_words.csv OUT.csv
Adds a 'Junk' column (empty = keep, otherwise the rule that fired).
Pattern-matching only: no model calls, so it is free to rerun.

Rules
  empty_def      definition has fewer than 4 letters, or is only "etc."
  index_frag     definition looks like a fragment of the book's word index:
                 grammar tags (", sm." ", sf." ", v." ...) or a "V. <word>" see-also
                 right at the start
  bad_token      the headword-entry token itself is not word-shaped
                 (digits, odd symbols, mixed case inside the word, under 3 letters)
"""
import csv, re, sys

TAG = re.compile(r"(?:^|[\s,;.])(?:sm|sf|smpl|sfpl|adv|smp|sui|sni|siii)\s?\.", re.I)
SEE_START = re.compile(r"^\W{0,3}(?:\w{1,4}\W{1,3})?[VY]\s?\.\s*[a-zà-ÿA-ZÀ-Ý]")
LETTERS = re.compile(r"[A-Za-zÀ-ÿœŒ]")
WORD_OK = re.compile(r"^[A-ZÀ-Ýa-zà-ÿœŒ][a-zà-ÿœ'\-]+(?: \([a-zà-ÿ' ]+\))?$")


def junk_reason(word, definition):
    d = definition.strip()
    letters = len(LETTERS.findall(d))
    if letters < 4 or re.fullmatch(r"\W*etc\W*", d, re.I):
        return "empty_def"
    if SEE_START.search(d) or len(TAG.findall(d)) >= 1:
        return "index_frag"
    w = word.strip()
    if len(LETTERS.findall(w)) < 3 or not WORD_OK.match(w):
        return "bad_token"
    return ""


def main(src, dst):
    rows = list(csv.DictReader(open(src, encoding="utf-8")))
    fields = list(rows[0].keys()) + ["Junk"]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            r["Junk"] = junk_reason(r["Word"], r["Definition (OCR, raw)"])
            w.writerow(r)
    flagged = sum(1 for r in rows if r["Junk"])
    print(f"{flagged} of {len(rows)} rows flagged as junk")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
