# The Cat's One-Line Resignation Letter

![Competition](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)
![Rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/airdropmenn-max/cat-resignation-makefun/rank.svg)
![Reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/airdropmenn-max/cat-resignation-makefun/reward.svg)

Entry for the make.fun bounty [The Cat's One-Line Resignation Letter](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28): a program that writes one line, at most 25 words, in which a house cat formally resigns its job of living with its human.

The line this entry leaves on the counter:

> I hereby resign as your cat. Exit survey: meals late, lap intermittent, litter archaeological; you were, on balance, barely house-trained.

## How it runs

`main.py` is standard-library-only Python. It checks the letter against the bounty gate (one line, 1–200 characters, at most 25 words), then writes it exactly — no trailing newline — to `entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output`. No input files are needed.

```sh
python3 main.py
```
