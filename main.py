#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes a single practical AI workflow formula for automating daily
Solana market research and alerting to /output/entry.txt.

Stdlib only, deterministic: the same text is written on every run.
The output directory defaults to /output (the grader's mount point);
set OUTPUT_DIR to override it for local runs.
"""

import os

FORMULA = (
    "SOLANA DAILY LOOP - 06:00 UTC cron on a $5 VPS. "
    "1) PULL: Birdeye price+volume, Helius tx counts and new mints, "
    "Solscan whale flows, LunarCrush sentiment. "
    "2) SCORE: GPT-5-mini rates each signal 0-10 vs its 30-day baseline; "
    "flag only |z|>2 moves or new-mint volume over $250k. "
    "3) DECIDE: 2+ flags = 5-line brief, 0 flags = one 'quiet day' line. "
    "4) ALERT: Telegram posts the brief; repeats muted 6h unless price "
    "moves 5% more. "
    "5) SURVIVE: Helius 429s back off 60s, retry x3, then page PagerDuty; "
    "missing feed = stale-data banner, never silent zero; runs logged "
    "to SQLite, cost capped $3/day."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
