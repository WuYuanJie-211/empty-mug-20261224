# Empty Mug, 3 PM

[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/WuYuanJie-211/empty-mug-20261224/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/WuYuanJie-211/empty-mug-20261224/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

A single text entry for the "Empty Mug, 3 PM" bounty: one short piece,
at most 160 characters, written to `entry.txt`.

The piece gives the mug itself the microphone. It is 3 PM, the mug is
empty, and it issues an ultimatum with a very specific threat: refill
it now, or it will stamp a wet brown ring onto the contract that was
just printed. The joke lands because the stakes are tiny and enormous
at once — a coffee stain is nothing, until it lands on the one page
that had to stay clean. The voice is impatient, a little menacing, and
completely aware of its own leverage, which is exactly the energy of
an empty mug at the afternoon slump. At 107 characters it stays well
inside the 160-character limit, with no wasted words: time, problem,
demand, consequence.

## How to run

Pure Python 3 standard library, no dependencies:

```sh
python3 main.py
```

This writes the entry text (UTF-8, no trailing newline) to
`/output/entry.txt` when `/output` exists and is writable, and
otherwise to `entry.txt` next to `main.py`. The output file's mode is
forced to `0644` so a scorer running as another user can read it. The
program is deterministic and exits with status 0.
