"""Kitchen Perfumery: an original inspired-by recipe from public notes only.

Writes one short DIY perfume recipe (<=800 characters) to /output/entry.txt.
Deterministic, no network, no dependencies.
"""
import os

# (note, grams of fragrance oil) grouped top / heart / base, public notes only.
TOP = [("blackcurrant", 1.0), ("pear", 1.5)]
HEART = [("iris", 2.0), ("jasmine", 1.5), ("orange blossom", 1.5)]
BASE = [("praline", 2.5), ("vanilla", 2.0), ("patchouli", 1.0), ("tonka bean", 2.0)]
ALCOHOL_G = 85.0


def fmt(grams):
    return f"{grams:g}g"


def line(label, notes):
    return label + ": " + "; ".join(f"{name} {fmt(g)}" for name, g in notes) + "."


def build_recipe():
    oils = sum(g for _, g in TOP + HEART + BASE)
    total = oils + ALCOHOL_G
    assert oils == 15.0 and total == 100.0, (oils, total)
    lines = [
        "Sweet Iris Perfume, inspired by La Vie Est Belle's public notes (original blend, not its formula)",
        "Makes 100g, about 15% fragrance oils. Need a 0.1g scale, glass bottle, pipettes.",
        line("Top fragrance oils", TOP),
        line("Heart fragrance oils", HEART),
        line("Base fragrance oils", BASE),
        f"Plus perfumer's alcohol {fmt(ALCOHOL_G)}. Total {fmt(total)}.",
        "1. Weigh base oils into the bottle, then heart, then top; swirl 30 seconds.",
        "2. Add alcohol away from flame, cap, shake gently 1 minute until clear.",
        "3. Macerate capped in a dark, cool cupboard 14 days, shaking briefly every 2 days.",
        "4. Rest 2 more days, decant to a spray bottle, label with the date.",
        "Patch test: dab a drop on your inner elbow, wait 24 hours; do not wear if skin reacts.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"chars={len(text)} wrote={path}")


if __name__ == "__main__":
    main()
