import os

ENTRY = """MIDNIGHT PEANUT NOODLES
Serves 1, 10 min, one pot, no shopping trip.

Ingredients:
100g spaghetti or noodles
3 tbsp peanut butter
2 tbsp soy sauce
1 tbsp vinegar or lime juice
1 tsp honey or sugar
1 tsp chilli flakes
1 garlic clove, grated
1 cup frozen peas
1 egg plus 1 tsp oil (optional)

Method:
1. Cook noodles in salted water, 1 min less than packet time. Add peas for last 2 min.
2. In your bowl, whisk peanut butter, soy, vinegar, honey, chilli, garlic. Thick is right.
3. Save a mug of the noodle water, then drain.
4. Whisk 4 tbsp hot noodle water into sauce spoon by spoon until glossy like custard.
5. Toss noodles in sauce 30 sec. Fry egg in oil in same pot, medium heat 2 min, runny yolk, lay on top.

Pro tip: Cold water, or all the hot water at once, makes peanut sauce seize and split. Coaxed spoon by spoon, it turns silky. No egg? Use half a tin of tuna or chickpeas."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
