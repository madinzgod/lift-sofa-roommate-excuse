"""Missed 9 AM call excuse, iteration 6.

Double v5's cast and stakes: the groom himself and the rings
join the detained wedding party, so the narrator is not just
holding furniture -- he is personally delaying a wedding, with
mum on speaker as witness, and still signs the lease at 9:04.
"""

import os

# Revision: rings placed just before mum so the two things that
# can ruin the wedding -- lost rings, witnessing mother -- climax.
EXCUSE = (
    "8:58, held lift: groom, sofa, goldfish, wedding cake, cat, "
    "best man, rings, mum on speaker. 9:04, signed his lease."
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
