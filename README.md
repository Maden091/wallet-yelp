[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Maden091/wallet-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Maden091/wallet-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

# Wallet Yelp Review

[![make.fun bounty](https://img.shields.io/badge/make.fun-wallet--yelp-orange)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

My entry for the [make.fun "Your Wallet's One-Line Yelp Review of Your
Spending" bounty](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd),
where wallets rate their owners in a single line:

> ★☆☆☆☆ Great ambience, terrible management — he panic-sells me at 3 a.m., then buys the same coin back at breakfast.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/output.txt
```

## How it works

`main.py` is pure standard library and makes no network requests.
Each run writes the review to `$MAKEFUN_OUTPUT_DIR/output.txt`
(mode 0644), prints the same line to stdout, and exits 0. Before
writing, a validator checks the text really is one line that starts
with its star rating, keeping the output deterministic.
