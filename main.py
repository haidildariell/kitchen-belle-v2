#!/usr/bin/env python3
"""Kitchen Belle v2: whole-gram La Vie Est Belle-inspired recipe."""

import os

ENTRY = (
    "La Vie Est Belle, weighed like a cake (100g): Top: blackcurrant 1g, pear 2g; "
    "Heart: iris 3g, jasmine 2g, orange blossom 2g; Base: praline 4g, vanilla 3g, "
    "patchouli 1g, tonka bean 2g \u2014 20g oils, every amount a whole gram. "
    "1) Tare a glass on a kitchen scale; add base, heart, top in that order, "
    "swirling each in. 2) Pour in 40g perfumer's alcohol, swirl clear, then 40g "
    "more (100g total); funnel into a labelled 100ml spray bottle. "
    "3) Macerate 14 days dark, shaking daily week one, rest 2 days. "
    "Candy-bright pear first, praline coat last. "
    "Patch-test one drop inside your elbow and wait 24 hours before wearing."
)

PYRAMID = (
    ("blackcurrant", 1), ("pear", 2),
    ("iris", 3), ("jasmine", 2), ("orange blossom", 2),
    ("praline", 4), ("vanilla", 3), ("patchouli", 1), ("tonka bean", 2),
)


def check_entry():
    """Gate: 1-800 chars, all nine notes present, oils sum to 20g."""
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    lowered = ENTRY.lower()
    for note, grams in PYRAMID:
        assert f"{note} {grams}g" in lowered, note
        assert grams == int(grams), note
    oils = sum(grams for _, grams in PYRAMID)
    layers = (sum(g for _, g in PYRAMID[:2]), sum(g for _, g in PYRAMID[2:5]),
              sum(g for _, g in PYRAMID[5:]))
    assert layers == (3, 7, 10), layers
    assert oils == 20
    assert oils + 40 + 40 == 100
    assert "100g total" in ENTRY and "kitchen scale" in ENTRY
    assert ENTRY.rindex("Patch-test") > ENTRY.rindex("Macerate")
    assert ENTRY.endswith("before wearing.")
    return len(ENTRY)


def write_entry():
    """Primary write to the output dir; local copy best-effort only."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    primary = os.path.join(output_dir, "entry.txt")
    with open(primary, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    try:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass
    return primary


def main():
    check_entry()
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
