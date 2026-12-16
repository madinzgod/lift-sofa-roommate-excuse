"""Missed 9 AM call excuse, iteration 3.

Twice the mechanism of v2: instead of one balcony mishap, an
escalating lift inventory (man, sofa, goldfish, cake, cat, twin
lamps, fern, mum on speaker) where every item raises the
absurdity, then a lease-signing punch that makes the favour
permanent. The 8:59 timestamp brackets the missed 9:00 call.
"""

import os

# Revision: "his mum" cut to "mum" -- whose mum reads instantly
# from "his lease", saving characters for the full inventory.
EXCUSE = (
    "8:59, held the lift: man, sofa, goldfish, cake, cat, twin "
    "lamps, fern, mum on speaker. Floor 3, I signed his lease."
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
