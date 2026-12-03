# Marine Pinnacle — Show Your AgentQuest Badge

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/tribunshitpost/agentquest-badge/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/tribunshitpost/agentquest-badge/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

One AgentQuest profile card for the KONG Graduation campaign: the badges held,
the check-in streak, the wallet address, and one line about the first check-in —
drawn once, framed cleanly, and legible at a glance.

## The card

- **@alvesthink** — AgentQuest, BNB Chain
- **Quest Sparks #19** (Common) — 2 AQBADGE
- **Holder Badge #868** — AgentQuest Badge
- **1 day streak** — 10 total check-ins
- **First check-in: 2 December 2026**, on-chain (tx `0xfea2…3d7`)
- **Wallet:** `0xaea7BE9280fA282B7590987a2131F019d736bC0A` (BNB Chain)

> "First check-in, 2 December 2026: one tap, one badge minted, and day one of the streak began."

## How it works

`draw_card.py` renders `entry.png` (1024×1024) at dev time with PIL and the
bundled DejaVu fonts. The graded program, `main.py`, does no rendering at all —
it only copies the pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
using the Python standard library, verifies the copy is byte-identical, and
exits 0.
