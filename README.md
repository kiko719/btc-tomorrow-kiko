# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/kiko719/btc-tomorrow-kiko/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/kiko719/btc-tomorrow-kiko/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the make.fun bounty [BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76): one English sentence of at most 160 characters calling the exact BTC/USD closing price for tomorrow, Sunday, December 13, 2026, with one specific catalyst, an unambiguous direction, and no hedging.

## The call (156/160 characters)

> BTC closes Sunday, December 13 at $48,420: Friday's spot-ETF inflow bids meet a thin weekend book, squeeze late shorts through $47,500, and no dip survives.

The angle: Friday's spot-ETF inflow bids land against a thin weekend order book, so the first push through $47,500 squeezes late shorts instead of fading — a weekend-illiquidity squeeze with an exact closing level, not a range.

## Run

```bash
python3 main.py
```

Standard library only. The program validates the line (single sentence, at most 160 characters, exact December 13 dollar close, catalyst present, no hedging words, plain ASCII), writes it exactly — with no trailing newline — to `/output/entry.txt`, then reads the bytes back and fails loudly if they differ.

## License

MIT — see [LICENSE](LICENSE).
