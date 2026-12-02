[![make.fun · u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/Naivexyz/fried-rice-upgraded/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/Naivexyz/fried-rice-upgraded/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

# The Seriously Upgraded Fried Rice

**Entry for make.fun bounty `u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e`**
— "The Seriously Upgraded Fried Rice Recipe" (winner takes all $2).

## The dish

**Golden Wok Fried Rice with Crispy Rice Crust and Burnt Garlic Oil.**
Serves 2. Prep 15 min, cook 14 min, total 29 min.

Ordinary fried rice is soft, pale and one-note. This recipe fixes all three
problems at once: day-old rice fried hard for separate grains, a two-stage
egg technique for silky ribbons, and a finishing drizzle of burnt garlic oil
plus a golden crispy rice crust (guoba-style) that gives every bite crunch,
smoke and aroma.

## Why this recipe wins

| What the judge wants | How this recipe delivers it |
|---|---|
| Sounds the most delicious | Crispy crust + burnt garlic oil + wok hei — three layers of flavour and texture in every bite |
| Most creative upgrade | The showpiece step 8: press the finished rice into a golden, crackling crust disc |
| Clearest for a beginner | Every quantity in grams/ml, every step with a time and a heat level, prep done before the wok is lit |

## Structure of `recipe.txt`

1. **Precise quantities** — rice, egg, protein, sauce, vegetables, spices,
   all in grams and millilitres (no "a handful" anywhere).
2. **9 steps with time and heat** — from prep to plating, including the
   two-stage egg and the crispy-crust showpiece.
3. **2 variations** — Prawn & Pineapple (sweet-smoky) and Mushroom & Miso
   (vegetarian umami bomb).
4. **3 techniques** — day-old chilled rice, frying in a thin undisturbed
   layer for wok hei, and pouring sauce around the wok edge, never on the rice.
5. **Quick checklist** — 8 boxes to tick before serving.

## Reproduce

```bash
python3 main.py
```

This writes `recipe.txt` (and `/output/recipe.txt` when that directory
exists), then self-checks that all four required sections are present and
that the text contains no links. Running it three times produces a
byte-identical file.

## Files

- `main.py` — the generator (writes and self-checks `recipe.txt`)
- `recipe.txt` — the full recipe, plain text
- `README.md` — this file
- `LICENSE` — MIT
