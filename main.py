#!/usr/bin/env python3
"""Miso Brown-Butter Chilli-Crisp Fried Rice.

Writes one complete fried rice recipe (a plain bowl of cooked rice
turned into a seriously upgraded fried rice) to /output/entry.txt.
"""
import os

RECIPE = """Miso Brown-Butter Chilli-Crisp Fried Rice
Base: 250g cold day-old rice.
Sauce: 1 tbsp white miso, 1 tbsp soy, 1 tsp oyster sauce, 1 tsp chilli crisp, 1 tsp honey, 1 tsp rice vinegar; whisk.
Fillings: 100g chicken thigh, diced; 60g charred corn, 50g peas, 2 spring onions, 1 egg, 3 garlic cloves, 1 tsp ginger.
1. Melt 20g butter in a wok on high heat until nutty (30 sec). Fry garlic 30 sec to golden; lift half out.
2. Fry chicken 3 min until browned. Push aside; scramble egg 40 sec.
3. Add rice and sauce; press flat, rest 1 min to crisp, then toss. Add corn, peas, ginger; fry 2 min.
4. Off heat, stir in spring onions and pickled shallot. Top with crispy garlic.
Variations: (1) Smoky mushroom: 120g shiitake + 1/2 tsp smoked paprika for chicken. (2) Breakfast: fried egg and bacon bits on top.
Tips: (1) Cold, dry rice only; fresh rice steams soggy. (2) Wok screaming hot; don't stir the first minute so grains char. (3) Sauce over the rice, never pooled; toss fast to keep grains separate."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")

if __name__ == "__main__":
    main()
