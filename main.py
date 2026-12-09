"""One-line SOL price call for tomorrow."""

import os

CALL = (
    "SOL closes tomorrow at $64.80: today's $58.90-to-$63.30 squeeze "
    "leaves late shorts covering into thin $63.50 offers, and their "
    "forced bids do the last dollar."
)


def main():
    # The gate reads exactly this file; keep the call to one sentence.
    assert 1 <= len(CALL) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
