#!/usr/bin/env python3
"""Bitcoin Price Call entry: one number, one case.

Writes a single 280-character-max forecast for BTC/USD at
21:00 WIB (14:00 UTC) on 5 December 2026 to /output/entry.txt.

Deterministic, standard library only, no network access and no
reads outside this repository.
"""

import os

# The forecast: a relief-bounce call after the crash from $60k.
FORECAST = (
    "BTC at 21:00 WIB 5 Dec: $53,400. "
    "Extreme 4h RSI oversold levels after crashing from $60k to $51.2k "
    "trigger a short-covering relief bounce. "
    "Invalidated if sustained selling breaks $51,000 support."
)


def main():
    text = FORECAST
    # Gate: the entry must be 1-280 characters and not blank.
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
