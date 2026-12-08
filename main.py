"""Daily Solana research formula — writes the entry text to /output/entry.txt."""

import os

TEXT = (
    "SOL DAILY LOOP, 06:00 UTC cron. 1) PULL Birdeye (SOL+top-20 price/vol), "
    "Helius (txs, holder deltas), DexScreener (new pairs), Santiment (social vol), "
    "Jupiter (slippage). 2) SCORE Python/pandas 0-10: 24h %chg, vol z vs 30d, "
    "holder velocity, dev-sell flags; <7 or (z<2, no holder spike) = noise, dropped. "
    "3) GPT-4o-mini briefs top-5 scorers only. 4) ALERT Telegram digest 06:15 UTC; "
    "instant iff SOL +/-5%/1h or new-pair liq >$500k; dedupe (token,signal,day), "
    "6h cooldown, quiet 00-06 UTC. 5) OPS: 60/min+10rps, backoff, 15m cache; "
    "missing feed->last-good + WARN; 3 retries, dead-letter; $2/day cap."
)


def _resolve_out_dir():
    """Pick the output dir: env override, else /output, else ./out fallback."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        return out
    except OSError:
        fallback = "./out"
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    out = _resolve_out_dir()
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
