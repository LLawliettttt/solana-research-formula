#!/usr/bin/env python3
"""SLN-CLAP-v1 -- The Daily Solana Research Formula.

Writes the research formula as a single 1-600 character UTF-8 text to
/output/entry.txt. Standard library only; Python 3.11, no dependencies.
"""

import os
import sys

ENTRY = (
    "SLN-CLAP-v1: Solana research. "
    "07:00 UTC: Cielo whale buys, Birdeye liquidity <$100k. "
    "07:15: Helius RPC: DEX volume, buyers. "
    "07:30: LunarCrush velocity; GPT-4o-mini narrative 1-10. "
    "07:45: S=0.4*SmartMoney+0.3*VolumeSpike+0.3*Sentiment. "
    "Alert if S>=7.5: >=3 whales/4h, vol >=$500k/24h, pool >=$200k, "
    "sentiment +150%, narrative >=7. "
    "08:00: Telegram: [SLN-ALERT] Token: {symbol} | Score: {S} | "
    "Whales: {count} | Vol: ${vol}. "
    "SQLite: 12h/contract, max 3/24h, prune >7d. "
    "Backoff 2s/4s/8s; OpenAI cap $0.50/day, 50 calls; missing data=0, "
    "[WARN]; Helius down >15min: [FATAL], heartbeat, exit 1."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str | None:
    """Strip and validate the entry.

    Checks both the character count (1-600 characters) and the UTF-8
    byte length. Returns the stripped text on success, or None (after
    printing an [ERROR]) on failure.
    """
    text = text.strip()
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 600:
        print(f"[ERROR] entry is {len(text)} chars, must be 1-600",
              file=sys.stderr)
        return None
    if not 1 <= len(encoded) <= 600:
        print(f"[ERROR] entry is {len(encoded)} bytes, must be 1-600",
              file=sys.stderr)
        return None
    return text


def write_entry(text: str) -> int:
    """Write the validated entry to OUTPUT_PATH and report success."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[OK] wrote {len(text.encode('utf-8'))} chars to {OUTPUT_PATH}")
    return 0


def main() -> int:
    text = validate_entry(ENTRY)
    if text is None:
        return 1
    return write_entry(text)


if __name__ == "__main__":
    raise SystemExit(main())
