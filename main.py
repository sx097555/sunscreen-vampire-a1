#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one sales line, at most 199 characters, that sells sunscreen
to a vampire, to /output/entry.txt (and prints it). The angle: a
vampire has spent centuries dodging the sun like a bad ex and never
had brunch outdoors — so sell him daylight in a bottle.
"""

import os
import sys

PITCH = (
    "Four centuries dodging the sun like an ex, and you've never "
    "brunched outdoors — one dab of my garlic-free SPF 10000 and "
    "daylight is yours: no coffin, no crispy edges, no sparkle. "
    "First bottle free."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(PITCH) <= 199:
        print(f"pitch is {len(PITCH)} chars, must be 1-199", file=sys.stderr)
        sys.exit(1)
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"({len(PITCH)} characters)")


if __name__ == "__main__":
    main()
