"""Word Frequency Sprint — fastest word counter (make.fun).

Reads the single test text from /input/<id>.in (the only file in /input)
and writes the 100 most frequent words to /output/<id>.out, one per line
as `word count`: most frequent first, ties broken alphabetically.
Falls back to stdin/stdout when /input does not exist (local testing).

Under the kit's process driver (grade-local --driver process) the mounts
are stand-ins: the input/output directories arrive as the MAKEFUN_INPUT_DIR
and MAKEFUN_OUTPUT_DIR environment variables instead of real /input and
/output paths, so those are tried as well (only when they hold a case).

A word is a maximal run of ASCII letters (A-Z, a-z); counting is
case-insensitive, words are printed in lowercase. Every other byte is a
separator (this is a bytes-level program, so non-ASCII bytes, including
multi-byte UTF-8 sequences such as e-acute, sharp-s, dotless-i, curly
quotes, other scripts and emoji, are separators by construction, and no
case-folding pitfall such as casefold() turning ß into "ss" can occur).

Speed: one bytes.translate pass (C) maps A-Z to a-z and every other byte
to a space, bytes.split() (C) tokenizes, collections.Counter (C) counts,
and Counter.most_common(100) (C) plus an alphabetical fix-up of the
tied-at-the-boundary words picks the top 100. No per-character Python loop.
"""

import os
import sys
from collections import Counter

# Byte translation table: A-Z -> a-z, a-z -> a-z, every other byte -> space.
_TABLE = bytes(
    (i + 32 if 65 <= i <= 90 else i if 97 <= i <= 122 else 32)
    for i in range(256)
)


def _top100(counts):
    """Top 100 (word, count) pairs: count desc, ties alphabetical asc.

    Counter.most_common(100) is C-fast but breaks ties by first-seen order,
    so fix up the boundary: every word above the 100th count is in, and
    among the words tied at that count the alphabetically first ones win.
    """
    top = counts.most_common(100)
    if len(top) < 100:
        top.sort(key=lambda kv: (-kv[1], kv[0]))
        return top
    thresh = top[-1][1]
    above = [kv for kv in top if kv[1] > thresh]
    tied = sorted(kv for kv in counts.items() if kv[1] == thresh)
    above.sort(key=lambda kv: (-kv[1], kv[0]))
    return (above + tied)[:100]


def _read_input():
    """Return (data, out_path); out_path is None for the stdin/stdout mode."""
    pairs = [
        ("/input", "/output"),
        (os.environ.get("MAKEFUN_INPUT_DIR") or "",
         os.environ.get("MAKEFUN_OUTPUT_DIR") or ""),
    ]
    for in_dir, out_dir in pairs:
        if not in_dir:
            continue
        try:
            names = sorted(os.listdir(in_dir))
        except OSError:
            continue
        if names:
            name = names[0]
            in_path = os.path.join(in_dir, name)
            out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
            with open(in_path, "rb") as f:
                return f.read(), os.path.join(out_dir, out_name)
    return sys.stdin.buffer.read(), None


def main():
    data, out_path = _read_input()
    counts = Counter(data.translate(_TABLE).split())
    top = _top100(counts)
    out = b"\n".join(w + b" " + str(c).encode("ascii") for w, c in top)
    if out:
        out += b"\n"
    if out_path is not None:
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(out)


main()
