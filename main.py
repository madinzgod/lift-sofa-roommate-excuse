"""Missed 9 AM call excuse, iteration 4.

Raises v3's stakes: the plain cake becomes a wedding cake, so
holding the lift at 8:59 is no longer politeness -- one dropped
item ruins a wedding, which makes signing his lease on floor 3
feel like the smaller disaster. Escalating inventory intact,
118 of the 120-character gate.
"""

import os

# Revision: the wedding cake implies whose morning this was, so
# no characters are spent naming the man separately.
EXCUSE = (
    "8:59, held the lift: sofa, goldfish, wedding cake, cat, "
    "twin lamps, fern, mum on speaker. Floor 3, I signed his lease."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
