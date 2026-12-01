#!/usr/bin/env python3
"""
NOTCH X Algorithm — Anti-AI-Slop & Reach Linter

Checks tweet and reply drafts against @haydarvibe's human voice rules:
1. Zero AI-slop / crypto-shill buzzwords
2. Zero em-dashes or en-dashes (classic LLM tells)
3. No excessive emoji spam
4. Character limit check (<= 280 chars for standard posts)
5. No external https:// URLs in `tweet:main` blocks (X throttles main-post links;
   put links cleanly in the first `tweet:reply` instead!)
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass

BANNED_PHRASES = [
    "revolutionary",
    "game-changer",
    "game changer",
    "delve",
    "unleash",
    "paradigm shift",
    "next-gen",
    "next gen",
    "excited to announce",
    "thrilled to share",
    "thrilled to announce",
    "hidden gem",
    "to the moon",
    "wagmi",
    "lfg",
    "100x",
    "1000x",
    "tapestry",
    "synergy",
    "seamlessly",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F6FF"
    "\U0001F900-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]"
)

URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)
FENCE_RE = re.compile(r"```tweet:(main|reply)\n([\s\S]*?)```", re.MULTILINE)


@dataclass
class LintResult:
    kind: str
    text: str
    errors: list[str]


def lint_draft(text: str, kind: str = "main", max_chars: int = 420) -> LintResult:
    clean = text.strip()
    lower = clean.lower()
    errors: list[str] = []

    if not clean:
        errors.append("Empty draft.")
        return LintResult(kind=kind, text=clean, errors=errors)

    if len(clean) > max_chars:
        errors.append(f"Too long: {len(clean)} chars (max {max_chars}).")

    for phrase in BANNED_PHRASES:
        if re.search(r"\b" + re.escape(phrase) + r"\b", lower):
            errors.append(f"AI/hype cliché detected: '{phrase}'.")

    if "—" in clean or "–" in clean:
        errors.append("Em-dash or en-dash detected (replace with comma or period for natural tone).")

    emojis = EMOJI_RE.findall(clean)
    if len(emojis) > 1:
        errors.append(f"Too many emojis ({len(emojis)}). Keep <= 1 for authentic builder tone.")

    if kind == "main" and URL_RE.search(clean):
        errors.append("External URL in main tweet throttles X reach; move link to first reply.")

    return LintResult(kind=kind, text=clean, errors=errors)


def lint_markdown_file(path: str, max_chars: int = 420) -> list[LintResult]:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    results: list[LintResult] = []
    for match in FENCE_RE.finditer(content):
        kind = match.group(1)
        body = match.group(2)
        results.append(lint_draft(body, kind=kind, max_chars=max_chars))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint tweet/reply drafts for @haydarvibe voice rules.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Single tweet or reply string to lint")
    group.add_argument("--file", help="Markdown log file containing ```tweet:main / ```tweet:reply blocks")
    parser.add_argument("--kind", choices=["main", "reply"], default="main", help="Draft type for --text")
    parser.add_argument("--max-chars", type=int, default=420, help="Max character length (default: 420 for X Premium)")
    args = parser.parse_args()

    results = (
        [lint_draft(args.text, kind=args.kind, max_chars=args.max_chars)]
        if args.text is not None
        else lint_markdown_file(args.file, max_chars=args.max_chars)
    )

    if not results:
        print("No ```tweet:main or ```tweet:reply blocks found.", file=sys.stderr)
        return 1

    failed = 0
    for idx, res in enumerate(results, 1):
        preview = res.text.splitlines()[0][:64]
        if res.errors:
            failed += 1
            print(f"[FAIL] #{idx} ({res.kind}, {len(res.text)} chars): {preview}")
            for err in res.errors:
                print(f"       - {err}")
        else:
            print(f"[PASS] #{idx} ({res.kind}, {len(res.text)} chars): {preview}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
