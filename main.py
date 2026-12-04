#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one original group chat name, at most 140 characters, for the
chat between its author and the make.fun judge AI, to /output/entry.txt.
Deterministic: the same name every run.
"""
import os

# One fixed name, no randomness and no network: the output is identical
# on every run, so the two sandbox runs match byte for byte.
ENTRY = "Court-Appointed Best Friends"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
