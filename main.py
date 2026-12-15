#!/usr/bin/env python3
"""Write the deterministic Kitchen Perfumery competition entry."""

import os
from pathlib import Path

ENTRY = (
    "50g Public-Note Blend (inspired by La Vie Est Belle; original).\n"
    "Ingredients (perfume-grade oils/accord): Top: blackcurrant fragrance oil 0.7g; pear oil 1.0g. Heart: iris oil 0.5g; jasmine oil 0.8g; orange blossom oil 0.8g. Base: praline accord 0.8g; vanilla oil 1.0g; patchouli oil 0.9g; tonka bean oil 1.0g. Carrier: perfumer's ethanol 41.4g; glycerin 1.1g. Total: 50.0g.\n"
    "1) Use a 0.01g scale. Combine all oils/accord in a clean 50mL glass bottle; add ethanol.\n"
    "2) Add glycerin, cap tightly, then shake 30 seconds until clear.\n"
    "3) Rest 24 hours, then shake; macerate 14 days, swirling once daily.\n"
    "Cost: materials about $5.40; a 50mL La Vie Est Belle bottle is about $55, so this batch saves $49.60.\n"
    "Patch test for 24 hours on a small skin area; stop use if redness appears.\n"
)


def main() -> None:
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
