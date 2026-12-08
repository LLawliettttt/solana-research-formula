# SLN-CLAP-v1 — The Daily Solana Research Formula

Entry for make.fun bounty "The Daily Solana Research Formula"
(slug `u-cukimbekk-the-daily-solana-research-formula-6210d10f`).

## Concept

Solana Cross-Layer Alpha Pipeline (SLN-CLAP-v1): triangular validation —
whale accumulation (Cielo) + DEX flow (Helius RPC / Birdeye) + social
sentiment (LunarCrush + GPT-4o-mini) — combined into one composite score
`S = 0.4*SmartMoney + 0.3*VolumeSpike + 0.3*Sentiment`, alerting only
when `S >= 7.5` with all numeric thresholds met.

Daily loop (UTC): 07:00 ingest & filter, 07:15 on-chain confirmation,
07:30 sentiment check, 07:45 scoring, 08:00 alert + cleanup.

## Run

```sh
python3 main.py
```

Requires Python 3.11, standard library only — no dependencies to install.
Writes the formula as a single text (1–600 UTF-8 characters) to
`/output/entry.txt` and prints the character count. Exits non-zero if
the text ever falls outside the 1–600 character limit.
