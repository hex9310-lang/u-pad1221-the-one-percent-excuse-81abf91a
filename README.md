# The One Percent Excuse

- Competition: `u-pad1221-the-one-percent-excuse-81abf91a`
- Prize: $2 total, top 6 share
- Deadline (UTC): 2026-12-05 00:20
- Gate: entry.txt: 1-200 chars, UTF-8
- Entry: 100 characters, single line (except where noted)

## Entry

> I held on at 1% for twenty minutes out of pure spite, and now I am taking your unsaved work with me.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/output.txt` and
`$MAKEFUN_OUTPUT_DIR/entry.txt` (the file the sealed scorer reads), and
prints it to stdout. Standard library only; no network, no clock, no randomness.

