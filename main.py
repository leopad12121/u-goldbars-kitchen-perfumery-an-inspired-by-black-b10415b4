#!/usr/bin/env python3
"""Write the kitchen-perfumery recipe to /output/entry.txt.

The competition asks for one short original DIY perfume recipe
inspired by the notes of Black Opium — black coffee, vanilla,
jasmine, orange blossom, pear, pink pepper, patchouli and
cedar — with grams per ingredient, mixing steps, maceration
and curing time, and patch-test notes, in 1000 characters or
fewer. Eight candidate ratios were drafted (see
CANDIDATES.md); the winner keeps coffee absolute at 0.60 g
against vanilla at 0.45 g in a 10.00 g batch, so the bitter
note leads and the vanilla only rounds it. The florals and
pear stay as lift, and patchouli and cedar ground the blend
without swamping it.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for
local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

RECIPE = (
    "Midnight Roast, No Sugar — a 10 g batch where bitter black "
    "coffee leads and vanilla only rounds it, never sweetens it "
    "into a cafe drink.\n"
    "Weigh into a clean amber bottle, base first: patchouli oil "
    "0.18 g, cedarwood oil 0.14 g, vanilla absolute 0.45 g; then "
    "dark-roast coffee absolute 0.60 g; then, as lift only, "
    "jasmine absolute 0.15 g, "
    "orange blossom absolute 0.12 g, pear accord 0.10 g, pink "
    "pepper oil 0.06 g. Pour in perfumer's alcohol 8.20 g in "
    "two halves, shaking 30 seconds between pours so the thick "
    "absolutes dissolve instead of clumping. Cap and macerate "
    "dark and cool for 14 days, shaking daily for the first "
    "week; cure 7 more days untouched, then filter if cloudy "
    "and bottle. Patch test on the inner elbow, wait 24 hours, "
    "and stop if it itches or reddens; keep off broken skin, "
    "away from eyes, and away from flame."
)


def main() -> None:
    assert RECIPE.strip(), "entry must not be only white space"
    assert 1 <= len(RECIPE) <= 1000, f"length {len(RECIPE)} outside 1-1000"
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in RECIPE.lower(), f"missing note: {note}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(RECIPE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
