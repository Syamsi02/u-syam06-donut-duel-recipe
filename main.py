"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt: exact amounts, timed kneading / proofing / frying steps,
two topping variations, and three fail-proof tips. Pure standard library.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUT - SOFT, FLUFFY, NEVER GREASY (24 donuts)

DOUGH: flour 1000 g; instant yeast 11 g; sugar 120 g; salt 12 g; eggs 2 large (100 g); warm milk 500 ml (38-40 C); butter 80 g, softened; vanilla 1 tsp.

1. Mix flour, yeast, sugar, salt. Add eggs, vanilla, milk; mix to a shaggy dough.
2. Knead 10-12 min until stretchy (windowpane). Knead in butter 3-4 min until glossy.
3. Rest 10 min. Proof 60-90 min at 28 C until doubled.
4. Roll 1 cm thick, cut 8 cm rings. Proof 30-40 min until puffy and jiggly.
5. Fry at 170-175 C, 60-90 sec per side, until deep golden. Drain on rack.

TOPPINGS: (A) Glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts. (B) Cinnamon sugar: toss hot donuts in 100 g sugar + 2 tsp cinnamon.

TIPS: 1. Not greasy: hold oil at 170-175 C and fry 3-4 at a time; cool oil soaks in. 2. Rise fully: proof until doubled and jiggly; under-proofed donuts stay dense. 3. Stay soft: add no extra flour while kneading; warm leftovers 10 sec."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Gate check: entry must be UTF-8 text of 1 to 1000 characters.
    raw = text.encode("utf-8")
    raw.decode("utf-8")
    assert 1 <= len(text) <= 1000, "entry length %d out of gate" % len(text)
    assert text.strip(), "entry is only whitespace"
    print("wrote %s (%d characters)" % (path, len(text)))
    return path, text


if __name__ == "__main__":
    main()
