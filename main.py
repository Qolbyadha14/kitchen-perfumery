#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe.

Writes one DIY perfume recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. One short, simple DIY recipe inspired by La Vie Est Belle,
   explicitly not the original formula.
2. All public notes worked: blackcurrant + pear (top), iris +
   jasmine + orange blossom (heart), praline + vanilla +
   patchouli + tonka bean (base).
3. Every ingredient in grams on a 0.1g kitchen scale; the oils
   (4.7g) plus perfumer's alcohol (25.3g) add up to 30.0g.
4. Ordered mixing and maceration steps a first-timer can follow
   without guessing: weigh base-heart-top, add alcohol, shake,
   macerate 14 days, filter if cloudy, rest.
5. Ends with one patch-test safety note and nothing beyond it.
"""

import os
import sys

ENTRY = (
    "La Vie Est Belle, kitchen-inspired (30g, not the original "
    "formula): Top: blackcurrant bud absolute 0.3g, pear accord "
    "0.6g. Heart: iris/orris oil 0.5g, jasmine absolute 0.7g, "
    "orange blossom oil 0.5g. Base: praline accord 0.8g, vanilla "
    "absolute 0.6g, patchouli oil 0.3g, tonka bean absolute "
    "0.4g. Plus perfumer's alcohol 25.3g (total 30.0g). "
    "1) On a 0.1g kitchen scale, weigh base into an amber "
    "bottle, then heart, then top; swirl 30 seconds. "
    "2) Add alcohol, cap, shake gently 1 minute. "
    "3) Macerate in a dark cupboard 14 days, shaking once "
    "daily for week 1; the praline-vanilla base rounds out as "
    "the pear softens. "
    "4) If cloudy, pass through a coffee filter into a 30ml "
    "spray bottle; rest 2 days. "
    "Patch test first: dab a drop inside your elbow, wait 24 "
    "hours, and skip it if skin itches or reddens."
)

MAX_CHARS = 800

# Every ingredient with its weighable amount in grams. The entry
# text and this table must agree, and the amounts must add up to
# the stated 30.0g batch.
INGREDIENTS_G = {
    "blackcurrant bud absolute": 0.3,
    "pear accord": 0.6,
    "iris/orris oil": 0.5,
    "jasmine absolute": 0.7,
    "orange blossom oil": 0.5,
    "praline accord": 0.8,
    "vanilla absolute": 0.6,
    "patchouli oil": 0.3,
    "tonka bean absolute": 0.4,
    "perfumer's alcohol": 25.3,
}


def validate(text):
    """Check the gate and the judge criteria locally."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    # Criterion 3: amounts add up to the stated batch size, and
    # each one is weighable on a 0.1g kitchen scale.
    total = round(sum(INGREDIENTS_G.values()), 1)
    if total != 30.0:
        raise ValueError(f"ingredients add up to {total}g, not 30.0g")
    for name, grams in INGREDIENTS_G.items():
        if round(grams * 10) != grams * 10:
            raise ValueError(f"{name} is not weighable at 0.1g steps")
        if f"{name} {grams}g" not in text:
            raise ValueError(f"entry is missing {name} {grams}g")
    # Criterion 2: the note architecture stays labelled in order,
    # top before heart before base.
    positions = [text.index(label) for label in ("Top:", "Heart:", "Base:")]
    if positions != sorted(positions):
        raise ValueError("note layers are out of order")
    # Criterion 4: mixing and maceration steps stay numbered and
    # in order, with the 14-day maceration intact.
    steps = [text.index(f"{n})") for n in (1, 2, 3, 4)]
    if steps != sorted(steps) or "14 days" not in text:
        raise ValueError("mixing/maceration steps are out of order")
    # Criterion 5: the entry ends with the patch-test note and
    # nothing beyond it.
    if not text.endswith("skip it if skin itches or reddens."):
        raise ValueError("entry must end with the patch-test note")
    if text.index("Patch test") < steps[-1]:
        raise ValueError("patch-test note must come after the steps")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
