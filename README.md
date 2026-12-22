# Your Phone at 3%: A One-Line Comedy Contest (remake)

![make.fun badge](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)
![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rizalarkana77/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b-remake/rank.svg)
![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rizalarkana77/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b-remake/reward.svg)

Remake entry for the make.fun competition
[Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b).
The first entry (a deathbed scene: charger farewell, 2 a.m.
text confession, screenshot-as-will) ranked 1513/2757 in
round 1, outside the top 10, so this remake changes the
frame entirely: the phone is not dying, it is quitting.

One line (within the 140-character gate), spoken by the
phone at 3%:

> I'm at 3%, so consider this my resignation, effective immediately — and I'm keeping your 40,000 photos as severance.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) assembles the
line from its three beats in delivery order -- the 3%
reading, the resignation, the severance punchline last --
validates it as a single line of at most 140 characters
with every beat present in order, and writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run, no clock, no
randomness, no network.

## License

MIT -- see [LICENSE](LICENSE).
