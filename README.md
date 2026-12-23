# Fastest Run-Length Decoder in Python 3.13

![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/zetinhere/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/zetinhere/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)

Entry for the make.fun bounty
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

`main.py` reads the single run-length encoded line from `/input/<id>.in`
(or `$MAKEFUN_INPUT_DIR`) and writes the decoded string plus one LF to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

How it stays fast, with no heavy imports:

- `bytes.translate` splits the line into its letters (digits deleted)
  and its counts (letters turned to spaces, then `split()`), both in C.
- Distinct (letter, count) pairs are few next to the pair count, so an
  `lru_cache`d run builder parses each distinct count and allocates
  each distinct run only once.
- `map()` drives the cached builder over all pairs from C, and one
  `b"".join(...)` plus a single write emits the answer.
