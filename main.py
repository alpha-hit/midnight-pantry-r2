#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Card, round-2 polish.

Round 1 ranked 3736 of 5152 with a miso-butter chickpea pasta card, in a
field flooded with peanut-chilli noodles and chickpea pasta. This round
changes hero ingredient, texture and trick decisively.

Variants drafted in-session:
A. Sardine-mustard crumb skillet: tinned sardines, stale-bread crumbs
   fried in the tin oil, mustard+vinegar emulsifying that oil into a
   sharp sauce. Exact grams, 9 minutes, one pan, no fresh produce.
   CHOSEN: freshest angle, a rescue trick that sounds wrong (cook in
   the tin oil; crumbs on top, never stirred in), tightest fit.
B. Curried pea and instant-mash soup with crisped onion: cosy, but
   instant mash reads as a compromise and the flavour arc is flat.
   Rejected: less surprising, weaker head-to-head flavour.
C. Smoked-paprika white-bean shakshuka on toast: reliable, but the
   field already holds many shakshuka and bean-toast cards.
   Rejected: too close to the crowd that buried round 1.
"""

import os

CARD = """3:04 A.M. SARDINE-MUSTARD CRUMB SKILLET - serves 1, 9 minutes, one pan
You need: 1 tin sardines in oil (120g, keep the oil), 60g stale bread torn pea-size, 2 tsp Dijon or English mustard, 1 tsp any vinegar, 1/2 tsp chilli flakes, 1 small garlic clove grated (or 1/4 tsp powder), pinch of sugar, black pepper.
1. Tip the sardine oil (about 2 tbsp) into a cold pan, add crumbs and a pinch of salt. Fry medium-high 3-4 minutes, shaking often, until deep gold; lift out.
2. Same pan, low heat: mash sardines with a fork 30 seconds, stir in mustard, vinegar, sugar, chilli, garlic and 2 tbsp water. Simmer 90 seconds until glossy, never dry.
3. Spoon onto a plate, rain crumbs over the top only - never stir in, or they sog in 60 seconds. Pepper hard. Eat from the pan if washing-up feels illegal.
Pro tip: mustard plus vinegar turns fishy tin oil into a sharp, lemony sauce, so no lemon is needed; too salty? Loosen with 1 tbsp water, not more bread."""


def main() -> None:
    print(CARD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = os.path.join(output_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(CARD + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
