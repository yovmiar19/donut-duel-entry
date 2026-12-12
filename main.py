import os

ENTRY = """Gula Melaka Coconut-Lime Donuts (12)
Dough: 500g bread flour, 180ml coconut milk (38C), 60ml water (38C), 7g instant yeast, 40g sugar, 8g salt, 2 eggs (100g), 50g soft butter, zest of 1 lime.
Glaze: 120g gula melaka (palm sugar), 60ml coconut milk, 20g butter, pinch salt, 100g icing sugar, 40g toasted coconut.
1. Whisk coconut milk, water, yeast, sugar; rest 5 min, foamy. Add flour, salt, eggs, zest; knead 5 min. Add butter; knead 6-8 min, smooth and elastic.
2. Cover; rise 60-75 min until doubled. Roll 1.5cm thick; cut twelve 8cm rings (3cm holes), reroll scraps once. Proof on parchment 30-40 min until puffy; a dent springs back halfway.
3. Glaze: simmer gula melaka, coconut milk, butter, salt 2 min. Cool 5; whisk icing sugar to glossy ribbons.
4. Heat 1L oil to 175C. Fry 3 at a time, parchment up, peel off: 60-75 sec per side, deep gold; reheat to 175C between batches. Drain 2 min.
5. Dip tops in glaze, shower with coconut. Caramel-dark, fragrant, lime-bright; best within 2 hours."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
