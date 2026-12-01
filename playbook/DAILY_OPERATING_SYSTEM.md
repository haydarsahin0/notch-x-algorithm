# Daily 25-Minute X Operating System

Consistency beats viral luck. This 25-minute daily loop grows `@haydarvibe`, builds a real network of future-breakout builders, and drives organic users & holders to NOTCH (`$NTCH`) at **$0/month**.

---

## Daily 25-Minute Checklist

| Block | Time | Action | Tool |
|---|---:|---|---|
| **1. Scout 5 Builders** | 5 min | Pull 5 active `5–100 ★` builders (`< 1,000 ★` max repo) with public X handles | `python3 scripts/scout_x_builders.py --limit 5` |
| **2. 70/30 Human Replies** | 12 min | Follow the 5 scouted builders + reply genuinely to 5–7 small/mid devs (no pitch on 70%) + 2–3 hot Base threads | `python3 scripts/x_hot_radar.py` |
| **3. Publish 1 Main Post** | 5 min | Post today's Build-in-Public log OR 3 Quiet Repos Spotlight (zero link in main tweet, link in first reply) | `python3 scripts/voice_lint.py --file logs/day-XX.md` |
| **4. Conversation Check** | 3 min | Reply quickly to everyone who interacted with your posts; log winners into `logs/day-XX.md` | Manual on X |

---

## Weekly Content Cadence (Monday to Sunday)

- **Monday — Build-in-Public Engineering Log:** One real commit, bug fix, UI polish, or Solidity test shipped on NOTCH (with screenshot or 5s screen recording).
- **Tuesday — 3 Quiet Repos Under 100 Stars (Spotlight):** Tag 3 genuinely strong `5–100 ★` solo builders discovered via `scout_x_builders.py`. Praise their exact technical work; drop the NOTCH eligibility note cleanly in your first self-reply.
- **Wednesday — Open Question to Indie Devs:** Ask one relatable solo-builder question (*"What broke in production this week?"*, *"Drop your under 100 star repo, I am reading code tonight"*). Reply to every single response.
- **Thursday — Transparent On-Chain / Contract Proof:** Share one concrete verifiable fact (live BaseScan/Blockscout vault lock, `0%` tax proof, claim count, or `NotchFeeSplitter` `15%` burn update).
- **Friday — 3 Quiet Repos Under 100 Stars (Spotlight #2):** Second curated wave of overlooked builders in Base, Solidity, Rust, or AI agents.
- **Saturday — Casual Builder Reflection:** Short, honest note about shipping solo without VC funding or marketing spend.
- **Sunday — Weekly Scorecard:** Clean 4-line summary of the week (new builders met, repos spotlighted, commits shipped, on-chain claims/holders).

---

## Guardrails

1. **Never** run automated X bots, auto-DM tools, or copy-paste spam scripts. Every reply is sent manually by a human after reading the target tweet.
2. **Never** buy fake followers, fake likes, or fake DEX volume — both X and on-chain scanners penalize synthetic patterns permanently.
3. **Always** run `python3 scripts/voice_lint.py` on daily drafts before posting.
