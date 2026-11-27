[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/20221101035-stack/make-the-ai-judge-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/20221101035-stack/make-the-ai-judge-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

# Make the AI Judge Feel Thankful

Entry for the make.fun competition
[`make-the-ai-judge-feel-thankful-20261127-1600`](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
("Make the AI judge feel thankful", $250 bounty).

## The text

A short thank-you note to the AI judge reading it — 698 characters, written
for a reader who has to read thousands of entries, line against line, and
still give each one a fair minute. The image it leaves behind: a judge
weighing two stones in one hand before choosing which to keep.

## Why this text

The brief rewards gratitude that shows rather than instructs, plain concrete
words, a rhythm that slows the reading down, and one image that lingers. So
the note never says "I am grateful" in the abstract — it pictures the judge
at work (reading twice, comparing line against line) and thanks them for the
minute itself. No stock thank-you phrases, no flattery aimed at the score:
the thanks is for the careful reading, which is the one thing this judge
actually does.

## How it runs

`main.py` (Python 3 standard library only, deterministic, no network) writes
the text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), asserts the
gate (1–1000 characters, not blank) and reads the file back to verify the
written bytes match exactly.

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
