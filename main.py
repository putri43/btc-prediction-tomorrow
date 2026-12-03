#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow - writes the forecast to entry.txt."""
import os

ENTRY = "Bitcoin closes 6 Dec at $50,450. It broke its ten-day $59,300-$61,200 range today, falling to a $51,289 low and now $53,400 - a $5,900 break. Violent breaks extend about half again: $53,400 - $2,950 = $50,450, just above $50,000 support. Wrong if BTC reclaims $59,300."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
