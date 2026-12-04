# CR-566 matrix probe, r1

Head: 42f623d179e81c420f6033a8c3732e9824d03e40
Base: 7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4
Committed, not pushed (as the prompt states; no forge read). No `verdict`, no gate, no PR description check.
Every claim below was judged at 42f623d1.

## How it was run

- `<wt>` is the CR's worktree `chantier.worktrees/batch-33-CR-566`, `<chantier>` is `uv run --no-sync --project <wt> chantier`.
- Source: `git rev-parse HEAD` in `<wt>` -> 42f623d1..., `git status --porcelain` -> 0 lines (before and after the tests);
  `uv run --no-sync --project <wt> python -c "import chantier; print(chantier.__file__)"` -> `<wt>\skills\chantier\scripts\cli\src\chantier\__init__.py`.
- Cells: `python evidence/matrix-probe.py <wt> <scratch>/m566 <cells>`. Each cell is a throwaway git repository under `work/scratch/m566/` with its own `.agents/changes`, driven by the real commands (`file`, `open`, `seat take`, `foreman set`, `foreman transcript`, `status`, `next`, `watch`). Made-up session ids by environment; `CHANTIER_CONFIG_HOME`, `HOME`, `USERPROFILE` throwaway; every inherited `CHANTIER*`, `T3CODE*`, `CLAUDE*`, `COPILOT*` variable removed. The real planning surface's batch, seat and board were not touched. The throwaway repositories are removed.
- The printed lines read `uvx --from "<wt>" ...` (plugin mode: the scratch project is not chantier). None of those printed commands was run; every watcher below ran as `<chantier> watch ...`.
- Full outputs: `evidence/matrix-cells-1-6.log`, `evidence/matrix-cell-7.log`, `evidence/matrix-cell-8.log`.
- Below, `P` stands for `uvx --from "<wt>" chantier --skill "<wt>/skills/chantier"`, `<uuid>` = `5f0c2d4e-1111-2222-3333-444455556666`, `<hex>` = `0123456789abcdef0123456789abcdef`.

## Cells 1 to 6: `foreman transcript` and that session's line

The seat is another session's (the Chief of Staff's) in cells 1 to 6c. Each cell ran `<chantier> foreman transcript <given> --epoch 1 --batch batch-01` twice (both exit 0), read `batch.json`, then ran `<chantier> status --batch batch-01` and a real `<chantier> watch --after 0` with no board.

| Cell | Host, own id, given | Output and record (`foreman_transcript`, `foreman_transcripts`, claim) | `status` last line |
| --- | --- | --- | --- |
| 1 | t3code, `mcp:<uuid>`, `<uuid>` | `transcript mcp:<uuid>`; all three `mcp:<uuid>`, one entry after the repeat | `watch: not running: for the Foreman, start in the background: P watch --after 1` |
| 2 | t3code, `mcp:launch:<hex>`, `<hex>` | `transcript mcp:launch:<hex>`; all three whole | same Foreman line |
| 3a | t3code, `mcp:<uuid>`, whole | as given | same Foreman line |
| 3b | t3code, `mcp:launch:<hex>`, whole | as given | same Foreman line |
| 3c | t3code, `thread:delegated-task:command%3Amcp%3A<uuid>`, whole | as given | same Foreman line |
| 4 | claude, `<uuid>`, `<uuid>` | as given | `... for the Foreman ...: P watch --after 1 --stream` |
| 5 | copilot, `<uuid>`, `<uuid>` | as given | Foreman line, plain (no `--stream`) |

- Cells 1 to 5, the real watcher (exit 1): `watch: no surface server runs for <repo>, and the Foreman's watcher starts none; ended: ...`. So the CLI runs it as the Foreman's watcher; it did not end on the seat, and `server.json` did not appear. PASS (1, 2, 3, 4, 5).

| Cell 6 | Record | `status` line (seat another's) |
| --- | --- | --- |
| 6a no host, no session id | `<uuid>` as given, exit 0 twice | `watch: not running: for the Chief of Staff, start in the background: P watch --after 1; after the user's no, at each user message: P watch --once --after 1` |
| 6b claude, no session id | as given, exit 0 twice | same, with `--stream` |
| 6c t3code, no session id | as given, exit 0 twice | same, plain |
| 6d no seat recorded, no host / claude with no id (`status`) | - | the plain Chief of Staff line (plain / `--stream`), no `take the seat first` |

This is the table's "no session key" row. Their real `watch` ends with `watch: this run has no session key ... no board started`. PASS (6).

## Cell 7: the area 2 table

`<chantier> status --batch batch-01` and `<chantier> next`, session `s-me` (claude), both exit 0 in every row.

| Row | State, how made | Line (`status` and `next` alike) | |
| --- | --- | --- | --- |
| server client | `CHANTIER_VIA_SERVER=1`; seat another's, then no seat | none (0 lines) | PASS |
| watcher lock held | real watcher running against a scratch board (below) | none from `status`, `next`, `seat get` | PASS |
| Foreman | claude `s-fore` claimed; seat another's, `{not json`, absent | `watch: not running: for the Foreman, start in the background: P watch --after 1 --stream` | PASS |
| no session key | claude with no id, and no host at all; seat another's | plain Chief of Staff line | PASS |
| cannot be read | bytes `{not json`; `{"session": ["x"]}`; `{"session": "s", "transcript": 5}`; `[1, 2]`; non UTF-8; empty file | `... the seat cannot be told (seat.json cannot be read): repair or take it first (`help seat`), another session's only on the user's word, then start in the background: ...`; no `seat take` in it | PASS |
| no seat | no `seat.json` | `watch: not running: for the Chief of Staff, take the seat first (P seat take <session id>), then start in the background: P watch --after 1 --stream; after the user's no, at each user message: P watch --once --after 1` | PASS |
| seat with no transcript | `seat take s-nosid` from claude with no session id (records `"transcript": null`) | `... the seat cannot be told (no session transcript recorded): ...`; no `seat take` | PASS |
| seat held | `seat take s-me --over s-nosid` | plain Chief of Staff line; `seat take` and `seat get` end with it too | PASS |
| another's seat | `seat take s-other --over s-me` | none (0 lines), `seat get` too | PASS |

Also: `<chantier> open <folder> --default-branch main` over a `{not json` seat.json exits 0 and ends with the "cannot be told (seat.json cannot be read)" line.

## Cell 8: finding 8 end to end

`evidence/matrix-cell-8.log`, claude `s-me`, no seat before `open`.

1. `<chantier> open <folder> --default-branch main`, exit 0, last line:
   `watch: not running: for the Chief of Staff, take the seat first (P seat take <session id>), then start in the background: P watch --after 1 --stream; after the user's no, at each user message: P watch --once --after 1`
   ` seat take <session id>)` at index 228, ` watch --after ` at 447. PASS.
2. The watch command before the take (real): exit 1, `watch: no seat for c8, so no board started; ended ...` (finding 8's end, still the watcher's rule, unchanged by design).
3. `<chantier> seat take s-me`: ends with the plain Chief of Staff line.
4. `<chantier> serve --port 0 --stop-idle --ui none` (mine, PID 30904, 127.0.0.1:60765), then `<chantier> watch --after 1 --stream`: still running, `.git/chantier/watch-c8/s-me.lock` present, output `watch: c8 from cursor 1 for project, session:s-me` / `board: watches the planning files`. No `NO_SEAT`. The board was started by hand, not by this watcher (the head's test covers the spawn with a fake board). PASS.
5. Stop: `seat take s-else --over s-me` -> the watcher ended by itself, exit 0, `watch: the seat of c8 is another session's now; ended`. `POST /api/v1/call/server.stop` (key `<key>`) -> 200; board process exit 0; no `server` entry left. Afterwards: no matching process, PID 30904 gone, no listener on 60765.

## Before and after: the head's tests

Before: `git archive 7831e885` into `work/scratch/m566/base`, the head's `skills/chantier/scripts/cli/tests` over it, `PYTHONPATH=<base>/skills/chantier/scripts/cli/src` (`chantier.__file__` printed under `m566\base`), then
`python -m pytest -q -p no:cacheprovider --rootdir . -c pyproject.toml test_watcher_line_seat.py test_watcher_autostart.py test_eval_audit_readers.py -n auto`
-> `14 failed, 77 passed` (`evidence/before-base-7831e885.log`):

- `test_watcher_line_seat.py`, 10: `test_the_line_by_the_seat` [bad-json, wrong-types, read-error, no-seat, seat-with-no-transcript, seat-with-an-empty-transcript, another-s-seat]; `test_open_with_no_seat_names_the_seat_first_and_that_watcher_then_starts`; `test_foreman_transcript_records_the_session_s_own_id_whole` [case0 `mcp:<uuid>`, case1 `mcp:launch:<hex>`].
- `test_eval_audit_readers.py`, 2: the claim call typed with the bare `<uuid>` and the bare `<hex>`.
- `test_watcher_autostart.py`, 2 (existing test, adjusted): [status-paused-other, status-paused-none].

After, in `<wt>` at the head, the same three files: `91 passed` (`evidence/after-head-42f623d1.log`).
`test_watch_foreman.py test_rail_refusals.py test_forge_hub.py test_brief_bytes.py test_card_homes.py test_card_names.py test_help_topics.py test_reload_rules.py`: `200 passed` (`evidence/pinned-and-card-tests-42f623d1.log`).

## Area 3 cards, read at the head

`git diff 7831e885 42f623d1 -- AGENTS.md skills/chief-of-staff skills/chantier/references`.

- "take the seat first" has its action: `skills/chief-of-staff/SKILL.md` ("take it, then start the watcher"), `topics/watcher.md` ("run its `seat take` with your session id, then start its watch command"), `topics/foreman-start.md` step 5, `topics/watcher-lines.md`. PASS.
- "the seat cannot be told" has its action: `SKILL.md` ("repair or take it first, another session's only on the user's word"), `topics/watcher.md` (same, plus a file that cannot be read is repaired before any take). PASS.
- The reload rule is in `SKILL.md` ("At a reload, either one is only reported (the free or untold seat): nothing taken or started") and `topics/reload.md` ("is only reported ... no seat taken, no watcher started. A reload of the session that holds the seat starts its watcher."). PASS.
- `references/foreman.md`, "Heartbeat and watcher": only the `for the Foreman` command. `references/hosts/*.json` and the Griller's card are not in the diff. PASS.

## Notes, not failures

- `topics/direct-mode-switch.md` step 7 still says to start the printed command as is, with no word on the two seat forms. The specification does not list it; `SKILL.md`'s rule covers a line "in any output".
- Not proved: that a real T3 Code Foreman keeps its watcher running (the specification says so too). Cells 1 to 5 ran the Foreman's watcher with no board.
- Not run here: `just check`, `just eval-dry-run`, the `scenario` gate, and the changed `scenario/` check.

VERIFIED
