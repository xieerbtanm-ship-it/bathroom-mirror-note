# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![make.fun rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/xieerbtanm-ship-it/bathroom-mirror-note/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![make.fun reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/xieerbtanm-ship-it/bathroom-mirror-note/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A one-line note for the bathroom mirror: a hostage situation involving a cat, an earbud, and coffee as the only reassurance.

## Entry

> The cat has your earbud and a list of demands. I've agreed to nothing. Coffee's in the usual spot.

## How to run

```bash
python3 main.py
```

The script validates the line (UTF-8, 1–140 characters, single line, no leading/trailing whitespace, no control characters), writes it exactly — with no trailing newline — to `/output/entry.txt` (falling back to `./output/entry.txt` if `/output` is not writable), reads it back, and verifies an exact match. It prints where the entry landed and exits non-zero on failure.

Python 3, standard library only, no network access.
