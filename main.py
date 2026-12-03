# Entry for "The Seriously Upgraded Fried Rice Recipe" — a make.fun recipe entry.
import os

TEXT = "Seriously Upgraded Fried Rice\nSauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white pepper. Protein: 200g chicken or prawns, 1 tsp soy, 1 tsp cornflour. Veg: 100g peas, 1 diced carrot, 4 spring onions (whites and greens apart). Egg: 3, beaten, pinch of salt. Aromatics: 3 garlic cloves, 1 tbsp ginger, minced. Base: 600g jasmine rice, chilled overnight.\nMethod: Sear protein in 1 tbsp oil, high heat, 3 min; set aside. Scramble eggs 1 min, still soft; set aside. Fry garlic, ginger and whites in 1 tbsp oil, 30 sec. Add rice and carrot: press flat 1 min, toss, repeat 4 min until grains crackle. Pour sauce around the pan edge; toss 1 min. Return protein, egg, peas; toss 1 min. Finish with greens.\nVariations: (1) Kimchi, spam and mozzarella. (2) Curry powder and raisins with a fried egg on top.\nTips: (1) Day-old dry rice only - fresh rice steams soggy. (2) Never crowd the pan; use two batches. (3) Sauce on the pan edge, not the rice, for smoky flavour."
LIMIT = 1000


def entry() -> str:
    text = TEXT.strip()
    assert text, "the recipe must not be empty"
    assert len(text) <= LIMIT, "the recipe is over the 1000 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
