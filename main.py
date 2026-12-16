"""Missed 9 AM call excuse, iteration 5.

Stronger than v4 two ways: the clock brackets the missed call
(8:58 held, 9:04 signed, so 9:00 died mid-lift), and the
inventory gains the best man, turning the wedding cake from
cargo into a wedding party the narrator personally detained.
The lease punch stays as the smaller disaster.
"""

import os

# Revision: inventory climaxes on people, not objects -- fern,
# then best man, then mum on speaker last, the one witness.
EXCUSE = (
    "8:58, held lift: sofa, goldfish, wedding cake, cat, "
    "twin lamps, fern, best man, mum on speaker. "
    "9:04, signed his lease."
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
