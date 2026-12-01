#!/usr/bin/env python3
"""
NOTCH X Algorithm — 0-Cost GitHub -> X Indie Builder Scout

Finds active, original (non-fork) GitHub repositories in the NOTCH sweet spot
(5..100 stars, maintainer's largest repo < 1,000 stars) whose authors publicly
list their X/Twitter handle on GitHub.

Zero paid APIs — uses authenticated `gh api` CLI only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import urllib.parse
from typing import Any

DEFAULT_TOPICS = ["base", "solidity", "ai-agent", "developer-tools", "rust", "cli"]


def gh_api(endpoint: str) -> Any:
    out = subprocess.check_output(["gh", "api", endpoint], text=True, stderr=subprocess.DEVNULL)
    return json.loads(out)


def scout_builders(
    topics: list[str],
    min_stars: int = 8,
    max_stars: int = 95,
    max_author_stars: int = 999,
    days_active: int = 60,
    limit: int = 5,
) -> list[dict[str, Any]]:
    cutoff = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days_active)).strftime("%Y-%m-%d")
    found: list[dict[str, Any]] = []
    seen_owners: set[str] = set()

    for topic in topics:
        if len(found) >= limit:
            break
        q = f"topic:{topic} stars:{min_stars}..{max_stars} fork:false pushed:>{cutoff}"
        endpoint = f"search/repositories?q={urllib.parse.quote(q)}&sort=updated&per_page=15"
        try:
            items = gh_api(endpoint).get("items", [])
        except Exception:
            continue

        for repo in items:
            if len(found) >= limit:
                break
            owner_obj = repo.get("owner") or {}
            owner = owner_obj.get("login", "")
            if not owner or owner in seen_owners or owner_obj.get("type") != "User":
                continue
            seen_owners.add(owner)

            try:
                user = gh_api(f"users/{owner}")
            except Exception:
                continue

            tw = (user.get("twitter_username") or "").strip().lstrip("@")
            if not tw:
                continue

            try:
                user_repos = gh_api(f"users/{owner}/repos?per_page=30&sort=updated")
                max_s = max(
                    (int(x.get("stargazers_count", 0)) for x in user_repos if not x.get("fork")),
                    default=0,
                )
            except Exception:
                continue

            if max_s > max_author_stars:
                continue

            found.append(
                {
                    "twitter": f"@{tw}",
                    "x_url": f"https://x.com/{tw}",
                    "github": owner,
                    "repo": repo.get("full_name", ""),
                    "repo_url": repo.get("html_url", ""),
                    "stars": int(repo.get("stargazers_count", 0)),
                    "max_author_stars": max_s,
                    "language": repo.get("language") or "Other",
                    "description": (repo.get("description") or "").strip()[:160],
                    "bio": (user.get("bio") or "").strip().replace("\r", " ").replace("\n", " ")[:140],
                    "topic": topic,
                }
            )

    return found


def format_markdown(builders: list[dict[str, Any]]) -> str:
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    lines = [
        f"# Daily Scouted Indie Builders ({today})",
        "",
        "| X Handle | Repo | Stars | Lang | Summary |",
        "|---|---|---:|---|---|",
    ]
    for b in builders:
        desc = b["description"].replace("|", "/")
        lines.append(
            f"| [{b['twitter']}]({b['x_url']}) | [{b['repo']}]({b['repo_url']}) | {b['stars']} ★ | {b['language']} | {desc} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="0-cost GitHub -> X indie builder scout for NOTCH.")
    parser.add_argument("--limit", type=int, default=5, help="Number of builders to discover (default: 5)")
    parser.add_argument("--min-stars", type=int, default=8, help="Minimum repo stars (default: 8)")
    parser.add_argument("--max-stars", type=int, default=95, help="Maximum repo stars (default: 95)")
    parser.add_argument("--days", type=int, default=60, help="Must have pushed within N days (default: 60)")
    parser.add_argument(
        "--topics",
        default=",".join(DEFAULT_TOPICS),
        help="Comma-separated GitHub topics to search",
    )
    parser.add_argument("--save", action="store_true", help="Write report into gitignored out/ directory")
    parser.add_argument("--json", action="store_true", help="Output raw JSON to stdout")
    args = parser.parse_args()

    topics = [t.strip() for t in args.topics.split(",") if t.strip()]
    builders = scout_builders(
        topics=topics,
        min_stars=args.min_stars,
        max_stars=args.max_stars,
        days_active=args.days,
        limit=args.limit,
    )

    if args.json:
        print(json.dumps(builders, indent=2, ensure_ascii=False))
    else:
        print(format_markdown(builders))

    if args.save:
        os.makedirs("out", exist_ok=True)
        stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
        md_path = os.path.join("out", f"scout-{stamp}.md")
        json_path = os.path.join("out", f"scout-{stamp}.json")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(format_markdown(builders))
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(builders, f, indent=2, ensure_ascii=False)
        print(f"Saved -> {md_path} and {json_path}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
