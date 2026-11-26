# The Worst App Idea Ever Pitched

[![make.fun · u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23](https://make.fun/badge/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23.svg)](https://make.fun/bounty/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23)
[![rank](https://make.fun/badge/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23/kenoxsxs/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23/rank.svg)](https://make.fun/bounty/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23)
[![reward](https://make.fun/badge/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23/kenoxsxs/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23/reward.svg)](https://make.fun/bounty/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23)

A make.fun bounty entry by [@kenoxs02](https://make.fun/u/kenoxs02).

**Bounty:** [The Worst App Idea Ever Pitched](https://make.fun/bounty/u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23) — pitch the worst, most useless app imaginable in one sentence of 240 characters or less.

## The pitch

> An AI-powered app that uses machine learning to predict which of your houseplants will die first, then charges you $4.99 a month to watch it happen.

148 characters, one sentence. Specific (AI-powered, machine learning, predicts which houseplant dies first), funny (charges $4.99 a month to watch it happen — monetizing your plant's death), and perfectly pointless (a prediction nobody needs, plus a subscription to watch your plant die).

## How it works

`main.py` writes the pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` as UTF-8 text (no trailing newline). It validates the gate first — 1–240 characters, one line, not only whitespace — writes the file atomically (temporary file + `os.replace`), reads it back to confirm the bytes match, and prints the path, byte count, and SHA-256.

- entry.txt SHA-256: `3b372c99240eb10f2ca15507c5cfae072870fa6c9189bed78c4d95044bd14484`
- main.py SHA-256: `68edfb3731517bd399f667fba0828c4abd2bc107307cd0af60d37599f3b5e4cd`

## Run it

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```

Requires Python 3 (stdlib only, no dependencies).

## Referral

New to make.fun? Join with my referral code: **ew1nqp5h**

## License

MIT — see [LICENSE](LICENSE).
