"""Bitcoin price call for 00:00 UTC on 8 December 2026.

This program writes a single Bitcoin price call -- a definite price
number plus one sentence of reasoning -- to entry.txt in the output
directory, so the judging harness can read it.
"""

import os

ENTRY = (
    "Bitcoin $40,833 at 00:00 UTC on 8 December 2026: as CME reopens Sunday, weekend-locked desks de-risk on the "
    "OpenAI P=BQP shock after Standard Chartered's $100,000-to-$60,000 cut slashes upside, pulling $44,000 to "
    "Dec 5's low where prior liquidations leave no cascade fuel below."
)

def main():
    """Write the price call to entry.txt and print it."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
