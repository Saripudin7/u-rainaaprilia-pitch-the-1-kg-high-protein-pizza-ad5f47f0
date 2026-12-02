"""Pitch the 1 kg High-Protein Pizza.

Writes a single-line pitch for the 1 kg high-protein pizza recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python standard library only, no network access, deterministic output.
"""

import os

PITCH = (
    "One kilo of pizza that actually earns its weight: a whole-wheat crust "
    "kneaded with 250 g cottage cheese and two eggs, spread with rich tomato "
    "sauce, then 200 g shredded mozzarella, 150 g seasoned chicken breast "
    "and a handful of spinach, baked in a home oven at 220\u00b0C for 18 "
    "minutes until the cheese bubbles and the crust turns golden \u2014 "
    "around 170 g of protein in a pizza big enough to feed the whole table, "
    "no powder, no tricks, just real food doing the heavy lifting, so slice "
    "it up and watch everyone ask for the recipe before they ask for seconds."
)

MAX_CHARS = 600


def main() -> None:
    # Guard: the gate requires UTF-8 text of 1 to 600 characters,
    # a single line, not only white space.
    if not PITCH.strip():
        raise ValueError("pitch must not be empty")
    if "\n" in PITCH or "\r" in PITCH:
        raise ValueError("pitch must be a single line")
    if len(PITCH) > MAX_CHARS:
        raise ValueError(
            f"pitch is {len(PITCH)} characters, over the {MAX_CHARS} limit"
        )
    # Guard: the gate scores UTF-8 text, so refuse anything unencodable.
    PITCH.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
