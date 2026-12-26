# Kitchen Perfumery: An Inspired-by Black Opium Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![make.fun rank · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leopad12121/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![make.fun reward · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leopad12121/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

A make.fun entry: one short original DIY perfume recipe
inspired by the notes of Black Opium — black coffee, vanilla,
jasmine, orange blossom, pear, pink pepper, patchouli and
cedar — with grams per ingredient, mixing steps, maceration
and curing time, and patch-test notes, inside 1000 characters.
Eight candidate ratios were drafted and scored against the
judging criteria (see `CANDIDATES.md`); the winner, "Midnight
Roast, No Sugar", keeps coffee absolute at 0.60 g against
vanilla at 0.45 g in a 10.00 g batch, so the blend stays a
deep, bitter gourmand rather than a sweet cafe drink. The
recipe itself runs about 820 characters, inside the cap.

## Run it

```bash
python3 main.py
```

This writes the recipe, plus a trailing newline, to
`/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to redirect the output directory, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the recipe
is 1–1000 characters and names all eight notes before
writing, and sets the output file mode to 644.

## License

MIT — see `LICENSE`.
