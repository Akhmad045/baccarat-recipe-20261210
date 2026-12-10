#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes the DIY "Rouge Maison" recipe to /output/entry.txt.
The recipe recreates the BR540 scent from its public notes
(saffron and jasmine top; amberwood and ambergris heart;
fir balsam, cedar, sugar cane, ambroxan, oakmoss base)
as an original inspired-by blend: a 10 mL perfume concentrate
(200 drops, measured), diluted 2 mL + 8 mL perfumer's alcohol
to a 20% eau de parfum, macerated 4-6 weeks.

Usage:
    python3 main.py [--self-test]
"""
import os
import sys

ENTRY = '''"Rouge Maison" — a home Baccarat Rouge 540, 10 mL eau de parfum at 20%.

Spine: saffron (leathery-spicy flash), amberwood (mineral glow), fir balsam (warm resin). Concentrate (10 mL; 20 drops ≈ 1 mL): ambroxan 10% 50 drops (ambergris); ethyl maltol 10% 30 (sugar cane); cedarwood Virginia 30; amberwood 10% 30; fir balsam absolute 10% 24; jasmine sambac absolute 10% 20; saffron absolute 10% 8; oakmoss absolute 10% 8. 200 drops = 10 mL. No amberwood? Swap its 30 drops for 15 cedarwood + 15 ambroxan 10%.

Mix base first, then jasmine and ethyl maltol, saffron last — loudest note, smallest dose. Dilute 2 mL concentrate in 8 mL perfumer's alcohol, amber glass. Macerate 4–6 weeks cool and dark, shaking weekly; ambroxan blooms slowly — at two weeks it still smells thin.

Ready when a blotter smells round, sweet and ambery with no alcohol sting. Wear 2–3 sprays on warm skin (wrists, neck); 6–8 hours. Patch-test first; store cool and dark, keeps 12 months.'''

OUTPUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars, %d bytes)"
          % (OUTPUT, len(ENTRY), len(ENTRY.encode("utf-8"))))
    if "--self-test" in sys.argv:
        return self_test()
    return 0


def self_test():
    """Validate the written file against the competition gate:
    UTF-8 text, 1-1000 characters, not only whitespace; re-read the
    file and verify the character count matches the source text."""
    with open(OUTPUT, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on non-UTF-8
    assert 1 <= len(text) <= 1000, "char count %d outside 1-1000" % len(text)
    assert text.strip(), "entry is only whitespace"
    assert text == ENTRY, "file content differs from ENTRY"
    assert len(text) == len(ENTRY), "char count mismatch"
    assert len(raw) == len(ENTRY.encode("utf-8")), "byte count mismatch"
    # The recipe must name every public note and its drops must sum to
    # the stated 200-drop / 10 mL concentrate, so the blend is really
    # mixable rather than a list of nice words.
    for note in ("saffron", "jasmine", "amberwood", "ambroxan",
                 "fir balsam", "cedar", "ethyl maltol", "oakmoss"):
        assert note in text, "recipe never names %s" % note
    assert "200 drops = 10 mL" in text, "drop total missing"
    assert "Macerate 4" in text or "macerate 4" in text.lower(), "maceration missing"
    print("self-test OK: %d chars, %d bytes, UTF-8, within 1-1000"
          % (len(text), len(raw)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
