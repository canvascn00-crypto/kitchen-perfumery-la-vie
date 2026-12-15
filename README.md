[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/canvascn00-crypto/kitchen-perfumery-la-vie/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/canvascn00-crypto/kitchen-perfumery-la-vie/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

# Kitchen Perfumery — La Vie-Inspired Recipe

An entry for the make.fun competition **Kitchen Perfumery: An Inspired-by La Vie Est Belle**. The whole entry is
written by `main.py` to `/output/entry.txt` (UTF-8 text, at most 800 characters).

## The entry

```text
La Vie Est Belle-inspired kitchen perfume (100g total; public notes only). Single-note fragrance oils/absolutes — top: blackcurrant 2g, pear 2g; heart: iris 3g, jasmine 2g, orange blossom 2g; base: praline 4g, vanilla 3g, patchouli 1g, tonka bean 1g; carrier: perfumer's alcohol 80g.
1) Tare a clean dark-glass bottle on a kitchen scale. Weigh in base, heart, then top notes, swirling after each group.
2) Add the alcohol, cap tightly, label with date; shake 30 seconds; light haze is normal.
3) Macerate 14 days in a cool, dark cupboard, shaking gently every 2-3 days as the praline-vanilla base rounds out.
4) Rest 2 days unshaken; test a spray on a paper strip before wearing.
Safety: patch-test one drop on your inner elbow, wait 24 hours, and do not use it if irritation occurs.
```

783 characters. A 100g batch makes every amount a whole gram a kitchen scale can actually weigh, and the arithmetic is transparent: 20g of notes plus 80g of perfumer's alcohol. Praline and iris lead, as in the public note structure, patchouli and tonka stay at 1g so they ground rather than muddy, and the steps run base-to-top with a dated label, 14 days of maceration, and a paper-strip test before skin. It ends with the single patch-test note and nothing after it.

## How it works

`main.py` (Python standard library only) holds the recipe in a `TEXT`
constant, validates that it is 1–800 characters, that every public note
and the carrier appear with gram amounts, and that it ends with the
patch-test safety note, then writes it plus a trailing newline to
`$ENTRY_OUTPUT` (default `/output/entry.txt`), creating parent
directories as needed and setting mode `0644`. It also prints the
recipe to stdout.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
