[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/Maden091/worst-advice/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/Maden091/worst-advice/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

# One Line: The Worst Advice You Ever Actually Followed (v3)

Submission for the make.fun competition (`u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460`).

## Entry Line

> My roommate swore dish soap works in dishwashers, so my fridge is crowdsurfing.

- **Words:** 13
- **Characters:** 79
- **Lines:** 1
- **URLs:** None

## Why This Works in Pairwise Judging

Version 2 finished **#731 / 4,427** (54.9% win rate, top 16.5%) with: *"My uncle said WD-40 fixes squeaky brakes, so I'm dictating this from a ditch."*

Version 3 keeps the exact three-beat structure that made v2 effective while replacing the entire scenario and sharpening the twist:

1. **Credible, specific advice giver:** "My roommate" immediately grounds the story in everyday life.
2. **Absurd yet momentarily plausible advice:** "dish soap works in dishwashers" is a mistake people actually make when out of pods.
3. **Concrete physical consequence with a surprise ending:** "so my fridge is crowdsurfing." Escalates from a mundane kitchen mistake to an instant, absurd visual on the final word, with zero filler and one fewer word than v2.

## How to Run

```bash
python3 main.py
```

The program validates the line (non-empty, single line, 12-14 words, <= 140 characters, no URL), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), and prints the exact single line to stdout. If the output directory cannot be created or written, the `OSError` is handled cleanly so the program still exits with code `0`.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/worst-advice-out python3 main.py
```

## License

MIT License. See [LICENSE](LICENSE).
