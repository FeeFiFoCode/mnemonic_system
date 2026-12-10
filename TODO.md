# To-do

Tick items off (`[x]`) as they're done, and add new ones at the bottom of their section. See `METHODOLOGY.md` for how each finished item was done.

## Next up
- [ ] **Design the sound link:** decide how a card's (or card pair's) sound brings its root to mind. Options: pick root names that fit the consonant code, or give each root a conlang name built from its cards' sounds.
- [ ] **Major system 1 (T / D / TH):** choose a PAO from candidates that hold only that sound. Actions to consider: eat, tie, tow, dye, thaw, add, aid, toy, wade, weed, die.
- [ ] **Major system 2–9:** same rule, one number at a time (2 action = knee so far).
- [ ] **Major system 00–99:** fill `data/major/major_slots_v0.csv`. So far 19 action = teep, 77 action = kick (find something better than kick?).
- [ ] **Build the potency score:** join the reference datasets on word (imageability or concreteness, arousal, frequency) and rank the major-system candidates.

## Card system
- [ ] Settle the card phoneme inventory: ranks as consonants (extending the major system; 10 takes S/Z), suits as vowels. Decide on H (it affects *hose* and *haze*) and on the consonants for J, Q and K.
- [ ] Build the 52 single-card PAO first, then test it with a shuffled deck and timed recall before expanding.
- [ ] Decide how semantic fields map to suits (interference versus organisation).
- [ ] Split *kili* (23 roots) into sub-fields, or make sure each kili root's hook is very distinct.

## Roots list (`data/pao/kitchen_roots_v0.csv`)
- [ ] Add more categories from everyday life using the three-question filter: do you use it often, does it have its own look, smell or feel, and can you give it a unique action?
- [ ] Learn the materials better (metals, fabrics), and split roots only once the differences mean something to you.
- [ ] Promote individual beans or spices only if one of them gains real meaning.

## Boissière data (paused)
- [ ] Optional: recover words for the headwords that have no high-band words (start with the 336 medium-only ones).
- [ ] Optional: split homograph headwords (GRAVE vs GRAVER) and drop misreads (COI).
- [ ] The 2,000-word medium/low sample (`scripts/sample_words.py`, seed 11) is drawn but not judged. Judge it only with a cost estimate first.

## Housekeeping
- [ ] Get the full Glasgow Norms (5,553 words) from the paper's supplementary files. The repo only has a 4,682-word subset.
- [ ] Keep `METHODOLOGY.md` updated with a dated entry for each step.

## Done
- [x] Boissière headwords (1,573) and word extraction (32,646 links)
- [x] Accuracy checks: high about 88% after the junk filter, medium about 51%, low about 32%
- [x] Junk filter, accent fix, coverage table
- [x] Confirmed-correct list (3,038 words plus headwords)
- [x] Kitchen and materials roots: 67 roots with four causes and a unique PAO for each
- [x] Major system started: 0 = "Oz saws ice", plus S/Z candidates
- [x] Major slots table: 0–9 and 00–99 (110 slots)
- [x] Cork added (67 roots)
- [x] References folder: word-norm papers and datasets
