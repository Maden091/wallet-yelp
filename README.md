# Wallet Yelp Review

[![make.fun bounty](https://img.shields.io/badge/make.fun-wallet--yelp-orange)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

Entry for the [make.fun "Your Wallet's One-Line Yelp Review of Your
Spending" bounty](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd):
one line of review, judged head-to-head.

> ★☆☆☆☆ Great ambience, terrible management — he panic-sells me at 3 a.m., then buys the same coin back at breakfast.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/output.txt
```

`main.py` is standard library only, deterministic, and makes no network
requests. It writes the line to `$MAKEFUN_OUTPUT_DIR/output.txt`
(mode 0644), prints the same line to stdout, and exits 0.
