#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun entry (program/v1).

Writes one short line, the funniest excuse for being late to work,
to /output/entry.txt. Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = "I got stuck behind a house being moved down the highway."

# The bounty gate: /output/entry.txt must hold one short line of 1-140
# characters, not only white space. Fail loudly here instead of
# submitting a line the judge would never see.
if not (1 <= len(ENTRY) <= 140):
    raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")
if len(ENTRY.split()) > 25:
    raise ValueError(f"entry must be at most 25 words, got {len(ENTRY.split())}")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
