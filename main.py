# -*- coding: utf-8 -*-
"""make.fun entry program (extra: One Line for 2027).

Bounty: One Line for 2027: Bitcoin and AI
(make.fun slug: u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Writes the exact approved one-line entry to /output/entry.txt.
Approved 2026-12-12 by the authorized review subagent (Zhang delegated
approval; free entries may all be entered). Verified at 141 characters
(limit 200). No trailing newline is added, so the file is byte-identical
to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of exactly one line, at most 200 characters. This program
asserts that bound before writing, so a miscounted draft fails loudly
here instead of at grading.
"""
import os

# The approved entry line, verbatim.
ENTRY = "By the end of 2027, Bitcoin clears $180,000 as AI agents quietly run half of all crypto trades \u2014 and no one can tell the bots from the bulls."
MAX_CHARS = 200  # bounty gate: one line, at most 200 characters

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
