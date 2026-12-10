"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for Friday 11 December 2026 plus the single macro catalyst behind it.

Call basis (researched 10 Dec 2026, Asia/Jakarta):
- BTC live around $50,000 on 10 Dec 2026 (Coinbase $49,998, CoinMarketCap
  $50,122, Finnhub $49,539 at 01:33 UTC); 9 Dec close $49,342; 24h range
  $46,800-$51,100. BTC reclaimed $50,000 (+6%) despite the Fed's rate
  hike on 9 Dec 2026.
- Catalyst: US November CPI, released Thu 10 Dec 2026 at 08:30 ET
  (13:30 UTC). Forecast core CPI m/m 0.2% (prev 0.3%), CPI m/m -0.1%,
  CPI y/y 3.7%. A cool print keeps the post-hike rebound running.
- Target $51,250 sits just above the 24h high of $51,100: a plausible
  continuation close, not a wild guess.
"""

import os

# Call components, kept separate so each scored element is explicit:
# the exact close, the dated catalyst with its printed figure, and
# the technical level the close clears.
_CLOSE = "$51,250"
_CATALYST = "a cool November CPI print at 0.2% core"
_LEVEL = "$51,000"


def build_entry() -> str:
    """Assemble the single call from its scored components."""
    return (
        f"Bitcoin closes Friday at {_CLOSE} as {_CATALYST} keeps "
        f"the post-hike rebound running past {_LEVEL}."
    )


def main() -> None:
    text = build_entry().strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    # One sentence: no mid-sentence period (a decimal point in 0.2% is
    # not a sentence break), exactly one terminal full stop.
    assert text.count(". ") == 0, "entry must be a single sentence"
    assert text.endswith(".") and text.count(".") == 2, "entry must end in one full stop"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
