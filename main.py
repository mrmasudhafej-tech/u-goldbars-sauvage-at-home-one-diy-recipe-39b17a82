"""Write one DIY Sauvage-inspired perfume recipe to entry.txt."""

import os
from pathlib import Path


TEXT = (
    "Sauvage-Inspired DIY Eau de Parfum: 30 ml at 18% fragrance.\n"
    "\n"
    "TOP: Calabrian bergamot oil, 1.5 ml (30 drops) — bright citrus opening.\n"
    "HEART: lavender oil, 1.0 ml (20 drops); Sichuan pepper oil, 0.4 ml "
    "(8 drops); star anise oil, 0.3 ml (6 drops) — peppered herbal heart.\n"
    "BASE: ambroxan, 1.4 g; vanilla absolute, 0.8 ml (16 drops) — warm, "
    "musky, long-lasting base. Fragrance total: 5.4 ml.\n"
    "\n"
    "MIX IN ORDER: dissolve the ambroxan in 24.6 ml perfumer's alcohol, "
    "add vanilla, then the heart oils, then bergamot last. Stir 1 minute "
    "and seal in amber glass.\n"
    "MACERATE 14 days, cool and dark, shaking daily. Chill 24 hours, "
    "filter, bottle. Bergamot first, peppered lavender next, "
    "ambroxan-vanilla longest. Final concentration: 18% — add no water.\n"
    "\n"
    "SAFETY: patch-test one diluted drop on the inner forearm and wait "
    "24 hours; never use it neat. Alcohol is flammable: "
    "no flames, ventilate well. Avoid sun on skin where worn (bergamot). "
    "Store sealed, cool, away from heat and children.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
