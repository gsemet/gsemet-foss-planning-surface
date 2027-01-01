# Waking agents and delivering messages: cookout against chantier

Read 2027-01-02. cookout 276391cb (0.32.0); chantier 81857c81 (0.21.0). Code read on both sides; cookout not run; no pipe written to.

Paths: `cli/` = cookout `app/modules/cli/lib/server/`; `ch/` = chantier `skills/chantier/scripts/cli/src/chantier/`.

## Measures made for this comparison

Source: local Claude Code transcripts of the steering sessions of two projects, 2026-12-08 to 2027-01-01, on T3 Code, Windows. 14 sessions that armed a watcher through Monitor at least 5 times. Forked copies of a transcript were reduced to the longest of each family, repeated turns counted once. Price: the table of `ch/costs/transcripts.py`. Scripts: `s1/` beside this file (w5 messages, w6 costs, w7 re-arm delay).

"Idle" = the turn called no tool that writes or messages (a rule on tool names, so an upper bound: a turn that reads and rightly does nothing counts as idle).

| Turn started by | Turns | USD | Idle turns | Idle USD |
|---|---|---|---|---|
| Monitor expiry (30 min cap) | 1,445 | 82.8 | 820 | 36.1 |
| Scheduled task (heartbeat or watcher check) | 1,300 | 69.1 | 1,023 | 45.9 |
| Watcher block (a real event) | 709 | 40.4 | 414 | 10.5 |
| Other host notices | 1,258 | 42.6 | 1,062 | 21.4 |
| All turns of these sessions | | 552.8 | | |

- 999 of 1,300 scheduled turns came less than 30 minutes after an expiry turn of the same session: two 30-minute clocks run side by side.
- Re-arm after an expiry: median about 2 to 4 seconds; 17 delays above 15 minutes, causes not examined.
- Messages (`msg@1`) whose recipient's transcript is in the set: 62 that wake. All 62 were seen: 61 within about a minute, one (`blocked`, CR-634, seq 430) after 13 minutes, read by `inbox` after a T3 server restart had taken the Board down. Of the notes, 2 were never found in the recipient's transcript.

## cookout

- Outside runner, one live connection per agent; reconnects, then catches up from the unread inbox (`cli/wake-queue.ts` `catchUp`).
- Waiting mentions batched into one run (`cli/wake-waiting.ts:184`), two runs at most (`:9`), then undelivered; `redeliver` forgets the count.
- Live delivery: one JSON line to the session's socket (`cli/claude-code-inbox.ts:60`), counted as delivered only once the agent acked (`cli/live-delivery.ts:34`), polled every 5 s for 10 minutes.
- Refused: second try at 60 s (`cli/second-try.ts:11`), stop, resume, else fresh session (`cli/session-recovery.ts`), owner told once per streak.
- Event log and `runner status`.
- Its Monitor guide has the same 30-minute expiry and re-arm as chantier: no gain there.
- Windows: the inbound-settings warning reads /proc and knows managed settings only for macOS and Linux (`cli/claude-code-inbound.ts:44`, `:90`). `runner install` refuses native Windows.

## chantier

- Watcher quiet period, one block per burst (`ch/forge/times.py` QUIET_S; `ch/forge/watch.py` `_wake`), only chosen kinds wake (`ch/commands/msg.py:27`).
- `delivered` = the watcher's lock is held and a Board runs (`ch/commands/msg.py:63`); it says so in its docstring. The sender is told `not delivered` and exits non-zero otherwise.
- A net asks the forge for merges the journal missed (`ch/forge/watch_net.py`).
- `watch: not running` prints the journal's last seq as the start cursor (`ch/forge/autostart.py:219`), so lines written while no watcher ran are not told by the new watcher. Covered elsewhere: merges (net, `status`), arrivals (`arrival_mark.py`), messages (`inbox`). Not seen covered by that line's watcher: `checks-red@1`, `pr-conflicting@1`, `wait-cleared@1`. No loss measured.
- A late heartbeat is shown on the Board's page (`clients/web/js/model/semantics.js:260`) but is no event of the surface watch (`ch/board/surface_events.py:22`).

## Candidates

1. T3 Code heartbeat from 30m to 55m (`config/chantier.defaults.yml:139`), as on Claude Code (`:33`). Not a cookout feature: found by asking what its out-of-session runner saves. About half of the idle scheduled turns, so about $20 of $553 (4 %), an estimate. CR-560 took it from 15 to 30; t3-watcher-Q7 chose 30 for the watcher's own task. The project can already set it.
2. Socket delivery: upper bound the idle expiry turns, $36 of $553 (6.5 %). Blocks: private host format, held by default in sessions that bypass permissions, unknown under T3 Code, CONSTITUTION "messages no agent", nothing for Copilot.
3. Start cursor of `watch: not running`: resume from the last told cursor. Evidence is the code path only.
4. Late heartbeat as a surface event: extends night-watch-independent (P3). Evidence: batch-17, 04:20 to 07:41, nothing lost.

Rejected: background command in place of Monitor (up to 2 h instead of 30 min): saves about three quarters of expiries, pays one more call at each of 709 blocks; the owner chose Monitor on 2026-12-01 to avoid exactly that restart.

## Not verified

The pipe under T3 Code; Copilot; macOS and Linux; Claude Code desktop's figures; whether 55 minutes on T3 Code delays any recovery.
