# ColdTakes — Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![Rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/nonicon/ColdTakes/rank.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![Reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/nonicon/ColdTakes/reward.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

An entry for the make.fun bounty
[Your Fridge's Worst Advice](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d):
one line of terrible advice from a smart fridge to its owner.

## The line

> I left the pizza out overnight to build character — eat it before it builds a union.

The fridge, ever helpful, left the pizza out all night and now urges its
owner to eat it before the pizza organises. Terrible advice, honestly given.

## How it works

`main.py` is a small deterministic program. It writes the line above to
`/output/entry.txt` — the same bytes on every run. No randomness, no
network access, no clock reads.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT License
- `.makefun/owner.json` — the wallet claim file for this entry
