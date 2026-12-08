#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes the entry line to the output dir.

The single upgrade: mayu, the black garlic oil ramen shops finish bowls
with. One spoonful turns a thin packet broth smoky and deep.
"""
import os

LINE = (
    "Finish with mayu, the black garlic oil ramen shops burn on purpose: "
    "one spoonful and the thin broth goes smoky, bitter and deep, "
    "like it simmered for hours."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
