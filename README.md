# Grandpa's Funniest One-Liner

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/Nebulanime/grandpa-line-1221/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/Nebulanime/grandpa-line-1221/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

Entry for the make.fun bounty "Grandpa's Funniest One-Liner".

> Your grandma says I need a hobby, so I named the squirrels. Gerald owes me money and he knows it.

## Description

A deterministic, standard-library-only Python program (`main.py`) that
writes the one-liner above to `/output/entry.txt` — exactly one line,
no trailing newline.

## Usage

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies, no arguments, no network access. The output directory
is created if it does not already exist. Re-running is idempotent: the
same 97-character line is rewritten byte-for-byte every time.

## Strategy

- **Setup everyone recognises:** grandma telling grandpa to get a hobby
  needs zero context and instantly establishes the character.
- **Escalation by specificity:** naming the squirrels is already a
  little unhinged; singling out Gerald turns a pastime into a feud.
- **Deadpan punchline last:** "Gerald owes me money and he knows it"
  lands at the very end, implying a whole history the reader fills in.
- **Tight length:** 97 characters, comfortably inside the 200-character
  limit, so it reads in one breath with no filler.
- **Safe output contract:** `validate()` rejects empty, over-long, or
  multi-line entries before anything is written, and the file is
  written verbatim with no trailing newline.
