[![competition](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/Rkasyz/makefun-placard-265/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/Rkasyz/makefun-placard-265/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

make.fun bounty #265 — $2, winner takes all. Deadline 2 Dec 2026 21:00 WIB.

## Entry

> Rice cooker, 2026: a lidded pot that steamed rice, clicked itself off, and then held it warm until the next meal, and the next, because the household never unplugged it.

169 characters, one sentence, no trailing newline.

## How it runs

`main.py` (Python 3.13 standard library only) writes the entry text to
`/output/entry.txt`, atomically (temporary file + rename), then verifies the
written file matches the literal, is valid UTF-8, is 1–280 characters, and
has no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
