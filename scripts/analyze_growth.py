#!/usr/bin/env python3
"""
NOTCH X Algorithm — Closed-Loop Experiment Analyzer

Reads `memory/experiments.json`, aggregates win/loss stats and metrics by
category, and prints an actionable data-driven strategy brief so every day's
X plan improves from real measured results instead of guesswork.
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
from typing import Any

DEFAULT_MEMORY_PATH = os.path.join(os.path.dirname(__file__), "..", "memory", "experiments.json")


def load_experiments(path: str = DEFAULT_MEMORY_PATH) -> list[dict[str, Any]]:
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("experiments.json must contain a JSON array")
    return data


def save_experiments(items: list[dict[str, Any]], path: str = DEFAULT_MEMORY_PATH) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)
        f.write("\n")


def summarize_by_category(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    stats: dict[str, dict[str, Any]] = {}
    for item in items:
        cat = item.get("category", "uncategorized")
        s = stats.setdefault(
            cat,
            {
                "total": 0,
                "wins": 0,
                "losses": 0,
                "mixed": 0,
                "pending": 0,
                "impressions": 0,
                "likes": 0,
                "retweets": 0,
                "replies": 0,
                "follows": 0,
                "profile_clicks": 0,
                "claims": 0,
            },
        )
        s["total"] += 1
        outcome = item.get("outcome", "pending")
        if outcome == "win":
            s["wins"] += 1
        elif outcome == "loss":
            s["losses"] += 1
        elif outcome == "mixed":
            s["mixed"] += 1
        else:
            s["pending"] += 1

        m = item.get("metrics") or {}
        for k in ("impressions", "likes", "retweets", "replies", "follows", "profile_clicks", "claims"):
            s[k] += int(m.get(k, 0) or 0)
    return stats


def recommend_adjustments(stats: dict[str, dict[str, Any]]) -> list[str]:
    recs: list[str] = []
    for cat, s in sorted(stats.items()):
        decided = s["wins"] + s["losses"] + s["mixed"]
        if decided == 0:
            recs.append(f"[WAIT] '{cat}': {s['pending']} pending experiment(s) — record metrics before scaling.")
            continue
        win_rate = s["wins"] / decided
        er = ((s["likes"] + s["retweets"] + s["replies"]) / s["impressions"] * 100) if s["impressions"] > 0 else 0.0
        if s["losses"] > 0 and s["wins"] == 0:
            recs.append(f"[KILL] '{cat}': 0/{decided} wins — stop spending time here unless redesigned.")
        elif win_rate >= 0.6:
            recs.append(
                f"[SCALE] '{cat}': {s['wins']}/{decided} wins (ER={er:.1f}%, likes={s['likes']}, rt={s['retweets']}, claims={s['claims']}) — double down."
            )
        else:
            recs.append(
                f"[ITERATE] '{cat}': {s['wins']}/{decided} wins — refine hook or targeting and re-test."
            )
    return recs


def render_report(items: list[dict[str, Any]]) -> str:
    stats = summarize_by_category(items)
    recs = recommend_adjustments(stats)
    counts = collections.Counter(i.get("outcome", "pending") for i in items)

    lines = [
        "=== NOTCH X Growth Feedback Loop Report ===",
        f"Total logged moves: {len(items)} (win={counts['win']}, mixed={counts['mixed']}, loss={counts['loss']}, pending={counts['pending']})",
        "",
        "By Tactic Category:",
    ]
    for cat, s in sorted(stats.items()):
        er = ((s["likes"] + s["retweets"] + s["replies"]) / s["impressions"] * 100) if s["impressions"] > 0 else 0.0
        lines.append(
            f"  - {cat:22s} | runs={s['total']} (W:{s['wins']} M:{s['mixed']} L:{s['losses']} P:{s['pending']})"
            f" | imp={s['impressions']} like={s['likes']} rt={s['retweets']} rep={s['replies']} clm={s['claims']} | ER={er:.1f}%"
        )
    lines.append("")
    lines.append("Data-Driven Strategy Adjustments:")
    for r in recs:
        lines.append(f"  {r}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze logged X growth experiments and output strategic adjustments.")
    parser.add_argument("--memory", default=DEFAULT_MEMORY_PATH, help="Path to experiments.json")
    parser.add_argument("--add", action="store_true", help="Append a new experiment entry")
    parser.add_argument("--channel", default="x_public")
    parser.add_argument("--category", default="spotlight_under_100")
    parser.add_argument("--summary", default="")
    parser.add_argument("--outcome", choices=["win", "mixed", "loss", "pending"], default="pending")
    parser.add_argument("--lesson", default="")
    parser.add_argument("--rule-change", default="")
    parser.add_argument("--impressions", type=int, default=0)
    parser.add_argument("--replies", type=int, default=0)
    parser.add_argument("--follows", type=int, default=0)
    parser.add_argument("--profile-clicks", type=int, default=0)
    parser.add_argument("--claims", type=int, default=0)
    args = parser.parse_args()

    items = load_experiments(args.memory)
    if args.add:
        if not args.summary:
            parser.error("--summary is required when using --add")
        next_num = len(items) + 1
        items.append(
            {
                "id": f"exp-{next_num:03d}",
                "date": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
                "channel": args.channel,
                "category": args.category,
                "summary": args.summary,
                "metrics": {
                    "impressions": args.impressions,
                    "replies": args.replies,
                    "follows": args.follows,
                    "profile_clicks": args.profile_clicks,
                    "claims": args.claims,
                },
                "outcome": args.outcome,
                "lesson": args.lesson,
                "rule_change": args.rule_change,
            }
        )
        save_experiments(items, args.memory)

    print(render_report(items))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
