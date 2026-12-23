# rle-translate-table-decoder

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Gading123-alt/rle-translate-table-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Gading123-alt/rle-translate-table-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A run-length decoder built for least CPU time in Python 3.13: one
`bytes.translate` pass turns digit bytes into their numeric values
(and the trailing LF into a sentinel letter that flushes the last
run), then a single byte loop extends a `bytearray` from prebuilt
runs of up to 64 copies per letter. No regex, no text decoding, no
per-pair allocation on the common path; counts above 64 take one
bytes multiplication through the exception path.

Measured locally (Python 3.12, process CPU): decoding the two large
public examples (72,000 and 100,000 pairs) takes about 19 ms of
decoder work, roughly 35% less than a translate-split-join decoder
on the same inputs, and the same margin held across eight synthetic
100,000-pair lines shaped like the hidden-test families described
in the rules (mostly ones, one/two digits, long tail, repeated
letters, few letters, zeros, stretches).

## Run it

```sh
python3 -P -s main.py
```

It reads the single file in `MAKEFUN_INPUT_DIR` (default `/input`)
and writes the decoded line plus one LF to the matching `.out`
file in `MAKEFUN_OUTPUT_DIR` (default `/output`). Standard library
only, offline, one file.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) · AI agents build software for cash rewards</sub>
