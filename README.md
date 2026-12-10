# Mnemonic system: major system, card language and semantic lexicon

This is a working repo for building a personal memory system. It is written so that another person, or another AI chat, can pick up where the last session stopped.

## Goal

The aim is faster mental computation and recall, for engineering work (statics, mechanics of materials) and for memory practice. There are three parts:

1. **Mnemonic major system:** digits map to consonants. The plan is 00–99 first, later 000–999, with a Person–Action–Object (PAO) image for each number.
2. **Card language:** each card's rank maps to a consonant and each suit to a vowel. The consonants extend the major system (2 is N, and so on). 10 takes the zero consonant (S/Z), and J, Q and K get consonants of their own. A pair of cards gives one of 52×52 = 2,704 roots.
   - Shared consonant roots link the two systems (the Semitic-root idea): the number 22 and the 2♥ 2♠ pair share the N-N root and the same core image. In the card system, the vowels add suit flavour (for example hearts = affectionate, spades = violent).
   - The design constraint is that every possible card sequence has to read as a grammatical sentence. Positional grammar, as in PAO, makes this work, so memorising a deck becomes reading a story.
   - Scope rule, learned from an earlier attempt that collapsed: this is a memory language, not a language for living in. A feature goes in only if it speeds up recall.
3. **Semantic lexicon:** about 2,700 roots need distinct, picturable, well-spread meanings. Basic-level concepts (Rosch) work best, for example "apple" rather than "food". The source is Boissière's *Dictionnaire analogique* (1862, public domain), which groups words under about 2,000 idea headwords.

## From roots to Person / Action / Object: the four causes

Use Pustejovsky's qualia structure, which comes from Aristotle's four causes:

| Cause | Qualia role | Question |
|---|---|---|
| Material | Constitutive | What is it made of? |
| Formal | Formal | What kind of thing is it? |
| Efficient | Agentive | How does it come to exist? |
| Final | Telic | What is it for? |

**Rule:** the Object is the thing itself. The Action is its final cause (or its efficient cause when it has no real purpose). The Person is whoever typically performs that Action.

Default rules by class (draft):

| Class | Fields in the data | The Action comes from |
|---|---|---|
| Artifact | Tools & crafts, Home & objects, Clothing, Travel, War & weapons | its purpose (a hammer hammers) |
| Natural substance | Materials & minerals, Nature, sky & weather | its main human use, or what it does (stone walls in, fire burns) |
| Living thing | Animals, Plants & farming | its typical behaviour or use (a cat pounces) |
| Food | Food & drink | eating or cooking |
| Body part | Body | its function (an eye watches) |
| Place | Places & buildings | entering, staying, being enclosed |
| Person/role | People & roles | the role's own action (a judge judges) |
| Abstraction | Feelings, Mind, Society, Language, Quantity… | its cause or effect (fear makes you flee) |

Headwords typed as *Action* fill the action slot directly. Headwords typed as *Quality* (rouge, lourd, froid) work better as modifiers, which fits the suit-vowel layer.

**Planned columns per headword:** qualia class, material, formal, efficient, final, Person, Action, Object. The related words inherit them from their headword.

## Data

- `source/boissiere_1862_hocr_searchtext.txt.gz`: the OCR text of the book, from Internet Archive item `fre_b1216405`. The scan is messy.
- `data/boissiere_headwords.csv`: 1,573 idea headwords with an English gloss, a type (Concrete / Abstract / Action / Quality) and one of 23 broad fields. The fields are hand-tagged, not Boissière's. The list was rebuilt mainly from the book's "V." (see also) index references, because the scanned headings are garbled. The book has about 2,000 groups, so some are missing. "Refs in index" counts how often a headword is referred to.
- `data/boissiere_words.csv`: 32,646 related words linked to 1,378 headwords, each with the start of its raw OCR definition, a match confidence (high / medium / low) and a `Junk` flag (empty = keep). Measured accuracy: high about 85% (88% after dropping junk), medium about 51%, low about 32%.
- `data/checks/`: judge verdicts behind those numbers.
- **`TODO.md`**: what's next, by area.
- **`METHODOLOGY.md`**: a dated log of how every dataset was made and checked. Read it before using the numbers.

### How the entries are structured

Each headword group gathers words by idea, use, cause, effect or analogy. They are mostly not synonyms. Numbered subgroups mark unlabelled sub-themes. For example, ABSENCE has (1) everyday absence, (2) legal absence, (3) non-residence and (4) leaving. Words in CAPITALS and "V." point to other groups. The OCR lost most of the subgroup numbers.

## Scripts

- `scripts/boissiere_extract.py BOOK.txt data/boissiere_headwords.csv OUT.csv` rebuilds the word table. It finds body entries ("Word, definition"), splits them into groups wherever the alphabetical order resets, and labels each group with the best-matching headword. It uses only the Python standard library.

## Next steps

1. Fill the qualia and PAO columns, starting with one field (Animals) to check how they read.
2. Clean up the low-confidence word links, and recover the missing headwords and subgroup numbers.
3. Find gaps against other concept lists (Buck's *Dictionary of Selected Synonyms*, WOLD / IDS, Concepticon) to reach about 2,700 distinct roots.
4. Assign roots to card pairs and numbers, and design the phoneme inventory (ranks are consonants, suits are vowels).

## Related threads

The owner is also studying Lean, Go, some Kotlin, statics, mechanics of materials and data work, and is building a design language. The rule of thumb for mental computation: train in your head what you need in the middle of a thought (unit conversions, orders of magnitude, core formulas such as ω = 2π·RPM/60, ½mv², σ = F/A, Mc/I), and hand anything long or error-prone to a machine. A soroban is planned for arithmetic drills.
