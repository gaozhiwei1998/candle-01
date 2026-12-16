"""Entry for make.fun's kitchen candle recipe bounty.

An inspired-by mahogany teakwood candle with gram weights,
temperatures, cure time, and safety notes for a home kitchen.
"""

import os

# Rationale:
# Stating 200 g and ~8% fragrance makes the recipe reproducible.
# Gram weights for wax and each oil remove guesswork for beginners.
# Wood oils lead, lavender and geranium soften, oakmoss darkens the base.
# Melt and pour temperatures prevent sweating and poor scent throw.
# Stirring and cooling steps explain binding, not just listing actions.
# Cure time and burn length teach an even melt pool, avoiding tunnelling.
# Patch-test and unattended-flame warnings keep a kitchen recipe safe.
# The closing scent description ties it back to the inspired-by brief.

LINE = "Mahogany Teakwood, kitchen version (200 g candle, ~8% fragrance): melt 184 g soy wax flakes in a bain-marie to 75C. Off the heat, stir in 16 g fragrance blend: 6 g mahogany/wood fragrance oil, 4 g teakwood or cedarwood oil, 3 g lavender oil, 2 g geranium oil and 1 g oakmoss or patchouli oil for the dark woody base. Stir two minutes so the oil binds, cool to 60C, then pour slowly into a warmed jar with a centred cotton wick. Cure 7 days before first burn; burn 2-3 hours at a time so the melt pool reaches the edges. Patch-test the oils on skin first, keep away from curtains and pets, never leave it lit unattended. Warm polished wood and clean lavender, unmistakably in that family."
GATE = 1000


def write_entry(line, out_dir):
    """Validate the entry and write it to out_dir/entry.txt as UTF-8."""
    if not line or not line.strip():
        raise ValueError("entry must be non-empty")
    if len(line) > GATE:
        raise ValueError(f"entry is {len(line)} chars, gate is {GATE}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(LINE, out_dir)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
