"""Write the midnight pantry recipe card for the make.fun bounty.

The revision swaps the first draft's peanut noodles -- the dish every
other tired cook also reaches for -- for a tomato-egg skillet built
from the back of the cupboard: one can of tomatoes, two eggs, toast,
and the spice jars. It solves the same midnight problem (no fresh
shopping, one pan, no improvised ratios) with more flavour per line,
and it is shorter, because a bleary-eyed cook scans a tight card
faster than a long one. Every quantity is in grams, spoons or
minutes, and every step names its heat and its timing, so nothing
has to be guessed at 1 a.m.

The card is assembled from its sections and checked against the
bounty's form before anything is written: several lines, 600 to 950
characters (the brief's range, inside the gate's strict 1000 cap),
with ingredients, a numbered method and one pro tip all present,
and a number in every ingredient line and every step.
"""

import os
from pathlib import Path


TITLE = "MIDNIGHT TOMATO-EGG SKILLET (1 pan, 12 min)"
INTRO = "Dinner from a can, two eggs and toast."

INGREDIENTS = (
    "1 tbsp oil; 1/2 tsp garlic powder, 1 tsp smoked paprika, "
    "1/2 tsp cumin, 1/4 tsp chilli flakes",
    "400g can chopped tomatoes; 1/2 tsp sugar; 3/4 tsp salt "
    "(less if your cheese is salty)",
    "2 eggs; 30g grated hard cheese; 2 slices bread",
)

METHOD = (
    "Medium heat: warm oil 30 seconds; stir spices 20 seconds "
    "until fragrant, not dark.",
    "Add tomatoes, sugar and salt. Simmer uncovered 6-8 minutes "
    "until a spoon leaves a brief trail.",
    "Low heat: make 2 wells, crack in eggs, add cheese. Lid on "
    "4-5 minutes, until whites set and yolks stay soft.",
    "Toast bread meanwhile. Rest 1 minute, then spoon eggs and "
    "sauce over toast.",
)

PRO_TIP = (
    "Reduce the tomatoes before adding eggs: it concentrates "
    "flavour and stops them poaching in pink water. Too thick? "
    "Loosen with 1 tbsp water."
)

MIN_CHARS = 600
MAX_CHARS = 950
GATE_MAX_CHARS = 1000


def build_card() -> str:
    """Assemble the recipe card and check it against the form.

    The gate accepts UTF-8 text of 1 to 1000 characters; the brief
    asks for 600 to 950 across several lines, covering ingredients,
    exact ratios, a step-by-step method and one pro tip. Checking
    the length, the sections and the numbered steps here means a
    careless later edit fails loudly at build time instead of
    quietly shipping an off-form card.
    """
    lines = [TITLE, INTRO, "Ingredients"]
    lines.extend(f"- {item}" for item in INGREDIENTS)
    lines.append("Method")
    lines.extend(f"{n}. {step}" for n, step in enumerate(METHOD, 1))
    lines.append(f"Pro tip: {PRO_TIP}")

    for line in lines:
        if not line or line != line.strip():
            raise ValueError(f"card lines must be trimmed, got {line!r}")
        if any(ch in line for ch in "\n\r\t"):
            raise ValueError(f"card lines must stay single, got {line!r}")

    card = "\n".join(lines)
    if not MIN_CHARS <= len(card) <= MAX_CHARS:
        raise ValueError(
            f"card is {len(card)} chars, brief asks {MIN_CHARS}-{MAX_CHARS}"
        )
    if len(card) + 1 > GATE_MAX_CHARS:  # trailing newline included
        raise ValueError(f"card plus newline exceeds {GATE_MAX_CHARS} gate cap")
    for heading in ("Ingredients", "Method", "Pro tip:"):
        if heading not in card:
            raise ValueError(f"card is missing its {heading!r} section")
    if len(METHOD) < 3 or len(INGREDIENTS) < 3:
        raise ValueError("card needs real ingredients and steps, not a sketch")
    # Exact ratios and timings are the point of the card: a line with
    # no number in it is a guess the cook has to make, so refuse it.
    for item in INGREDIENTS:
        if not any(ch.isdigit() for ch in item):
            raise ValueError(f"ingredient line needs a quantity: {item!r}")
    for step in METHOD:
        if not any(ch.isdigit() for ch in step):
            raise ValueError(f"method step needs a time or quantity: {step!r}")
    return card


def output_path() -> Path:
    """Return where the entry belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    card = build_card() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(card, encoding="utf-8")
    except OSError:
        # Local runs may not be allowed to create /output. The graded
        # sandbox provides it, so this fallback only helps at home.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(card, encoding="utf-8")


if __name__ == "__main__":
    main()
