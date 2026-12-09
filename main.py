#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

The commit message, in a single breath: a Friday 5 PM deploy broke
checkout, and the fix is a revert — done before the weekend could
notice anything went wrong. It is written exactly as-is, one line, no
trailing newline, so the bytes are identical on every run.

Why this line: it works as a real commit subject (conventional
"fix:" style), names what broke (the Friday 5 PM deploy broke
checkout) and that it is fixed (reverted), in as few hard words as
possible, and the humour comes from the hour itself — the weekend as
something that might notice — rather than from a pun bolted on.
"Reverted" is the harder, sharper verb: it is what the fix literally
is, and it cuts two words against "rolled it back".

The script is deliberately boring: it checks the line against the
competition's gate (1 to 200 characters, one line, not blank), creates
the output folder, and writes the file. It reads nothing, calls no
network, rolls no dice, and needs only the Python standard library.
The output is always exactly the LINE constant above — nothing is
templated, sampled, or derived from the clock, so every run agrees.
"""

import os
import sys
from pathlib import Path

LINE = (
    "fix: Friday 5 PM deploy broke checkout; reverted before the "
    "weekend noticed"
)

MIN_CHARS = 1
MAX_CHARS = 200


def pick_output_dir(argv):
    """Where entry.txt goes: --out-dir wins, then env, then /output."""
    if "--out-dir" in argv:
        slot = argv.index("--out-dir")
        if slot + 1 < len(argv):
            return argv[slot + 1]
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main(argv):
    line = LINE
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(f"entry is {len(line)} characters, allowed {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not line.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry spans more than one line", file=sys.stderr)
        return 1
    folder = Path(pick_output_dir(argv))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    # Read it back: the grader keeps only what the file actually holds,
    # so a write that silently landed wrong must fail loudly here.
    if target.read_text(encoding="utf-8") != line:
        print("entry.txt does not match the approved line", file=sys.stderr)
        return 1
    print(f"saved {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
