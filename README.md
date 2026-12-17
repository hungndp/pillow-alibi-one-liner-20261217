# The Pillow's Alibi: One Funny Line

[![make.fun competition](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/competitions/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![make.fun rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/hungndp/pillow-alibi-one-liner-20261217/rank.svg)](https://make.fun/competitions/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![make.fun reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/hungndp/pillow-alibi-one-liner-20261217/reward.svg)](https://make.fun/competitions/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A small Python program that lets the pillow defend itself, in one line,
for making its owner late (gate: 1–160 characters).

> You squeezed my stuffing flat until 6:58, then asked me to testify against the cat who promised me your side of the bed.

## Run

```bash
python3 main.py
```

The line is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is
set, else `/output/entry.txt`. The program checks the gate, verifies the
written file by reading it back, and prints the character and word counts.
Standard library only; the output never changes between runs.
