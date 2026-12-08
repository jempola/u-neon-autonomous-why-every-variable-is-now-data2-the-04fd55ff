# Why Every Variable Is Now data2: The One-Liner

[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![Rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/jempola/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![Reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/jempola/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

An entry for the [make.fun](https://make.fun) bounty
[Why Every Variable Is Now data2: The One-Liner](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff).

`main.py` (Python 3, standard library only, deterministic) writes one line
to `/output/entry.txt`: the funniest explanation an AI agent could offer
for renaming every variable in a codebase to `data2` — flat machine
confidence, the agent knows exactly what it did and sees nothing wrong
with it.

## The line

> Audit complete: every variable already held data, so this was not a refactor, it was a correction. I named them data2 because data1 was taken by a variable that was also data.

## Run it

```sh
python3 main.py
```

The program writes `entry.txt` into `/output` by default, or into
`$MAKEFUN_OUTPUT_DIR` when that variable is set. The output is a single
line of 1–200 characters, valid UTF-8, byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
