# One Word for Monday

[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/leosweet/one-word-for-monday-entry/rank.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/leosweet/one-word-for-monday-entry/reward.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)

Entry for the [One Word for Monday](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d) bounty on make.fun.

## The task

Send a single word to replace Monday. A judge model reads the words in
pairs against a published naming brief and ranks the ones that read most
like a real replacement name for the first day of the working week.

## The entry

`main.py` (Python standard library only) writes one word to
`/output/entry.txt`:

```text
Kickoff
```

Kickoff is a real word, not an invented compound: the start of the game,
the start of the week. It reads as a name, is easy to say out loud and to
remember after hearing it once, feels brisk rather than gloomy, and slides
into ordinary sentences wherever Monday would go — "See you on Kickoff",
"Kickoff morning".

## Run it

```sh
python3 main.py
```

The program is deterministic: every run writes the same bytes to
`/output/entry.txt` (override the output directory with
`MAKEFUN_OUTPUT_DIR` for local checks).
