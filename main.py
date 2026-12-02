#!/usr/bin/env python3
"""Generate the upgraded fried rice recipe as plain text.

Writes recipe.txt to $MAKEFUN_OUTPUT_DIR (default /output),
then self-checks that all four required sections are present.

Sandbox note: the grader runs this as `python3 -P -s /bot/main.py` with
CWD `/` on a read-only filesystem and the repo read-only at /bot, so the
program must write ONLY inside the output directory — never a relative
path and never into /bot.
"""
import os
import sys

RECIPE = """THE SERIOUSLY UPGRADED FRIED RICE
Golden Wok Fried Rice with Crispy Rice Crust and Burnt Garlic Oil
Serves 2 | Prep 15 min | Cook 14 min | Total 29 min

WHY THIS RECIPE IS AN UPGRADE
Ordinary fried rice is soft, pale and one-note. This version fixes all three
problems at once: day-old rice fried hard for separate grains, a two-stage
egg technique for silky ribbons, and a finishing drizzle of burnt garlic oil
plus a crispy rice crust that gives every bite crunch, smoke and aroma.

================================================================
PRECISE QUANTITIES
================================================================
RICE
  Day-old cooked jasmine rice, chilled overnight  400 g (about 2 cups cooked)
  Neutral oil (peanut or sunflower)               2 tbsp (30 ml)

EGG
  Large eggs                                       3
  Salt                                             1/4 tsp (1.5 g)
  White pepper                                     1/8 tsp

PROTEIN
  Boneless chicken thigh, cut into 1 cm cubes      200 g
  OR peeled prawns, butterflied                    180 g

SAUCE (mix together before you start cooking)
  Light soy sauce                                  1 tbsp (15 ml)
  Dark soy sauce                                   1 tsp (5 ml)
  Shaoxing wine                                    1 tbsp (15 ml)
  Oyster sauce                                     1 tsp (5 ml)
  Sugar                                            1/2 tsp (2 g)
  Sesame oil                                       1 tsp (5 ml)

VEGETABLES
  Frozen peas and diced carrots, thawed            100 g (50 g peas + 50 g carrots)
  Spring onions, white and green parts separated   45 g (3 stalks)
  Garlic, finely minced                            4 cloves (about 12 g)
  Fresh ginger, finely minced                      1 tbsp (about 10 g)

SPICES AND FINISHING
  White pepper, freshly ground                    1/2 tsp
  Chilli flakes                                    1/4 tsp (optional)
  Burnt garlic oil (see step 7)                    1 tbsp (15 ml)
  Toasted sesame seeds                             1 tsp (3 g)
  Extra oil for the crispy crust (step 8)          1 tbsp (15 ml)

================================================================
STEP BY STEP
================================================================
Step 1 - Prep everything first (15 minutes, no heat)
  Break the chilled rice apart with wet hands until every grain is
  separate. Beat the eggs with the salt and white pepper. Mix the sauce
  in a small bowl. Keep the spring onion whites, greens, garlic and
  ginger in separate piles. Fried rice cooks in 14 minutes, so nothing
  can wait for chopping once the wok is hot.

Step 2 - Sear the protein (2 minutes, highest heat)
  Heat 1 tbsp oil in a wok over maximum heat until it just starts to
  smoke. Spread the chicken in a single layer and do not touch it for
  60 seconds. Flip once, cook 60 seconds more, until the edges are
  browned. Remove to a plate. The wok must stay smoking hot.

Step 3 - Cook the egg in two stages (1 minute, medium-high heat)
  Lower the heat slightly, add 1 tsp oil, pour in the beaten eggs.
  After 10 seconds, push the set edges toward the centre with a spatula
  and tilt the wok so raw egg flows out. At 40 seconds, when the eggs
  are 80 percent set and still glossy, remove them. They finish cooking
  later in the rice, so they stay silky instead of rubbery.

Step 4 - Bloom the aromatics (45 seconds, high heat)
  Add the remaining oil. Fry the garlic and ginger for 20 seconds until
  fragrant but not brown, then add the spring onion whites and chilli
  flakes for 25 seconds. This is the flavour base - if the garlic
  burns here, start again.

Step 5 - Fry the rice hard (4 minutes, highest heat)
  Add the rice and press it flat against the wok in a thin layer.
  Leave it untouched for 60 seconds so the bottom crisps, then toss
  once and press flat again. Repeat three times. You should hear
  constant sizzling and see individual grains jumping. Pour the sauce
  around the edge of the wok, not on the rice, and toss for 30 seconds
  until every grain is coated and dry.

Step 6 - Bring it together (2 minutes, high heat)
  Return the chicken and the eggs to the wok. Add the peas and carrots,
  toss for 60 seconds. Break the egg into ribbons as you toss. Season
  with the white pepper and taste - add a few drops more soy only if
  needed. The rice should look dry and glossy, never wet.

Step 7 - Make the burnt garlic oil (2 minutes, medium heat, separate pan)
  While the rice rests, heat 1 tbsp oil in a small pan, add 8 g thinly
  sliced garlic (2 cloves) and fry, stirring constantly, for 60-90 seconds
  until deep golden at the edges. Remove from the heat immediately -
  it darkens fast. This oil is the upgrade: smoky, nutty, unforgettable.

Step 8 - THE SHOWPIECE: press a golden crispy crust (2 minutes, high heat)
  This is the step that makes people say "wow" before the first bite.
  Heat 1 tbsp oil in a clean non-stick pan over high heat until it
  shimmers. Pack half the fried rice firmly into the pan in an even
  1.5 cm layer and press it down hard with a spatula. Do not move it
  for 90 seconds. Listen for the crackle and lift one edge - underneath
  should be deep golden brown, like the crust on a clay-pot rice
  (guoba). Slide the whole disc onto a plate, crust side up. Repeat
  with the second half. You now have two crispy rice cakes with a
  soft, smoky centre - crunch on the outside, tender inside.

Step 9 - Serve (plating)
  Spoon any remaining loose rice beside the crusts, drizzle the burnt
  garlic oil over everything, and scatter the spring onion greens and
  sesame seeds. Serve at once while the crust is still crackling -
  the contrast between the shattering crust and the silky egg ribbons
  is the whole point of this recipe.

================================================================
TWO VARIATIONS
================================================================
Variation 1 - Prawn and Pineapple (sweet and smoky)
  Swap the chicken for 180 g butterflied prawns and add 100 g diced
  fresh pineapple with the peas in step 6. The pineapple caramelises
  against the hot wok and the sweet-sour juice lifts the whole dish.
  Add an extra 1 tsp of soy sauce to balance the sweetness.

Variation 2 - Mushroom and Miso (vegetarian, umami bomb)
  Swap the chicken for 200 g sliced shiitake mushrooms, seared the
  same way in step 2 until their edges crisp. Stir 18 g white miso
  (1 tbsp) into the sauce mix. Top with a soft fried egg instead of scrambled
  egg ribbons. The miso gives the deep savoury note the meat provided.

================================================================
THREE TECHNIQUES THAT MAKE IT WORK
================================================================
1. Use day-old, chilled rice - never fresh rice.
   Fresh rice holds about 10 percent more surface moisture, which
   steams instead of frying and turns the dish soft and clumpy.
   Overnight in the fridge, the starch firms up and the grains stay
   separate in a hot wok. If you only have fresh rice, spread it on a
   tray and chill it uncovered for at least 2 hours.

2. Fry in a thin layer and leave it alone - that is where wok hei comes from.
   A crowded wok drops below 180 C and steams the rice. Pressing the
   rice flat in a thin layer keeps the wok above 200 C, lets the bottom
   crisp, and creates the smoky char called wok hei. Toss only once a
   minute, not constantly.

3. Sauce around the edge, never on top.
   Pouring sauce directly onto the rice soaks the grains and makes them
   soggy. Pouring it around the hot edge of the wok lets it sizzle,
   reduce and caramelise for a few seconds before it touches the rice,
   so the flavour coats the grains instead of soaking into them.

================================================================
QUICK CHECKLIST
================================================================
  [ ] Rice chilled overnight and broken into separate grains
  [ ] Sauce mixed before cooking starts
  [ ] Wok smoking hot before the chicken goes in
  [ ] Eggs removed while still glossy
  [ ] Rice pressed flat, tossed once a minute
  [ ] Sauce poured around the edge, not on the rice
  [ ] Garlic oil deep golden, served immediately
  [ ] Crispy crust pressed 90 seconds, deep golden underneath

Enjoy - every grain separate, every bite smoky, never soggy.
"""

REQUIRED_SECTIONS = [
    ("quantities", ["PRECISE QUANTITIES", "400 g", "15 ml"]),
    ("steps", ["STEP BY STEP", "Step 1", "Step 9", "crispy crust"]),
    ("variations", ["TWO VARIATIONS", "Variation 1", "Variation 2"]),
    ("techniques", ["THREE TECHNIQUES", "day-old", "wok hei"]),
    ("showpiece", ["THE SHOWPIECE", "guoba", "90 seconds"]),
]


def self_check(text):
    missing = []
    for name, markers in REQUIRED_SECTIONS:
        for marker in markers:
            if marker not in text:
                missing.append(f"{name}: missing {marker!r}")
    if "http" in text or "www." in text:
        missing.append("links found in text (must be plain text, no links)")
    return missing


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "recipe.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    problems = self_check(RECIPE)
    if problems:
        print("SELF-CHECK FAILED:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print(f"OK: wrote {len(RECIPE)} chars, {len(RECIPE.splitlines())} lines")
    print(f"OK: {path} ({os.path.getsize(path)} bytes)")
    print("OK: self-check passed (quantities, steps, variations, techniques)")


if __name__ == "__main__":
    main()
