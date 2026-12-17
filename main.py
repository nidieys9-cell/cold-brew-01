#!/usr/bin/env python3
"""Write one home cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY = (
    "Jar: 100g coffee, coarse like sea salt, + 500g water (1:5). "
    "Stir once, cover, steep 16h room temp. "
    "Filter; never squeeze grounds—that releases bitterness. "
    "Dilute 1:2 with water."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
