"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Deterministic: the same line, byte for byte, on every run.
Standard library only, no network, no secrets, reads nothing outside
this repository.
"""

import os

LINE = "I'm not indecisive \u2014 I'm in a superposition of every decision at once, and you just collapsed me into the worst one."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
