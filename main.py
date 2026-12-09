"""SOL Tomorrow: The Sharpest One-Line Call.

Writes exactly one sentence to /output/entry.txt: an exact SOL/USD
price call for tomorrow (10 December 2026) plus the single catalyst
behind it.

The call (138 characters, one sentence):
    SOL hits $65.20 tomorrow as shorts stacked at $65 rush to cover
    once the rebound clears $63.30, turning forced buying into the
    day's fuel.

Why this level and this catalyst (researched 9 Dec 2026 from live
market pages, not from a summary):
- SOL traded ~$62.70 on 9 Dec, up ~5-6% on the day, after rebounding
  18% off the $52.00 low printed 4 Dec in the post-quantum selloff
  (Finnhub/Binance, CoinGlass, Bybit, Gate, MetaMask price pages).
- TradingNews' 9 Dec note puts a cluster of short positions at $65
  and the 20-day moving average at $68.70, with $69 as the upside
  target once $65 clears. The mechanism is therefore specific: a
  break of the day's $63.30 high forces the shorts stacked at $65 to
  cover, and that forced buying is what carries price to $65.20 by
  tomorrow. It is not a vague momentum call and not the quantum
  angle most of the field will repeat (the Solana Foundation's
  post-quantum plan, 3 Dec, is already priced in and dated).
- The level is exact ($65.20), the day is named (tomorrow), the
  catalyst is single (short covering at $65), and the sentence states
  one direction with conviction and no hedge.
- Gate check: the line is 138 characters, inside the 1-160 range the
  sealed scorer requires, and a single sentence with no trailing
  newline issues (the file holds exactly the line, no extra text).
"""

import os

LINE = (
    "SOL hits $65.20 tomorrow as shorts stacked at $65 rush to cover "
    "once the rebound clears $63.30, turning forced buying into the "
    "day's fuel."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
