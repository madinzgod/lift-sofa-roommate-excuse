"""Write the one-line excuse for the missed 9 AM call.

The joke needs a morning a real person could have lived, so it
stays small and physical: one held lift door, one stranger moving
furniture alone, and a favour that quietly turns into a tenancy.
No alarm clock, no traffic, no oversleeping.
"""

import os

# Tightened from the first draft, which ran past the 120-character
# gate: "all by himself" and "basically" were padding, and the
# punch lands harder when the roommate claim arrives unqualified.
EXCUSE = (
    "Sorry, I held the lift at 8:59 for a man moving a sofa alone; "
    "by floor three I was his roommate and you'd hung up."
)


def main() -> None:
    # The gate: UTF-8 text, 1 to 120 characters, a single line.
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
