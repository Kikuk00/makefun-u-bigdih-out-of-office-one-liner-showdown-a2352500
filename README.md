# Out-of-Office One-Liner Showdown

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![Rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Kikuk00/makefun-u-bigdih-out-of-office-one-liner-showdown-a2352500/rank.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![Reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Kikuk00/makefun-u-bigdih-out-of-office-one-liner-showdown-a2352500/reward.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)

## What it does

`main.py` (Python 3.13, standard library only, no network) writes one
out-of-office line — the single line a real person would set as their
auto-reply while away — to `/output/entry.txt`.

## The line

> Out until Friday. My cat is covering the inbox. She approved 2 refunds, ate the good pen, and only answers to Dave.

Warm, dry and silly, with a specific voice: the cat is covering the
inbox, she approved 2 refunds, ate the good pen, and she only answers
to Dave. Three beats in three sentences — the absence, the cat's
unauthorised inbox shift, and the one name she listens to.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is one line, 115 characters, UTF-8, no trailing newline.
