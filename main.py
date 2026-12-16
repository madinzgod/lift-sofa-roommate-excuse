"""Missed 9 AM call excuse, iteration 7.

The whole wedding is now in the lift: bride and groom, cake,
rings, best man, mum on speaker. Delaying one call has become
delaying a marriage, and the lease punch still lands at 9:04.
"""

import os

# Revision: bride first -- the person with most to lose opens
# the inventory, mum on speaker closes it as witness.
EXCUSE = (
    "8:58, held lift: bride, groom, sofa, goldfish, wedding "
    "cake, cat, best man, rings, mum on speaker. 9:04, signed lease."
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
