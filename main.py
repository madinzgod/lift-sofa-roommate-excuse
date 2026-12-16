"""One-line excuse for the missed 9 AM call, iteration 2.

Stronger than the live sofa line: a neighbour's toddler, pyjamas,
a balcony, firefighters, and a piece of toast that explains
itself. The two clock times bracket the 9:00 call, so the excuse
is believable in structure even though it is absurd in content.
"""

import os

# Revision: dropping "still" keeps the toast punch inside the
# 120-character gate and makes the rescue time land cleaner.
EXCUSE = (
    "At 8:59 my neighbour's toddler locked me on the balcony in "
    "pyjamas; firefighters freed me at 9:07, holding his toast."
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
