"""One Perfect Dish: Nasi Goreng.

Prints an original Indonesian recipe and writes it to /output/entry.txt.
Python 3.13 standard library only.
"""

import os

RECIPE = """Nasi Goreng - Indonesia's Smoky Fried Rice (serves 2)

Ingredients: 2 cups cold cooked rice (day-old is best), 2 eggs,
150 g chicken thigh, diced, 2 shallots, 3 garlic cloves, 2 red
chillies, 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp shrimp paste,
2 spring onions, 1 lime, 3 tbsp oil, salt.

1. Fry the eggs sunny-side up; set aside.
2. Pound shallots, garlic, chillies and shrimp paste into a rough paste.
3. Heat oil in a wok over high heat. Fry the chicken until golden,
then stir in the paste until fragrant, about 1 minute.
4. Add the rice, kecap manis and soy sauce. Toss hard for 3 minutes
until every grain is glossy and smoky.
5. Season with salt, fold in spring onions and a squeeze of lime.
6. Serve hot, topped with the fried eggs and extra kecap manis.
Eat with cool cucumber slices and crisp prawn crackers (kerupuk).
"""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == RECIPE, "read-back mismatch"
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
