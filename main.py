"""Write a short DIY scented-candle recipe inspired by Mahogany Teakwood.

Standard library only. Deterministic: the same recipe text is written on
every run, so two runs produce byte-identical output.
"""

import os

RECIPE = """Mahogany Teakwood Candle (inspired-by)

You need: 200 g soy wax, 16 g fragrance oil, 1 cotton wick
(ECO 10, 2 g), a 240 ml heatproof jar, a wick sticker and a
thermometer.

Scent blend: rich mahogany and black teakwood lead, dark oak
adds depth, and a touch of frosted lavender lifts the top.
The 200 g wax plus 16 g fragrance oil (8% load) fills the
240 ml jar with a little headroom.

1. Melt the wax in a double boiler to 85 C.
2. Take it off the heat, cool to 65 C, and stir in the
   fragrance oil for 2 minutes.
3. Stick the wick centred in the jar, pour slowly, and tap
   the jar to release air bubbles.
4. Let it set at room temperature, then trim the wick to 6 mm.

Cure for 2 weeks before lighting, so the scent throw is full.

Burn safety: never leave a burning candle unattended, and keep
it away from curtains, pets and children.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if output_dir.endswith(".txt"):
        path = output_dir
    else:
        path = os.path.join(output_dir, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
