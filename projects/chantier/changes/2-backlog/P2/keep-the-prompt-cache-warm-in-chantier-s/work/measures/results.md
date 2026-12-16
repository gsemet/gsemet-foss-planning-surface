# Prompt cache campaign, 2026-12-14 and 2026-12-15

Host: T3 Code on Windows, Claude Code 2.1.346/2.1.347, Antigravity (gemini-4-carbon).
Every wait is a simulated command of controlled length. Figures are read from the session
transcripts (Claude) and the conversation stores (Antigravity). USD are at API list price.

## Cache lifetime (Claude)

| Session | Default write | Measured |
|---|---|---|
| Native subagent (chantier workers) | 5 min | warm after 291 s, cold after 311 s (headless); cold after 384 s (T3) |
| Delegated T3 session (Drivers) | 1 h | warm after 376 s |
| Subagent with 1 h TTL (project setting) | 1 h | warm after 361 s, 31 min 22 s, 58 min 21 s; own content expired at 65 min 19 s |

Each cache hit restarts the timer. At 65 min the subagent still read 21,319 tokens of shared
prefix and rewrote 58,227.

## Ways to set a subagent's TTL to 1 h

| Way | Works | Evidence |
|---|---|---|
| Setting `subagentPromptCacheTtl: "1h"` | yes (T3) | resumes above |
| Env `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL=1h` | yes (headless) | warm after 361 s |
| Project agent frontmatter `experimental.cacheTtl: 1h` | yes (T3, fresh session) | warm after 361 s |
| Plugin agent frontmatter (same key) | yes (headless, `--plugin-dir`) | 1 h write; control agent without the key writes 5 min |

Plugin agent frontmatter was not tried inside T3, nor with a resume after a wait.
Per the docs (not tested): `FORCE_PROMPT_CACHING_5M`, env and setting override frontmatter,
and 1 h is ignored while the account uses usage credits.

## Keeping a 5-minute cache warm across a long command

Method: run the command in the background, wait for it in foreground slices of 255 s.

A wait of one 590 s block: cold (rewrite of 43,197 tokens).
A simulated 15-minute build, sliced, in T3: no miss on either model.

| Model | Read at the end | Cost of the 4 wake-ups | Cost of one rewrite after expiry |
|---|---|---|---|
| sonnet-5-5 | 80,615 tokens | about $0.04 | about $0.20 |
| opus-5-5 | 80,720 tokens | about $0.08 | about $0.40 |

Break-even: about 19 wake-ups, so about 80 minutes of waiting, for both models. Above that,
letting the cache expire is cheaper.

## Replay of 10 days of real chantier transcripts (`replay-10d.txt`)

Total $1,699. 517 shell waits above 255 s: median 399 s, p90 603 s, max 5,179 s, one above
50 min. 377 of the 439 cache misses follow a foreground shell command.

| Strategy | Effect on the total |
|---|---|
| Slice long shell waits | -$78 (-4.6 %): coder -10.1 %, verifier -7.0 % |
| 1 h TTL on every 5 min session | +$128 (dearer: every write costs more) |

The replay is a model: it assumes every long shell wait can be backgrounded and sliced.

## Antigravity

| Idle gap before resume | Cached tokens on resume |
|---|---|
| 130 s | 32,082 (89 %) |
| 357 s | warm (90 %) |
| 12 min | 32,090 (89 %) |
| 31 min | 33,133 (89 %) |
| 62 min | 32,086 (89 %) |

One trial each. One miss was seen 5 s after a warm request: the implicit cache is best effort.
No TTL, explicit cache or keep-alive setting was found (CLI reference, ACP flags, frontmatter).

Waiting costs requests: its command tool blocks at most 10 s, then the agent polls on its own.
A simulated 15-minute build took 190 requests (489k fresh and 13.1M cached input tokens),
about $4.75, against about $0.15 to rewrite an expired context once. Not tried: whether an
instruction (one long timer, no status check) reduces the polling.

## When does a background command wake the model?

Test (T3, native Sonnet subagent): a 60 s background job, then a 150 s foreground wait. The
job ended at 63 s and its notification reached the session at once, but the model made no
request until the foreground call returned at 155 s. A background command therefore does not
wake a model that is inside a foreground command. A wait that ends when the job ends
(`waitfor.py`) does: the last slice of the 15-minute build lasted 130 s, not 257 s.
Not tried: a subagent that ends its turn and leaves the command running.

## A command that slices itself (`bench/slicerun.py`)

The worker is only told to run the check. The command starts the job, waits at most 100 s (the
Bash tool's default limit is 2 minutes), then prints "still running, run the same command
again". Neither model was told about slicing.

| Model | Calls | Cache read on the last request | Cost of the 8 wake-ups | Cost of one rewrite |
|---|---|---|---|---|
| sonnet-5-5 | 10 | 81,291 tokens | about $0.08 | about $0.19 |
| opus-5-5 | 10 | 81,509 tokens | about $0.17 | about $0.38 |

Both followed the printed instruction every time; no request missed the cache.
Replay with 105 s slices: net saving $55 (3.1 %), against $78 (4.5 %) with 255 s slices.

## Not tried

- Copilot; Linux and macOS.
- Compaction settings (documentation only).
- A joint replay with `verify-once` and `lighter-context`: the three gains overlap (a lighter
  context lowers the cost of each miss and of each wake-up; fewer passes means fewer waits),
  so they must not be added.
- Real builds (excluded by the user).

## Spend

About $15 for the Claude side over both days, this Griller session included; Antigravity runs
about $14 at list price, mostly the two polling tests. The user's weekly Claude limit was
reached on 2026-12-14 during the first run; the campaign was under 1 % of the week's spend
seen in the local transcripts.

## Scripts (`bench/`)

`job.py`, `waitfor.py`, `wait.py`: simulated commands. `bench.py`: headless comparison.
`report.py`, `native.py`, `ag.py` (with `pb.py`): per-request cache figures.
`replay.py`, `replay_run.py`: the replay.
