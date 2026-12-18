#!/usr/bin/env python3
"""Write the entry line for the fridge-at-midnight bounty.

The midnight fridge check as a respawn point: nothing has spawned
since the last visit eleven minutes ago, and we check anyway.
"""

import os

ENTRY = (
    "At midnight I open the fridge like a respawn point, "
    "half-expecting new loot to have spawned since my last visit "
    "eleven minutes ago."
)


def check(entry: str) -> None:
    # Gate: one sentence, 1-280 characters, scene named up front.
    assert 1 <= len(entry) <= 280
    assert "\n" not in entry
    assert entry.endswith(".") and entry.count(".") == 1
    assert entry.startswith("At midnight I open the fridge")


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
