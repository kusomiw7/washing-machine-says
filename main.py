#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes one line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the funniest thing a washing machine would say, in its own voice.

The judge weighs, in order: that the voice could only be a washing
machine's (drum, spin, rinse, lint trap), the surprise of the turn,
an attitude that holds from first word to last, every word earning
its place with the laugh landing early, and freshness. The line
below is smug throughout: the machine, mid-spin, claims it knows
its owner better than the therapist does.
"""

import os

# 130 characters: inside the 1-280 gate, no trailing newline.
ENTRY = (
    "I spin at 1,200 RPM for thirty minutes and still know more "
    "about you than your therapist — I read your dirty laundry for "
    "a living."
)

# Runner-up: the sock-eater angle is the first joke every washing
# machine reaches for; it loses on freshness.
ALTERNATES = [
    "I have eaten one sock from every load you've ever owned, and I "
    "will deny it on spin cycle.",
]


def main() -> None:
    # Gate self-check: fail loudly rather than hand the judge an
    # entry the sealed scorer would refuse (1-280 chars, one line).
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY:
        raise SystemExit(f"entry fails gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)  # outputs must be readable by every user


if __name__ == "__main__":
    main()
