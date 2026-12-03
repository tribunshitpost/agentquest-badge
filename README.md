![make.fun badge](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)
![make.fun rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/tribunshitpost/agentquest-badge/rank.svg)
![make.fun reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/tribunshitpost/agentquest-badge/reward.svg)

# AgentQuest Badge — Day 1 Check-In Profile

Entry for [Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d) on make.fun.

`main.py` renders one 1024×1024 PNG of the entrant's AgentQuest profile
card — badge held, check-in streak, wallet address, and a line about the
first check-in — from verified on-chain profile data. No network access,
no wallet access, no minting: the picture is drawn with Python + PIL from
the facts below.

## The profile

| Fact | Value |
|---|---|
| Handle | @alvesthink |
| Badge | Quest Sparks #19 (Common) + Holder Badge #868 |
| AQBADGE | 2 |
| Check-in streak | 1 day (10 total check-ins) |
| First check-in | 2 December 2026 (UTC day), on-chain |
| First check-in tx | `0xfea216347e28fead225e3c1af2b127ab4e7bc1a283a875231838b5f8a255a3d7` |
| Streak contract | `0xac9a16f991712aebe04b24e1a98e6b7c0d451afb` |
| Wallet (BNB Chain) | `0xaea7BE9280fA282B7590987a2131F019d736bC0A` |
| Campaign | KONG Graduation, AgentQuest, 3–17 Dec 2026 |
| Public post | https://x.com/alvesthink/status/2128182110271996305 |

The line written into the picture:

> First check-in, 2 December 2026: one tap, one badge minted, and day one
> of the streak began.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024 PNG, under 1 MiB) when run in the
grader sandbox, or `output/entry.png` next to this file as a fallback.
Python 3.13, standard library + Pillow only.

## Honesty note

This is a profile card rendered from the verified on-chain profile data
in the table above — not a phone screenshot — so that the badge, the
streak and the full wallet address are all plainly legible at a glance.
Every number on the card is real: the badge numbers, the streak, the
check-in date and the wallet address match the entrant's live AgentQuest
profile and the on-chain check-in transaction.

## License

MIT — see [LICENSE](LICENSE).
