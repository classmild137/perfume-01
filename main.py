#!/usr/bin/env python3
"""Madam Moiselle perfume - DIY 'inspired by' recipe entry.

Writes one short recipe (274 chars, inside the 1-280 gate) to
/output/entry.txt. Deterministic: identical bytes on every run.
"""

import os

ENTRY = (
    "Madam Moiselle DIY: 30ml alcohol, top 8 orange, 6 mandarin, "
    "6 bergamot, 4 orange blossom; heart 8 Turkish rose, 5 jasmine, "
    "3 ylang-ylang, 2 mimosa; base 4 patchouli, 5 white musk, "
    "3 vanilla, 2 vetiver, 2 tonka, 1 opoponax. Macerate 4 wks. "
    "Patch-test; citrus oils: avoid sun."
)


def main() -> None:
    # Gate self-check: entry must be 1-280 chars of non-blank UTF-8 text.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry violates gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
