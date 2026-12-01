<div align="center">

# NOTCH X Algorithm (`@haydarvibe`)

**Open-source, zero-cost X growth system, indie GitHub builder scout (`5–100 ★`), and anti-AI-slop voice engine for [NOTCH (`$NTCH`)](https://notchprotocol.org) on Base.**

**English** · [Türkçe](README.tr.md)

[![Growth Engine CI](https://github.com/haydarsahin0/notch-x-algorithm/actions/workflows/ci.yml/badge.svg)](https://github.com/haydarsahin0/notch-x-algorithm/actions/workflows/ci.yml)
[![Voice Lint: Zero AI Slop](https://img.shields.io/badge/Voice%20Lint-Zero%20AI%20Slop-265941?style=flat-square)](scripts/voice_lint.py)
[![NOTCH Protocol](https://api.notchprotocol.org/badge/haydarsahin0/notch.svg?theme=dark&v=2)](https://notchprotocol.org/#passport)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-0052FF?style=flat-square)](scripts/)
[![Cost: $0](https://img.shields.io/badge/API%20Cost-%240%2Fmo-265941?style=flat-square)](playbook/DAILY_OPERATING_SYSTEM.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-B3261E?style=flat-square)](LICENSE)

[**notchprotocol.org**](https://notchprotocol.org) · [**Core Contracts Repo**](https://github.com/haydarsahin0/notch) · [**@haydarvibe on X**](https://x.com/haydarvibe) · [**Day 1 Execution Log**](logs/day-01.md)

</div>

---

## Why This Repo Exists

Most early Web3 and solo builder accounts fail on X for the same reason: they broadcast generic hype (*"LFG! Revolutionary protocol! Buy now!"*) from a zero-follower account into a noisy timeline.

**`notch-x-algorithm`** documents and automates the exact opposite playbook — inspired by `Build. Test. Inspect. Share.` builder discipline:

- **Scout, don't spam:** Discover genuine, active `5–100 ★` solo developers (`< 1,000 ★` max repo) on GitHub who publicly list their X handle and are shipping high-upside tools before anyone notices them.
- **70/30 Friendship Rule:** 70% of daily replies carry zero product pitch and zero links — just real technical observations on another builder's code. 30% naturally spotlight builders or open the door to NOTCH when relevant.
- **Zero-Link Main Posts:** Keep external links out of main posts so X does not throttle reach; drop links cleanly in the first self-reply.
- **Anti-AI-Slop Enforcement:** Every draft is checked by [`scripts/voice_lint.py`](scripts/voice_lint.py) against AI buzzwords, hype emojis, em-dash giveaways, and link-throttling mistakes.
- **$0 Operating Cost:** Runs entirely on public `gh api` queries and native X Advanced Search (`within_time:1h`, `min_faves`, `-filter:retweets`). Zero paid X API subscriptions.

---

## Growth Flywheel Architecture

```mermaid
flowchart LR
    SCOUT["scripts/scout_x_builders.py\nGitHub 5–100★ Active Devs\n+ Public X Handles"] -->|"Daily 5 Builders"| ENGAGE["70/30 Human Replies\n+ Weekly 3 Quiet Repos Spotlight\n(Zero AI Slop)"]
    RADAR["scripts/x_hot_radar.py\nLast 1h Base & Indie Dev\nLive X Search Queries"] --> ENGAGE
    LINT["scripts/voice_lint.py\nAnti-AI-Slop & Reach Linter"] --> ENGAGE

    ENGAGE -->|"Organic Profile Clicks"| PROFILE["@haydarvibe Profile\nClean Bio + Pinned Flowchart\n+ Build-in-Public Logs"]
    PROFILE -->|"Try & Verify"| CLAIM["notchprotocol.org/#passport\nGitHub OAuth 1-Time Claim\n(1 ★ = 1 $NTCH on Base)"]
    CLAIM -->|"README SVG Badge\n+ Onchain Holders"| FLYWHEEL["Organic Base Discovery\nReal Builders -> Real Holders"]
    FLYWHEEL -.->|"More Social Proof"| PROFILE
```

---

## Repository Structure

| Path | Purpose |
|---|---|
| [`playbook/VOICE_AND_ALGORITHM.md`](playbook/VOICE_AND_ALGORITHM.md) | Complete `@haydarvibe` tone guide, anti-AI-slop rules, X algorithm mechanics, and profile conversion blueprint |
| [`playbook/DAILY_OPERATING_SYSTEM.md`](playbook/DAILY_OPERATING_SYSTEM.md) | 25-minute daily routine + Monday-to-Sunday content & builder outreach cadence |
| [`scripts/scout_x_builders.py`](scripts/scout_x_builders.py) | 0-cost GitHub → X scout finding active `5–100 ★` solo builders (`< 1,000 ★` max repo) with public X handles |
| [`scripts/x_hot_radar.py`](scripts/x_hot_radar.py) | 0-cost live X Advanced Search URL builder (`within_time:1h` / `3h`) for hot Base & indie dev conversations |
| [`scripts/voice_lint.py`](scripts/voice_lint.py) | CLI linter that flags AI buzzwords, em-dashes, emoji spam, >280 char drafts, and main-post links |
| [`scripts/analyze_growth.py`](scripts/analyze_growth.py) | Closed-loop analyzer that scores past moves and outputs `[SCALE]` / `[ITERATE]` / `[KILL]` strategy updates |
| [`memory/`](memory/) | Empirical memory ([`experiments.json`](memory/experiments.json) + [`LEARNINGS.md`](memory/LEARNINGS.md)) tracking every move & rule update |
| [`logs/`](logs/) | Chronological daily execution logs starting with [`logs/day-01.md`](logs/day-01.md) |
| [`tests/`](tests/) | Unit tests verified automatically on every push via GitHub Actions CI |

---

## Quick Start (Zero Cost)

```bash
# 1. Scout 5 fresh, NOTCH-eligible (5–100★) developers who list their X handle on GitHub
python3 scripts/scout_x_builders.py --limit 5

# 2. Open live last-1-hour hot Base & indie developer searches on X
python3 scripts/x_hot_radar.py

# 3. Check a tweet or daily log file for AI-slop clichés, dashes, or reach-killing main-post links
python3 scripts/voice_lint.py --text "Spent 2 hours fixing iPad header overflow today. Shipped it, moving on."
python3 scripts/voice_lint.py --file logs/day-01.md

# 4. Run the closed-loop growth analyzer to see which tactics win or lose
python3 scripts/analyze_growth.py

# 5. Run unit tests
python3 -m unittest discover -s tests -v
```

---

## Roadmap

- [x] `@haydarvibe` X Algorithm & Anti-AI-Slop Voice Playbook (`playbook/VOICE_AND_ALGORITHM.md`)
- [x] 25-Minute Daily Operating System (`playbook/DAILY_OPERATING_SYSTEM.md`)
- [x] 0-Cost GitHub → X Indie Builder Scout (`scripts/scout_x_builders.py`)
- [x] Anti-AI-Slop Tweet Linter + GitHub Actions CI (`scripts/voice_lint.py`)
- [x] Day 1 Execution Log with 5 verified active builders (`logs/day-01.md`)
- [ ] Complete first 14 consecutive daily logs & measure profile clicks → GitHub OAuth claims on Base
- [ ] First 50 spotlighted indie builders carrying live NOTCH SVG badges in their READMEs
