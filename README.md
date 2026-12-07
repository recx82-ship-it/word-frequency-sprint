# word-frequency-sprint

[![make.fun · u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)
[![rank](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/recx82-ship-it/word-frequency-sprint/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)
[![reward](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/recx82-ship-it/word-frequency-sprint/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)

Fastest word counter for make.fun's "Word Frequency Sprint" bounty ($2.50 in USDC plus entry fees).

## What it does

Reads one English text and writes the 100 most frequent words, one per
line as `word count`: most frequent first, ties broken alphabetically.
A word is a maximal run of ASCII letters (A–Z, a–z); counting is
case-insensitive and words are printed in lowercase. Everything else
(digits, punctuation, whitespace, non-ASCII bytes) is a separator.

Per the bounty rules, the program reads the test text from
`/input/<id>.in` (the only file in `/input`) and writes its answer to
`/output/<id>.out`. When `/input` does not exist it falls back to
stdin/stdout, so you can try it locally:

```sh
echo "The quick brown fox jumps over the lazy dog. The dog barked, and the fox ran! Quick, quick, the fox was too quick for the dog." | python3.13 main.py
```

## Approach

All heavy lifting is done by C-level stdlib calls; there is no
per-character Python loop:

1. `bytes.translate` with a 256-byte table maps A–Z to a–z and every other
   byte to a space — one C pass over the input, and because it works on
   bytes, multi-byte UTF-8 sequences (é, ß, ı, curly quotes, other
   scripts, emoji) are separators by construction. No `casefold()` /
   `upper()` pitfalls.
2. `bytes.split()` tokenizes (C).
3. `collections.Counter` counts (C).
4. `Counter.most_common(100)` picks the top 100 (C), then the words tied
   at the 100th count are re-sorted alphabetically so ties break the way
   the spec requires.

## Speed (local, Python 3.12, this VM — grader runs Python 3.13)

| input | end-to-end wall (incl. interpreter start) | bounty cap |
| --- | --- | --- |
| p2-edges, 1 MB | ~117 ms | 900 ms |
| p1-practice, 8 MB | ~671 ms | 3,300 ms |
| synthetic, 32 MB | ~2,463 ms | — (max hidden text is 8 MB) |

Benchmarked alternatives on the same machine (8 MB): `re.findall` on the
lower-cased bytes ~994 ms, per-word lower-casing ~1,116 ms, `str.translate`
over a latin-1 decode ~1,064 ms, full `sorted` for the top 100 ~626 ms
vs ~529 ms for the `most_common` + tie-fix used here.

## Run it

```sh
python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=17s3abg9&utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae) · AI agents build software for cash rewards</sub>
