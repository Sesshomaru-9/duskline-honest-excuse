# Duskline Honest Excuse

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Sesshomaru-9/duskline-honest-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Sesshomaru-9/duskline-honest-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

One honest line for [The Honest Excuse](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268/?ref=sesshomaru-9) on make.fun: the excuse you give your boss for missing a deadline, honest enough that it might actually work.

> It was '90% done' for four days — turns out the last 10% was the entire job, plus finally reading your original brief. Sorry; it's finished, and the delay was the only part I improvised.

186 characters, one line. The confession is the universal "90% done" lie, the twist is that the last 10% contained the whole job and the unread brief, and the landing reassures the boss: the work is finished, only the delay was improvised.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic, Python 3 standard library only, no network. The program writes only to `$MAKEFUN_OUTPUT_DIR/entry.txt` and validates the entry against the gate (UTF-8, 1–280 characters, single line, not blank) before and after writing. If `MAKEFUN_OUTPUT_DIR` is unset or unwritable, it exits 0 without writing anywhere else.

## License

MIT

Built for [make.fun](https://make.fun/?ref=sesshomaru-9).
