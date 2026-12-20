# SPDX-License-Identifier: MIT
"""Toddler negotiation: three peas, two stories, broccoli apologizes."""
import os
# A tiny contract with absurd terms: the toddler trades peas for
# stories and demands an apology from the vegetable, in that order.
LINE = ("Deal: I eat three peas, you read two stories, and the "
        "broccoli says sorry first.")
assert 1 <= len(LINE) <= 120 and "\n" not in LINE
out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
open(out, "w", encoding="utf-8").write(LINE + "\n")
# Broccoli has retained counsel but will probably settle.
print(len(LINE), "chars ->", out)
