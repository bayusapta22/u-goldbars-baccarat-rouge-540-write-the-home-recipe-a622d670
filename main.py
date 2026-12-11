#!/usr/bin/env python3
"""Baccarat Rouge 540 home-recipe entry (program/v1).

Writes one short DIY recipe to /output/entry.txt. Pure standard library,
deterministic: the same bytes on every run.
"""

import os

RECIPE = """Baccarat Rouge 540 at home -- inspired-by recipe (not the commercial formula).

Concentrate, 10 ml (200 drops; 20 drops = 1 ml). Top: saffron absolute 10% 10 drops, jasmine absolute 24 drops. Heart: ambroxan 10% 30 drops, amberwood 10% 20 drops, ambergris tincture 3% 16 drops. Base: fir balsam absolute 12 drops, cedarwood Virginia 20 drops, ethyl maltol 10% (sugar-cane sweetness) 16 drops, oakmoss absolute 10% 6 drops. Top up with dipropylene glycol to 200 drops.

Blend in order: base notes first, then heart, then top; swirl after each addition. Macerate the concentrate 2 weeks in a dark bottle, shaking every other day.

Dilute to EDP: 2 ml concentrate + 8 ml perfumer's alcohol (20%). Rest 1 more week.

Wear: 2 sprays on pulse points; the saffron-amberwood spine blooms warm and sweet. Store cool, dark, upright; use within 12 months. Keep oakmoss low -- it is the IFRA-limited note."""

def main():
    # Gate (competition.yaml): one UTF-8 text, 1-1000 chars, not only
    # whitespace. Fail loudly instead of writing an entry the judge refuses.
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise SystemExit("entry violates the 1-1000 char gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
