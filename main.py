import os
from functools import lru_cache

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
with open(input_dir + "/" + name, "rb") as f:
    data = f.read()


@lru_cache(maxsize=None)
def run(letter, count):
    # letter is the byte value of a-z; count is its decimal text.
    # Distinct (letter, count) pairs are few next to the pair count,
    # so caching each decoded run skips nearly every int() parse and
    # run allocation; map() then drives the whole decode from C.
    return bytes((letter,)) * int(count)


# Letters alone (digits and the LF deleted), in pair order.
letters = data.translate(None, b"0123456789\n")
# Counts alone: letters turned to spaces, then split on whitespace.
counts = data.translate(
    bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
).split()

with open(output_dir + "/" + name[:-3] + ".out", "wb") as f:
    f.write(b"".join(map(run, letters, counts)))
    f.write(b"\n")
