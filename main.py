"""Bitcoin Next Friday: One Number, One Reason.

Writes one exact USD price call for Friday Dec 18, 2026 with a single
concrete market reason to /output/entry.txt. Deterministic, offline,
standard library only.
"""

import os

# Spot was ~$47.6k on Dec 13 after a -29% month; the call prices one more
# leg of December tax-loss supply into thin holiday books by Dec 18.
ENTRY = (
    "Bitcoin closes Friday Dec 18 at $45,850: tax-loss selling hits thin "
    "holiday liquidity, and ETF bids still have not replaced Q4's $10B "
    "in long liquidations."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
