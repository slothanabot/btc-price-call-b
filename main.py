#!/usr/bin/env python3
"""Bitcoin Price Call entry: one number, one case.

Writes a single 280-character-max forecast for BTC/USD at
21:00 WIB (14:00 UTC) on 5 December 2026 to /output/entry.txt.

The call behind the number: BTC has just fallen hard, from around
$60k down to $51.2k. A drop that sharp usually leaves the 4-hour RSI
deeply oversold, and when shorts pile in on the way down, even a
pause in selling can force them to buy back — a short-covering relief
bounce. So the forecast looks for a modest recovery to $53,400 by
the 21:00 WIB snapshot, not a return to $60k. The case is falsifiable:
if sellers keep pushing and $51,000 support breaks on a sustained
basis, the bounce thesis is wrong and the call is invalidated.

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

MAX_ENTRY_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry fits the competition's format rules.

    Returns the text unchanged when it is a non-blank string of
    1-280 characters; raises AssertionError otherwise.
    """
    assert isinstance(text, str), "entry must be a string"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, (
        "entry must be 1-%d characters" % MAX_ENTRY_CHARS
    )
    return text


def write_entry(text):
    """Write the validated entry text to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    text = validate_entry(FORECAST)
    write_entry(text)


if __name__ == "__main__":
    main()
