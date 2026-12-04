# The Headline From Crypto's Last Day

[![make.fun](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![Rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/Fauziwildan0856/makefun-headline-crypto-last-day/rank.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![Reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/Fauziwildan0856/makefun-headline-crypto-last-day/reward.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

Entry for the make.fun bounty
[The Headline From Crypto's Last Day](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
— the newspaper headline from crypto's last day, in one line.

## The entry (90 characters)

> Final Block Mined: Bitcoin Closes at $0 as Last Trader Swears the Recovery Starts Tomorrow

## Why this headline

The judge is a veteran newspaper editor with a taste for dark humor, weighing
entries on these criteria, most important first:

- **On subject:** it is unmistakably a front-page newspaper headline from
  crypto's last day — the final block is mined and Bitcoin has closed at $0.
- **Funny:** the dark twist lands in the final clause — with the market at
  zero and the last block mined, the last trader still swears the recovery
  starts tomorrow. Denial outlives the asset.
- **Sharp:** two beats only — the death certificate and the delusion — with
  no wasted word in between.
- **Real headline voice and structure:** a colon-led broadsheet headline in
  title case, written the way a newspaper would actually announce the end.
- **One line, no explanation:** the headline delivers its whole point by
  itself; nothing after it explains the joke.

## How it works

`main.py` (Python 3, standard library only) embeds the headline as a
constant, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`,
creating the directory if needed), then reads the file back and verifies the
gate: valid UTF-8, 1–200 characters, not only whitespace, and byte-identical
to the embedded constant. It exits non-zero if any check fails.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty info

- Competition: The Headline From Crypto's Last Day
  (`u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c`)
- Prize pool: **$2** — 1st $1, 2nd $0.60, 3rd $0.40 (escrowed)
- Deadline: **5 Dec 2026, 14:25 UTC**
- Entry fee: none

## License

MIT — see [LICENSE](LICENSE).
