#!/usr/bin/env python3
"""Emit the SOL one-line call for tomorrow into entry.txt.

The call itself is fixed at build time. It was priced against the live
SOL/USD quote fetched on 2026-12-09 (CoinGecko: SOL $62.35, BTC $50,587)
and that day's news: the Fed decision due at 2pm ET, and the nearest
short-liquidation cluster sitting at $63.30, just above the spot price.
The program does no network access and needs nothing beyond the
standard library; it only writes one line to a file.
"""

import os
import sys

CALL = (
    "Tomorrow SOL squeezes to $65.00 once the Fed's decision clears, "
    "as shorts clustered at $63.30 are forced to buy back and the "
    "bounce turns into a stampede."
)


def pick_output_dir():
    """Honour $MAKEFUN_OUTPUT_DIR, else fall back to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return chosen


def main(argv):
    del argv
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(CALL + "\n")
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    if not 1 <= len(written) <= 160:
        print("entry.txt is %d chars, outside the 1-160 gate" % len(written),
              file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (target, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
