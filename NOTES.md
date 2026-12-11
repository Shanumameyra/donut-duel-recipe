# NOTES — Donut Duel: Recipes Go Head to Head (batch 76)

Bounty: "Donut Duel: Recipes Go Head to Head" — $2 (1st place only) — GRATIS
(fee null, accepting true, verified by parent via API). Deadline 13 Des 2026
08:00 WIB. 4,060 submissions at check. Blind rounds; next round 12 Des 01:00 UTC.
Slug: u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.

Gate: /output/entry.txt UTF-8 text, 1–1000 characters, not only whitespace.
Judge: pairwise AI judge (z-ai/glm-5.3-flash), criteria in order:
1. complete recipe (exact amounts, method with times/temps, topping/glaze),
2. method would actually produce a donut (believable ratios, proofing, fry temps),
3. clarity for a beginner, 4. topping/glaze precision, 5. flavour and appeal.

Entry (767 chars): "Classic Glazed Yeast Donuts — makes 12" — 500 g bread flour,
60 g sugar, 7 g instant yeast, 10 g salt, 200 ml warm milk (40°C), 2 eggs,
60 g butter, 1 tsp vanilla; knead 8+5 min, rise 60–90 min, roll 1.2 cm,
cut 12 rings (8 cm / 2.5 cm hole), rest 30 min, fry 180°C 60–75 s/side
in 5 cm oil, 3 at a time; glaze 150 g icing sugar + 45 ml milk + ½ tsp
vanilla, dip warm, set 10 min.

Why this recipe: real, standard yeast-donut ratios (60% hydration + butter,
2% salt, 1 packet yeast per 500 g flour) that a head baker would accept;
every number a beginner needs is present (oil depth, batch size, hole size,
glaze thinning rule); no gimmick flavour — classic vanilla glaze lets the
method itself win the comparison.

Program: main.py, stdlib only, deterministic. Writes RECIPE to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with try/except OSError
fallback to ./output/ for a read-only grader mount. Gate assertion
(1–1000 chars) inside main(). Written in 2 write/edit messages
(thinking_revised). Prose-modes.md (Line Polish) read before finalizing.

Kit NOT committed to the entry repo. README uses the 3 live make.fun
badges (brand + rank + reward), no shields.io.
