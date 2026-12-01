#!/usr/bin/env python3
"""
NOTCH X Algorithm — 0-Cost Live X Hot Radar

Generates direct X Advanced Search URLs for high-engagement Base and indie
developer posts from the last 1–3 hours without paying for X's $200/mo API.
"""

from __future__ import annotations

import argparse
import datetime as dt
import urllib.parse

SEARCH_PRESETS = [
    (
        "Last 1h · Hot Base Threads (15+ likes)",
        '("on base" OR "base mainnet" OR "#BuildOnBase" OR "@base") min_faves:15 -filter:retweets within_time:1h',
    ),
    (
        "Last 3h · Base Builders & Onchain Devs (10+ likes)",
        '("building on base" OR "shipped on base" OR "onchainkit" OR "farcaster" base) min_faves:10 -filter:retweets within_time:3h',
    ),
    (
        "Last 3h · Small Indie Open-Source Devs (5–100 stars)",
        '("open source" OR "github" OR "shipped") ("side project" OR "stars" OR "indie") min_faves:10 -filter:retweets within_time:3h',
    ),
    (
        "Core Base Accounts (Jesse, Base, BuildOnBase, CoinbaseDev)",
        "(from:jessepollak OR from:base OR from:BuildOnBase OR from:CoinbaseDev) -filter:replies",
    ),
]


def build_url(query: str, live: bool = False) -> str:
    params = {"q": query, "src": "typed_query"}
    if live:
        params["f"] = "live"
    return "https://x.com/search?" + urllib.parse.urlencode(params)


def main() -> int:
    parser = argparse.ArgumentParser(description="0-cost X live search radar for Base and indie devs.")
    parser.add_argument("--quiet", action="store_true", help="Smoke test mode (validate URLs and exit 0)")
    args = parser.parse_args()

    urls = [(label, build_url(q, live=False), build_url(q, live=True)) for label, q in SEARCH_PRESETS]
    if args.quiet:
        assert all(top.startswith("https://x.com/search?") for _, top, _ in urls)
        print(f"OK: {len(urls)} X radar search presets validated.")
        return 0

    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    print(f"=== NOTCH X Hot Radar ({now}) · $0 Mode ===\n")
    for label, top_url, live_url in urls:
        print(f"- {label}")
        print(f"  Top   : {top_url}")
        print(f"  Latest: {live_url}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
