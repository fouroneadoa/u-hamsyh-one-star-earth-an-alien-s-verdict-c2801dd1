#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict -- entry program.

Writes a single two-sentence one-star review of Earth, filed by a
disappointed alien tourist, to entry.txt in the output directory.

Output directory: MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback.
The program never deletes the output directory (it is the grader's
mount point) and uses only the standard library. The output is fully
deterministic: the same fixed text on every run.
"""

import os

ENTRY = (
    "My first meal on Earth was a dish called a hot dog, which contained "
    "neither, and they charged extra for eating it standing up in the rain. "
    "One star; I asked to speak to the chef and was directed to a vending "
    "machine."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
