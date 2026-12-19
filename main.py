#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula - round 3 polish.

Brief: one short cold brew concentrate recipe for a home brewer with a
kitchen scale, a jar, a filter and basic tools; exact grams of coffee
and water, a grind cue, a steep time, a dilution ratio and one pro
secret that keeps the cup free of bitterness; plain English, family
audience, within the 180 character cap. Judged by a specialty-roaster
persona on ratio precision, repeatability, flavour balance and
crystal-clear steps.

Three original candidates drafted in this session:

A (chosen, 178 chars):
  "100g breadcrumb-coarse coffee + 500g cold water (1:5). Stir 20s,
   lid, fridge (4C) 16h. Paper-filter, never squeeze. Serve 60g +
   120g ice-water (1:2): silky cocoa, no bitter bite."
  Why: every number a home scale can hit exactly (100/500, 60/120),
  both ratios stated, a grind cue anyone can picture, fridge
  temperature for repeatability, the no-squeeze secret as the
  anti-bitterness trick, and a texture/taste payoff at the end.

B (rejected, 167 chars):
  "90g coarse coffee + 450g cold water (1:5). Pour 100g, wait 60s,
   sink the crust, add rest. Fridge 15h, paper-filter. Serve 1:2
   over ice: round, chocolatey, never harsh."
  Why not: the two-pour crust step reads fussy for a 3-minute
  morning routine, and dilution is a bare ratio with no serving
  grams, so repeatability is weaker than A.

C (rejected, 165 chars):
  "85g coarse coffee + 510g cold water (1:6), pinch of salt, counter
   14h. Strain twice through paper. Dilute 1:1 with cold milk or
   water: mellow, sweet, no bitter edge."
  Why not: counter temperature varies by kitchen, so the steep is
  not repeatable; salt is the most-seen trick in this field; and
  1:6 diluted 1:1 lands thinner than a concentrate should.

The program writes the chosen recipe to entry.txt inside
MAKEFUN_OUTPUT_DIR when that variable is set, and always prints it.
Deterministic: no clock, no randomness, no network.
"""

import os
import sys

ENTRY = (
    "100g breadcrumb-coarse coffee + 500g cold water (1:5). "
    "Stir 20s, lid, fridge (4C) 16h. Paper-filter, never squeeze. "
    "Serve 60g + 120g ice-water (1:2): silky cocoa, no bitter bite."
)

MAX_CHARS = 180


REQUIRED = ("100g", "500g", "breadcrumb-coarse", "16h", "1:2", "never squeeze")


def main() -> int:
    assert len(ENTRY) <= MAX_CHARS, len(ENTRY)
    for token in REQUIRED:
        assert token in ENTRY, token
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
