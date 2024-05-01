#!/usr/bin/env python3
"""Bitcoin profitability watchdog with Napalm Death alert trigger."""

import argparse
import json
import urllib.request

PRICE_ENDPOINT = "https://api.coinbase.com/v2/prices/BTC-USD/spot"


def fetch_btc_usd() -> float:
    req = urllib.request.Request(PRICE_ENDPOINT, headers={"User-Agent": "anton-btc-watchdog"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return float(payload["data"]["amount"])


def trigger_you_suffer(price: float, threshold: float) -> None:
    print(f"[ALERT] BTC=${price:,.2f} < breakeven=${threshold:,.2f}")
    print("[AUDIO] ♪ YOU SUFFER — BUT WHY? ♪ (1.316s)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--breakeven", type=float, default=50000.0)
    parser.add_argument("--once", action="store_true")
    args = parser.parse_args()

    price = fetch_btc_usd()
    if price < args.breakeven:
        trigger_you_suffer(price, args.breakeven)
    else:
        print(f"[OK] BTC=${price:,.2f} — Anton remains profitable.")


if __name__ == "__main__":
    main()
