#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt.
Deterministic: no network, no randomness, no file reads outside the repo.
"""

import os

TEXT = (
    "Electric toothbrush, 2026: a handle that buzzed every thirty seconds and "
    "stopped dead at two minutes, because its owner, having bought a machine "
    "to brush for them, could not be trusted to count that far."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
