# SPDX-License-Identifier: MIT
"""Write one funny toddler-negotiation line to entry.txt."""

import os

LINE = (
    "Deal: I eat three peas, you read two stories, "
    "and the broccoli says sorry first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
