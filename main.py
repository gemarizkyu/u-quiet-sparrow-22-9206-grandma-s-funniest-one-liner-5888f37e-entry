# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner entry.

Writes one short text a grandma would send to /output/entry.txt.
Deterministic, dependency-free, no network, no randomness: every run
writes the exact same bytes, so a replay matches the live run.
"""

import os

# The joke: Gran treats the doorbell camera like a family member she
# must reassure, then confesses to the pie theft in the same breath
# and signs off in shouty capitals, the way grandmas text.
LINE = (
    "Honey, I waved at your doorbell camera so you'd know I'm home "
    "safe. I also ate the pie you were saving. Love, GRAN x"
)

MAX_CHARS = 120  # the gate: entry.txt is 1 to 120 UTF-8 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
