#!/usr/bin/env python3
"""One-Liner Laughs (make.fun).

Writes one joke line to $MAKEFUN_OUTPUT_DIR/entry.txt
(a single line, at most 200 characters, no trailing newline) and prints it.

Deterministic: no input, no network, no randomness, no clock.
"""

import os

JOKE = (
    "My houseplants are fake and somehow still dying. "
    "Even the plastic has given up on me."
)


def main() -> None:
    if "\n" in JOKE or len(JOKE) > 200:
        raise SystemExit("entry must be a single line of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
