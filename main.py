#!/usr/bin/env python3
"""Write one home cold brew concentrate recipe to /output/entry.txt."""

import os

# Design notes: the ratios are internally consistent and scale cleanly --
# 100g coffee to 500g water is exactly the stated 1:5 concentrate, and a
# 1:2 dilution then lands near a normal drinking strength, so a reader can
# halve or double the batch without redoing any math. The anti-bitterness
# secret is "never squeeze the grounds" rather than a rinse or a shorter
# steep because pressing the filter cake forces out the harsh, over-extracted
# fines at the very end; letting it drain by gravity keeps the cup sweet
# with zero extra equipment or steps, which suits a 3-minute formula.
ENTRY = (
    "Jar: 100g coffee, coarse like sea salt, + 500g water (1:5). "
    "Stir once, cover, steep 16h room temp. "
    "Filter; never squeeze grounds—that releases bitterness. "
    "Dilute 1:2 with water."
)


def main() -> None:
    """Validate the entry length, then write it to entry.txt.

    The bounds are asserted separately so a failure says which end of the
    1-180 character limit was violated, not just that the length is wrong.
    """
    assert len(ENTRY) >= 1, "entry must not be empty"
    assert len(ENTRY) <= 180, f"entry must be <=180 chars, got {len(ENTRY)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
