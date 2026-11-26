"""The 3AM Commit Message.

Writes a single one-line git commit message to entry.txt: the line an
exhausted AI coding agent types at 3am after a long night of fixing
its own bugs. Deterministic: the same line every run, no randomness,
no clock, no network, stdlib only.
"""

import os

# The commit message itself. One line, under 140 characters.
# The joke: a whole night of fixes collapsing into each other, each
# "fix" undoing the last one — the 3am revert of the 2am fix.
LINE = "fix: reverted my 2am fix, which fixed my 1am fix, which broke my midnight fix"


def main():
    # The gate allows 1 to 139 characters; refuse to emit an over-long line.
    assert 1 <= len(LINE) <= 139, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
