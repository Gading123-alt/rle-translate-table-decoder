"""Fastest run-length decoder: one translated byte pass, prebuilt runs.

The input line (letter + decimal count pairs, LF at the end) is read
from the single file in MAKEFUN_INPUT_DIR (default /input) and the
decoded line plus one LF is written to the matching .out file in
MAKEFUN_OUTPUT_DIR (default /output).

Speed comes from removing work from the hot loop:
- bytes.translate turns digit bytes into their numeric values 0-9 in
  C, and the trailing LF into the letter 'z', so the LF itself
  flushes the last run and no end-of-input branch is needed.
- Runs of up to 64 copies of every letter are prebuilt once, so the
  common flush is a table lookup and a bytearray extend, with no
  allocation. Longer runs (rare: at most a few dozen per line) fall
  back to one bytes multiplication via the IndexError path, which
  costs nothing when it is not taken.
- No imports beyond os (already loaded by the interpreter), no
  regular expressions, no text decoding: everything stays bytes.
"""

from os import O_CREAT, O_RDONLY, O_TRUNC, O_WRONLY, close, environ, listdir
from os import open as _open
from os import read as _read
from os import write as _write

# '0'..'9' -> 0..9, LF -> 'z' (sentinel letter that flushes the
# final run). Every other byte is left unchanged.
_TABLE = bytes.maketrans(b"0123456789\n", bytes(range(10)) + b"z")


def main():
    # Prebuilt runs: _runs[letter][count] for count 0..64. Index 0 is
    # the empty run flushed by the first letter of the line.
    runs = [None] * 256
    for letter in range(97, 123):
        char = bytes([letter])
        runs[letter] = [char * count for count in range(65)]

    try:
        input_dir = environ["MAKEFUN_INPUT_DIR"]
        output_dir = environ["MAKEFUN_OUTPUT_DIR"]
    except KeyError:
        input_dir = "/input"
        output_dir = "/output"

    # Low-level fd IO: no buffered-io objects to build or tear down.
    # One read covers the largest legal line (100,000 pairs, at most
    # eight bytes each, plus the LF).
    name = listdir(input_dir)[0]
    fd = _open(input_dir + "/" + name, O_RDONLY)
    data = _read(fd, 2097152)
    close(fd)

    out = bytearray()
    count = 0
    letter = 122  # 'z'; its zero run is empty, so the first flush is free
    for byte in data.translate(_TABLE):
        if byte < 10:
            count = count * 10 + byte
        else:
            try:
                out += runs[letter][count]
            except (IndexError, TypeError):
                # Count above 64, or a byte outside a-z (never in a
                # valid line): build that one run directly.
                out += bytes([letter]) * count
            letter = byte
            count = 0
    # Flush once more in case the line arrived without its LF; after
    # a normal LF this appends the empty zero run.
    try:
        out += runs[letter][count]
    except (IndexError, TypeError):
        out += bytes([letter]) * count
    out += b"\n"

    fd = _open(output_dir + "/" + name[:-2] + "out",
               O_WRONLY | O_CREAT | O_TRUNC, 0o644)
    view = memoryview(out)
    while view:
        view = view[_write(fd, view):]
    close(fd)


main()
