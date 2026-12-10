# References

These are word-norm studies and datasets for scoring how memorable ("potent") a candidate word is: how concrete it is, how easy it is to picture, how emotionally intense it is, and how familiar it is. They're all English-language norms.

## Papers

| Study | What it measures | Open copy to read |
|---|---|---|
| Brysbaert, M., Warriner, A. B., & Kuperman, V. (2014). *Concreteness ratings for 40 thousand generally known English word lemmas.* Behavior Research Methods, 46(3), 904–911. doi:10.3758/s13428-013-0403-5 | Concreteness, 1 (abstract) to 5 (concrete), for 37,058 words and 2,896 two-word expressions | https://core.ac.uk/download/55886867.pdf |
| Warriner, A. B., Kuperman, V., & Brysbaert, M. (2013). *Norms of valence, arousal, and dominance for 13,915 English lemmas.* Behavior Research Methods, 45(4), 1191–1207. doi:10.3758/s13428-012-0314-x | Valence (pleasant–unpleasant), arousal (calm–intense) and dominance, each 1–9 | https://macsphere.mcmaster.ca/bitstream/11375/22965/1/Warriner%20et%20al%2c%202013%2c%20Behavior%20Research%20Methods.pdf |
| Scott, G. G., Keitel, A., Becirspahic, M., Yao, B., & Sereno, S. C. (2019). *The Glasgow Norms: Ratings of 5,500 words on nine scales.* Behavior Research Methods, 51(3), 1258–1270. doi:10.3758/s13428-018-1099-3 | 5,553 words on 9 scales, including **imageability**, concreteness, arousal, valence, familiarity and age of acquisition | https://eprints.gla.ac.uk/165799/ (open access, CC BY) |
| Brysbaert, M., & New, B. (2009). *Moving beyond Kučera and Francis: A critical evaluation of current word frequency norms and the introduction of a new and improved word frequency measure for American English.* Behavior Research Methods, 41(4), 977–990. doi:10.3758/BRM.41.4.977 | SUBTLEX-US: word frequency from film and TV subtitles (51 million words) | https://core.ac.uk/download/55835185.pdf |

Related: Pollock, L. (2018), *Statistical and methodological problems with concreteness and other semantic variables*, Behavior Research Methods, doi:10.3758/s13428-017-0938-y. It warns that mid-scale concreteness scores often hide rater disagreement, so check the SD columns as well as the means.

The PDFs aren't stored here (this workspace can't download from those sites), so use the links above.

## Datasets (`datasets/`)

| File | Rows | Key columns | Where it came from |
|---|---|---|---|
| `brysbaert2014_concreteness.tsv` | 39,954 | `Word`, `Conc.M` (mean 1–5), `Conc.SD`, `SUBTLEX` (frequency) | GitHub mirror ArtsEngine/concreteness (the authors' original supplementary file) |
| `warriner2013_valence_arousal_dominance.csv` | 13,915 | `Word`, `V.Mean.Sum`, `A.Mean.Sum` (arousal), `D.Mean.Sum` | GitHub mirror JULIELab/XANEW (the authors' original file) |
| `glasgow_norms_subset.csv` | 4,682 | `word`, `imageability`, `concreteness`, `arousal`, `valence`, `familiarity`, `aoa` (1–7 scales; aoa and size differ) | GitHub fhipol/glasgow-norms, a **subset** cleaned for a student project. The full 5,553-word set is in the paper's supplementary material. |
| `subtlex_us_counts.csv` | 74,286 | `word`, `count` (raw count in 51M subtitle words) | npm package `subtlex-word-frequencies` (ISC licence), built from SUBTLEX-US |

These are published research datasets, kept here for personal, non-commercial research use. Cite the papers above if you use them.

## How they'd feed a "potency" score (not built yet)

For each candidate word: **imageability** (Glasgow) or **concreteness** (Brysbaert) for how picturable it is, plus **arousal** (Warriner) for emotional punch, minus a penalty if it's very rare (SUBTLEX). A script can join the files on the word and rank major-system candidates such as *eat*, *tie* or *thaw*.
