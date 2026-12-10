# Methodology log

This file records how each dataset was produced and checked, so results can be reproduced and trusted (or distrusted) for the right reasons. Add a new dated entry for each step, and don't rewrite old ones. If a number changes, add a new entry that says so.

Conventions:
- **Accuracy** = share of rows whose word truly belongs under its headword, scored yes = 1, partly = 0.5, no = 0.
- **Margin** = approximate 95% interval for a proportion, ±1.96·√(p(1−p)/n).
- Judges are LLM sub-agents. Each one gets only the rows and the rubric (below), and never the band label or how the rows were made.

---

## 2026-12-09 · Step 1: Headword list

- **Source:** OCR text of Boissière, *Dictionnaire analogique* (1862), Internet Archive `fre_b1216405` (`source/`).
- **Problem:** the scan garbled most capitalised group headings.
- **Method:** collect every target of the book's "V." (see-also) references and its "(*)" group markers. Keep the French words (checked against the pyspellchecker French list) that are referenced at least twice or carry a group marker. Remove obvious noise by hand.
- **Result:** 1,573 headwords (the book has about 2,000). Each was hand-glossed in English and tagged with a type (Concrete / Abstract / Action / Quality) and one of 23 broad fields. The fields are ours, not Boissière's.
- **Output:** `data/boissiere_headwords.csv`.
- **Known gaps:** about 430 groups are missing. Some headwords are homographs (GRAVE serious vs graver engrave) or misreads (COI).

## 2026-12-09 · Step 2: Word extraction

- **Script:** `scripts/boissiere_extract.py`.
- **Method:** find body entries of the form "Word, definition". Split them into runs wherever the alphabetical order resets (each group is alphabetical inside), or where there's a gap of more than 4,000 characters. Label each run with the headword that scores highest by IDF-weighted mentions in its definitions, plus a bonus for a capitalised heading just before the run.
- **Bands:** high = score ≥ 15 or a matching heading; medium = 8 to 15; low = under 8.
- **Result:** 32,646 word→headword links across 1,378 headwords (11,804 high, 9,111 medium, 11,731 low).
- **Known bug:** accents are stripped when matching, so côte and côté (and similar pairs) can merge. Not fixed yet.

## 2026-12-09 · Step 3: Spot check by band

- **Method:** 50 random rows per band (seed 42), labelled A/B/C so the judges couldn't see the band. One judge per set.
- **Rubric:** *yes* = clearly in the headword's idea group (not only synonyms; use, cause, part, kind and idiom all count); *partly* = plausible but weak, or too garbled to be sure; *no* = belongs to another group, or is OCR junk or an index fragment.

| Band | Yes / partly / no | Accuracy | Margin |
|---|---|---|---|
| High | 39 / 3 / 8 | 81% | ±11 |
| Medium | 20 / 11 / 19 | 51% | ±14 |
| Low | 11 / 10 / 29 | 32% | ±13 |

- **Size-weighted overall:** about 55% of all links, roughly 18,000 correct pairs.
- **Output:** `data/checks/spotcheck_by_band.csv`.

## 2026-12-09 · Step 4: Partial full check of the high band

- **Method:** shuffle all 11,804 high-band rows (seed 7) and split them into five non-overlapping parts, one judge each, same rubric. **Stopped early because of token cost** (the estimate was several million tokens). Judges re-read their growing context for every batch of 200 rows, so cost grows faster than linearly.
- **Result:** 3,798 rows judged, a random third of the band: 3,038 yes, 410 partly, 350 no, so **85.4% ±1.1**.
- **Error patterns:** about half the *no* rows are junk (index fragments, "etc."). *Partly* rows are mostly homograph headwords or bare cross-references. Real misassignments are rare.
- **Output:** `data/checks/high_band_judged.csv`.
- **Lesson:** for estimating accuracy, a few hundred random rows give ±3–5% at a tiny fraction of the cost. Judge every row only when per-row verdicts are actually needed, and then use many small fresh workers, not a few long-running ones.

## 2026-12-09 · Step 5: Junk filter

- **Script:** `scripts/junk_filter.py` (rules only, no model calls). It adds a `Junk` column to `data/boissiere_words.csv`.
- **Rules:** `empty_def` (definition under 4 letters, or only "etc."), `index_frag` (grammar tags such as ", sm." or a "V. word" see-also at the start), `bad_token` (the entry word isn't word-shaped).
- **Flagged:** 2,357 of 32,646 rows (1,370 index fragments, 974 empty definitions, 13 bad tokens).
- **Checked against the 3,798 judged high-band rows:** it catches 105 of 350 *no* rows (30%) and wrongly removes 12 of 3,038 *yes* rows (0.4%). High-band accuracy after filtering is **88.0%** (from 85.4%).
- **Tried and rejected:** a threshold of under 8 letters caught more junk (131 *no*) but removed 45 *yes* rows with short valid definitions (sabot → toupie, terroir → cru).

## 2026-12-09 · Step 6: Accent fix and coverage table

- **Fix:** `boissiere_extract.py` now matches headwords with accents kept, and falls back to accent-stripped matching only when that's unambiguous. Only two pairs actually collided: côte/côté and péché/pêche. The rerun gives 32,646 links across 1,380 headwords, with junk flags unchanged (2,357).
- **Script:** `scripts/coverage.py` gives one row per headword, counting its non-junk words in each band, its best available band, and how many words are usable at that band. Output: `data/headword_coverage.csv`.
- **Result:** of 1,573 headwords, 594 have high-band words, 336 only medium, 449 only low, and 194 have no words.
- **Trend:** high-band words cluster. 594 headwords hold all 11,296 non-junk high words, with a median of about 14 each. That's because a headword's whole scanned block tends to score well or badly together. Coverage across fields is fairly even, about 20–50% per field.
- **Note:** the earlier judged files in `data/checks/` refer to the pre-fix extraction. Row-level verdicts still apply by (headword, word), but the band accuracies weren't re-measured after this rerun.

## 2026-12-09 · Step 7: Kitchen and materials roots (hand-built, grounded)

- **Why:** the owner wants roots grounded in things they actually live with, not only in Boissière. Every item here was named by the owner.
- **File:** `data/pao/kitchen_roots_v0.csv`, one row per item, with category and subcategory (a practical culinary and materials schema, not strict botany), French, a Toki Pona draft, the Boissière headword and how it was matched, a status, the four causes (material, formal, efficient, final) and Person / Action / Object.
- **Status values:** `root` (67: plastic split into rigid, flexible and foam; plus cloth, wax, cardboard, loofah/sponge, paper, water and cork), `variant` (folds into a root), `preparation` (better as an action or scene), `collapsed` (generic tea becomes the action "steeping"), `excluded` (the owner's call, or not a plant).
- **Rules adopted:**
  1. Categories follow how the owner pictures and uses things.
  2. An item gets its own root only if it has its own sensory signature. Beans and spices stay single group roots unless one carries real meaning.
  3. **Every root gets its own action, person and object.** A script check finds no duplicates across the 58.
  4. Pick the distinctive cause, not the generic one ("to be eaten" collapses every fruit).
  5. **Polysemy is allowed** where it helps: one root can cover two related things (loofah / sponge). Record such cases in the `note` column.
- **Boissière links:** 22 items are headwords themselves; 5 are words inside a group (pumpkin, cucumber and watermelon under COURGE, sesame under HUILE, cinnamon under ÉCORCE); potato is under POMME; the rest were hand-matched to the nearest headword.
- **Toki Pona:** only the base words (kili, kasi, pan, soko, namako, kiwen, telo, ko, selo) are official; the compounds are drafts. 23 of the first 50 roots fall under *kili*, so as one field it's overloaded.

## 2026-12-09 · Direction change: from extracted to grounded roots

**What changed.** The project started from the plan to mine Boissière for about 2,700 roots and judge them at scale. It has moved to **hand-building roots from things the owner actually lives with** (kitchen, materials), checked against Boissière and not taken from it.

**Why.**
- Cost: judging the extraction with model workers was heading for millions of tokens, so it was stopped (step 4). Scripts are cheap; model judgement is not.
- Quality: an extracted word is often correct but means little to the owner. A root has to carry real personal meaning and a distinct sensory signature (step 7).
- Concreteness: picturable roots are preferred, and abstract ones become modifiers.

**What Boissière is used for now:**
1. a reference to link each root to an idea group (`boissiere_headword`);
2. a pool of candidate words when a category needs more roots;
3. a check on gaps (ideas the owner hasn't covered).
It is no longer the main source, and the extracted-word accuracy work (steps 2–6) is paused, not continued.

**Working rules now:**
- Roots are added in categories the owner chooses, one category at a time.
- Every root gets its four causes and a unique Person, Action and Object, all checked by a script.
- Any bulk model work needs an explicit go-ahead with a cost estimate first.

**Known functional concerns** (see the design review in the chat of 2026-12-09):
- How a card pair's sound cues its root is not designed yet (the major-system link).
- At hand-built pace, 2,756 roots is a long build; start with the 52 single cards.
- Semantically close roots (for example the 23 under *kili*) risk interference.

## 2026-12-09 · Step 8: Major system candidates (started)

- **File:** `data/major/major_system_v0.csv` (also the "Major system" tab in the Sheet). The plan is 0–9 first, then 00–99, then 000–999.
- **Owner's rule:** a word for a number must contain **only that number's consonant sounds**, with any vowels around them (and h, w, y ignored). So *sand* is 021, not 0, and *ice*, *sea* and *Oz* are 0.
- **Draft PAO for 0:** Oz (person) saws (action) ice (object). Other S and Z candidates are listed, and where one also exists in the roots list it's linked (soy to soybean, sew to cloth, hose to water), so the two systems can share images.

## 2026-12-09 · Step 9: Reference folder for word norms

- **Folder:** `references/`. Its README lists four studies (Brysbaert 2014 concreteness, Warriner 2013 valence/arousal/dominance, Glasgow Norms 2019, SUBTLEX-US 2009), with links to open copies of the papers.
- **Datasets** (`references/datasets/`) were fetched only from GitHub and npm mirrors, because the authors' own sites can't be reached from this workspace. The Glasgow file is a 4,682-word subset, not the full 5,553.
- **Purpose:** a planned "potency" score for candidate words (imageability or concreteness, plus arousal, adjusted for frequency). Not built yet.

## 2026-12-09 · Step 10: Major system slots

- **File:** `data/major/major_slots_v0.csv` (also the "Major slots" tab), with one row for each number: **0–9 and 00–99 as separate sets** (110 slots), each with sounds, Person, Action, Object, status and note. 1 and 01 are different numbers.
- **Filled so far (draft):** 0 = Oz / saws / ice; 2 action = knee; 19 action = teep (Muay Thai push kick; T-P is 19, not 18); 77 action = kick (picture a roundhouse kick, maybe replace).
- Candidate words still go in `data/major/major_system_v0.csv`.

---

## Open items
1. ~~Fix the accent-stripping bug~~ (done, step 6). Recover words for the 979 headwords with no high-band words: check only their medium-band words first.
2. Split homograph headwords (GRAVE vs GRAVER, etc.) and drop misread ones (COI).
3. Recover the missing headwords and subgroup numbers.
4. Tag each kept word's relation to its headword (material, kind or part, maker, purpose, person, action, place, idiom), which maps onto Aristotle's four causes, then derive Person, Action and Object.
