import os

# One call, one shelf above, one line below that proves it wrong.

CALL = (
    "SOL closes tomorrow at $59.20, inside $58.60-$59.80: the liquidation "
    "flush to $51.74 cleared crowded longs, the reclaim of $57.50 traps late "
    "shorts, and thin Sunday liquidity lets their covering carry price to the "
    "$60 shelf, not through it. An hourly close below $54.70 voids the call."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
