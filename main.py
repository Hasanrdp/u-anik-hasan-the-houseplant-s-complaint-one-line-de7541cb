#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a week
without water to /output/entry.txt. One line, 16 words, deterministic:
every run writes the exact same bytes.
"""

import hashlib
import os

LINE = "The watering can is three feet away. I can see it. I have counted its holes."

# Pinned expected output: the exact bytes /output/entry.txt must hold.
EXPECTED_SHA256 = "d0b283cc3e946394889ed5ac79c0058e28e329ab7cb6f31fa5451f068c5dda7b"
EXPECTED_BYTES = 77


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"byte count changed: {len(data)} != {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("output hash changed: refusing to write a different line")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(LINE)


if __name__ == "__main__":
    main()
