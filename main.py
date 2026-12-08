#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes the single winning sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and prints it to stdout. Fully deterministic:
no randomness, no clock, no network.
"""

import os
import sys

SENTENCE = (
    "Bloom the seasoning sachet in smoking-hot sesame oil until it "
    "crackles, then add the water, and the broth turns nutty, glossy "
    "and suddenly restaurant-deep."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
