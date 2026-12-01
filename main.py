"""Donut Duel entry: write a complete 1 kg high-protein donut recipe to
/output/entry.txt (UTF-8, 1-1000 chars). Deterministic, stdlib only."""

import os

RECIPE = """THE 1 KG DONUT: SOFT, FLUFFY, NEVER GREASY
Makes about 24 donuts.

DOUGH - 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 12 g salt, 2 eggs (100 g), 450 ml warm milk, 80 g soft butter.
Mix flour, yeast, sugar and salt. Add eggs and milk; knead 10 min until smooth. Add butter; knead 8 min more until elastic and passes the windowpane test. Rest 10 min.
PROOF - Cover and proof 60 min at 28°C until doubled. Punch down gently, roll to 1.5 cm, cut 8 cm rings. Proof again 30 min until puffy.
FRY - Heat oil to 175°C. Fry 90 seconds per side until golden. Drain on a rack, not paper, so the base stays crisp.
GLAZES - (1) Vanilla: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Chocolate: 120 g dark chocolate + 40 g butter, melted.
TIPS - 1) Keep oil at 175°C: cooler oil soaks in grease, hotter oil browns raw middles. 2) Never over-proof; puffy, not collapsed, means a full rise. 3) Eat within 6 hours, or warm 10 seconds in the microwave to stay soft."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
