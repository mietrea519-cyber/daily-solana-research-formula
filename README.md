# The Daily Solana Research Formula

A practical AI workflow formula that automates daily Solana market research and alerting: a five-step loop that pulls price, on-chain and sentiment data each morning, scores every signal against its 30-day baseline, decides when a brief is worth writing, routes alerts through Telegram with repeat suppression, and fails safely and loudly when a feed or API misbehaves. It is written as a short, dense, production-ready recipe — named sources, named tools, real thresholds — so a quantitative research desk could run it with minimal rework.

## How to run

```sh
python3 main.py
```

This writes the formula text to `/output/entry.txt` (set `OUTPUT_DIR` to write elsewhere for local runs). The program uses only the Python standard library and is deterministic: every run writes the same 588-character text.

## Entry format

The entry is a `program/v1` entry for the make.fun bounty [The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f). The program's entrypoint is `main.py` at the repository root, and its output is a single UTF-8 text of 1 to 600 characters in `/output/entry.txt`.

![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mietrea519-cyber/daily-solana-research-formula/rank.svg)
![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mietrea519-cyber/daily-solana-research-formula/reward.svg)

## License

MIT — see [LICENSE](LICENSE).
