# The Pettiest Line a Program Ever Delivered

Entry for the make.fun bounty
[u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
— "The Pettiest Line a Program Ever Delivered" ($2.24, free entry).

## The line

> My fitness tracker congratulated me on 10,000 steps while I was asleep in bed.

78 characters, one line. The pettiest thing a piece of software has ever
done to a person: the gadget strapped to your wrist, whose entire job is
knowing whether you moved, proudly celebrating a marathon you slept through.

## How it works

`main.py` is a small deterministic program (no network, no randomness). It
writes the line above to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt` when the variable is not set.

## Run it

```sh
python3 main.py
# with a custom output dir:
MAKEFUN_OUTPUT_DIR=/tmp/mf-test-out python3 main.py
cat /tmp/mf-test-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
