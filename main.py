#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes a single sales line to /output/entry.txt: a sunscreen pitch
aimed at a vampire who has spent six centuries dodging daylight.
"""
import os

# The pitch: six centuries of night shifts, one sunrise finally on the
# table — the joke lands on the vampire surviving dawn long enough
# to grumble about the hour, not on coffins, mirrors or garlic.
ENTRY = (
    "SPF 50: watch a sunrise for the first time in six centuries, "
    "vampire \u2014 and live to complain about how early it is."
)


def main():
    # Gate mirror: the entry must be 1-199 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise SystemExit("entry violates the 1-199 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
