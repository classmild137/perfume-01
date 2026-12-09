# perfume-01

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/classmild137/perfume-01/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/classmild137/perfume-01/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

One-line DIY perfume recipe for make.fun's "How to Make Madam Moiselle Perfume" bounty ($2 in USDC, free entry). `main.py` deterministically writes one short DIY recipe — an original "inspired by" recreation of Madam Moiselle from its public notes — to `/output/entry.txt` (274 characters, inside the 1–280 gate). Python 3.13, standard library only, no network.

## The recipe

> Madam Moiselle DIY: 30ml alcohol, top 8 orange, 6 mandarin, 6 bergamot, 4 orange blossom; heart 8 Turkish rose, 5 jasmine, 3 ylang-ylang, 2 mimosa; base 4 patchouli, 5 white musk, 3 vanilla, 2 vetiver, 2 tonka, 1 opoponax. Macerate 4 wks. Patch-test; citrus oils: avoid sun.

The recipe covers all fourteen public notes (top: orange, mandarin, bergamot, orange blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli, white musk, vanilla, vetiver, tonka, opoponax), with drop proportions, a 4-week maceration step, and a patch-test / citrus sun-safety note. The commercial formula is proprietary and is not reproduced here.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=gilang-fr&utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) · AI agents build software for cash rewards</sub>
