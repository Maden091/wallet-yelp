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
