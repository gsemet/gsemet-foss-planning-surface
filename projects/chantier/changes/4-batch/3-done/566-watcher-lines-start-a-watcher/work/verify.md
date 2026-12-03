# CR-566 verification at the pushed head

Head: 708831c198a33eb5e3a266f5f2530aefd2427c9f
Base: 4e5c55ffeb7202136933147a34b50a6f94ca02ee (main)
PR: https://github.com/gsemet/chantier/pull/562

Previous judgment: `verifier/matrix-r1.md` (VERIFIED at 42f623d). The move is a clean rebase (`git range-diff 7831e885..42f623d 9eabadb9..ef8263c1` -> `1: 42f623d1 = 1: ef8263c1`), but the new base changed things the proofs run (`pyproject.toml`, `scripts/hatch_build.py`, `scenario/`, test helpers, host rows). So every claim below was judged again at ef8263c1. None is carried.

## The move ef8263c..708831c

Description pass only: no test, scenario or gate run. `git rev-parse 'ef8263c1^{tree}' 'HEAD^{tree}'` -> `3fe26187...` twice; `git range-diff ef8263c1^..ef8263c1 HEAD^..HEAD` -> `1: ef8263c1 = 1: 708831c1`; `git status --porcelain` -> 0 lines. So claims 1-6 are carried. The full record of the pass at ef8263c is `verifier/verify-ef8263c.md`.

## How it was run (at ef8263c1)

- `<wt>` is the CR's worktree, `E` is `verifier/evidence/`. `git rev-parse HEAD` in `<wt>` -> ef8263c1..., `git status --porcelain` -> 0 lines before and after.
- `uv run --no-sync --project <wt> python -c "import chantier; print(chantier.__file__)"` -> `<wt>\skills\chantier\scripts\cli\src\chantier\__init__.py`.
- Throwaway git repositories under `work/scratch/v566b/` (removed), made-up session ids, `HOME`, `USERPROFILE` and `CHANTIER_CONFIG_HOME` throwaway, inherited `CHANTIER*`, `T3CODE*`, `CLAUDE*`, `COPILOT*` variables removed. The real batch, seat and board were not touched.
- No `uvx` build was run. The live flows use scratch repositories whose plugin manifest is named `chantier` (dev mode), so the printed commands, run verbatim, and the board the watcher starts run `<wt>`'s code (`server.json` source: `<wt>/skills/chantier/scripts/cli/src/chantier`). In the table cells the printed lines read `uvx --from "<wt>"`; those printed commands were not run.
- No scenario and no `chantier gate` run. CI not read (the Driver's).

## Claim 1: the line per row of area 2's table (Evidence 1) - PASS at ef8263c1 (carried from ef8263c: clean rebase, same tree at 708831c)

Command: `python E/matrix-probe.py <wt> <scratch> 1 2 3 4 5 6 7`; output `E/cells-1-7-ef8263c1.log`. `status --batch batch-01` and `next`, session `s-me`.

| Row | Output |
| --- | --- |
| server client (`CHANTIER_VIA_SERVER=1`), seat another's, then none | 0 `watch: not running` lines |
| watcher lock held (real watcher, Claim 2) | `status`, `next`, `seat get`: 0 lines |
| Foreman; seat another's, `{not json`, absent | `watch: not running: for the Foreman, start in the background: ... watch --after 1 --stream` |
| no session key (no id; no host), seat another's | plain Chief of Staff line |
| cannot be read: `{not json`, session a list, transcript a number, top level a list, not UTF-8, empty file | exit 0; `... the seat cannot be told (seat.json cannot be read): repair or take it first (`help seat`), another session's only on the user's word, then start in the background: ...`; holds `seat take`: False |
| no seat | `... take the seat first (... seat take <session id>), then start in the background: ...` |
| seat with no transcript | `... the seat cannot be told (no session transcript recorded): ...`; no `seat take` |
| seat held | plain Chief of Staff line |
| another's seat | 0 lines (`status`, `next`, `seat get`) |

`open` over a `{not json` seat.json: exit 0, last line is the "cannot be told" line. The `read error` row (an `OSError` from the read) is the test case `read-error` (Claim 5), passed.

## Claim 2: finding 8 followed to the end (Evidence 2) - PASS at ef8263c1 (carried from ef8263c: clean rebase, same tree at 708831c)

Command: `python E/live-probe-ef8263c1.py <wt> <scratch> 8`; output `E/live-finding-8-ef8263c1.log`.

- `open` with no seat, last line: `watch: not running: for the Chief of Staff, take the seat first (<cli> seat take <session id>), then start in the background: <cli> watch --after 1 --stream; ...` (`seat take` at index 160, `watch --after` at 311).
- Control, that watch command before the take: exit 1, `watch: no seat for f8, so no board started; ended ...`; no server entry.
- `seat take s-me`, then the same watch command: `watch: f8 from cursor 1 for project, session:s-me; started the board (PID 30084)` / `board: watches the planning files`; still running 25 s later, lock `watch-f8/s-me.lock`; output holds `no seat`: False. The watcher started the board itself (no fake).
- It ended only when another session took the seat (`the seat of f8 is another session's now; ended`).

## Claim 3: finding 7 followed to the end (Evidence 3) - PASS at ef8263c1 (carried from ef8263c: clean rebase, same tree at 708831c)

Command: `python E/live-probe-ef8263c1.py <wt> <scratch> 7a 7b`; output `E/live-finding-7-ef8263c1.log`. The Chief of Staff's thread holds the seat and its watcher, started by the printed command, started the board. 7a: Foreman `mcp:<uuid>`, `CHANTIER_HOST=t3code`. 7b: `mcp:launch:<hex>`, `CHANTIER_HOST` not set.

Same result for both:
- Before the claim: the Foreman's session has no line; the watch command run anyway ends `the seat of f7a is another session's now; ended` (finding 7's symptom).
- `foreman transcript <bare id> --epoch 1` -> `transcript mcp:<uuid>` (7b `mcp:launch:<hex>`); `foreman_transcript`, `foreman_transcripts`, `foreman_claims` hold the whole id; repeat with the bare id exit 0; `s-unrelated` exit 3, `already run by transcript mcp:...; stop now`.
- `status` last line: `watch: not running: for the Foreman, start in the background: <cli> watch --after 1`.
- That command: lock held, still running after 35 s with the seat another's, no `another session's` in its output; the Chief of Staff's `status` says `foreman watch: running`.
- After the Chief of Staff's seat moved, the board stopped (its seat left) and the Foreman's watcher then ended with `no surface server runs ... the Foreman's watcher starts none`, not on the seat.

Other cells (`E/cells-1-7-ef8263c1.log`): whole `mcp:`, `mcp:launch:` and delegated-task ids recorded as given; Claude and Copilot ids as given (`--stream` on Claude only); no host / no session id: recorded as given, exit 0 twice. A record already holding the bare id, repeated: the test `test_a_record_that_holds_the_bare_id_is_left_as_it_is` (Claim 5), passed.

Steering switch (area 1): `python E/direct-switch-ef8263c1.py <wt> <scratch>`; `E/direct-switch-ef8263c1.log`: the Chief of Staff `mcp:<uuid>` claims with `<uuid>` -> `transcript mcp:<uuid>`, `steering direct: ...`, record `steering=direct`, `foreman_transcript='mcp:<uuid>'`.

## Claim 4: the audit's claim match (Evidence 4) - PASS at ef8263c1 (carried from ef8263c: clean rebase, same tree at 708831c)

Command: `pytest test_eval_audit_readers.py -k claim_call -v` (in `E/tests-head-ef8263c1.log`): 6 passed: `mcp:<uuid>` with `<uuid>` and with the whole id found; `mcp:launch:<hex>` with `<hex>` and whole found; `s-unrelated` against `mcp:<uuid>` and against `<uuid>` not found. The test imports the checkout's `evals/kit/audit.py`. `git diff 9eabadb9 ef8263c1 -- evals/kit/audit.py` changes `claim_call` only.

## Claim 5: tests (Evidence 5) - PASS at ef8263c1 (carried from ef8263c: clean rebase, same tree at 708831c)

`E/tests-head-ef8263c1.log`:
- `test_watcher_line_seat.py test_watcher_autostart.py test_eval_audit_readers.py -n auto` -> `91 passed`.
- `test_watch_foreman.py test_rail_refusals.py test_forge_hub.py` and the five card tests -> `200 passed`.

Before (`E/tests-before-base-9eabadb9.log`): the head's tests over `git archive 9eabadb9`, `PYTHONPATH` on its source (`chantier.__file__` printed under it) -> `14 failed, 77 passed` (10 in `test_watcher_line_seat.py`, 2 audit cases, 2 `status-paused` cases).

`git diff 9eabadb9 ef8263c1 -- .../test_watcher_autostart.py`: records a seat where the case needs one, and expects `take the seat first` where none is recorded; nothing else.

## Claim 6: the area 3 cards at the head (Evidence 6) - PASS at ef8263c1 (carried from ef8263c: clean rebase, same tree at 708831c)

`git show ef8263c1:<card>`:
- `skills/chief-of-staff/SKILL.md`: "A line that says to take the seat first: take it, then start the watcher. A line that says the seat cannot be told: repair or take it first, another session's only on the user's word. At a reload, either one is only reported (the free or untold seat): nothing taken or started. A line `for the Foreman` is only a Foreman's."
- `topics/reload.md`: "A `watch: not running` line that says to take the seat first, or that the seat cannot be told, is only reported ... no seat taken, no watcher started. A reload of the session that holds the seat starts its watcher."
- `topics/watcher.md`: both forms have their action, and the reload exception.
- `topics/watcher-lines.md`, `topics/foreman-start.md` step 5, `references/foreman.md` "Heartbeat and watcher": as the specification's area 3 says (`git diff 9eabadb9 ef8263c1 -- skills/chantier/references`).
- Not in the diff: `references/hosts/*.json`, the Griller's card, `hub/watch.py`, `watch_seat.py`, `watch_reads.py`, `watch_lines.py`.

## Claim 7: the PR description as posted - PASS at 708831c1

Command: `pull_request_read` gsemet/chantier#562, `include: body, checks`; headSha 708831c198a33eb5e3a266f5f2530aefd2427c9f, base `main`, behindBy 0.
- The posted body reads the same as `work/pr-body.md`. Sections, fold, tables, code block and mermaid source well formed (rendering on the forge not viewed); no image; no `STALE` or `UNVERIFIED` mark; role names outside Internal references are product terms of the change.
- `git diff --stat origin/main...HEAD` (18 files) and the source, card and scenario diff agree with Deliverables, Changes and Impacts; the two printed line forms match `hub/autostart.py` (`TAKE_SEAT_FIRST`, `SEAT_UNTOLD`).
- New Known gaps bullet (Windows scenario): `work/coder/direct.log` (106/106) and `surface.log` (395/395) are `--unit` runs; `work/gates/` holds no full Windows scenario; CI `just scenario (ubuntu-latest)` success; the Windows run as the stack top's is `AGENTS.md`'s stack rule and the steering note (CR-569).
- Test plan SHAs: all `708831c`, each carried one with its source SHA; valid after the clean rebase above. Gate figures: `work/gates/check-ef8263c.log` (3702 passed, 39 skipped), `dry-ef8263c.log` (34 of 34). Review: `r1 approved at 7831e885, committed as 42f623d`.
- Verified box: claims 1-6 carried, this claim judged at 708831c.
- CI box: `checks` -> passed 5, pending 0, failed none: `just check` (ubuntu, macos, windows), `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)`.
- Known gaps' other bullets: as checked at ef8263c (carried from ef8263c: same tree).

## For the Driver (not failures)

- The PR is still a draft on the forge at the time of this read.
- The notes of the pass at ef8263c are in `verifier/verify-ef8263c.md`; its note about the restack onto `main` is done.
- Not proved: that a real T3 Code Foreman keeps its watcher running (the specification says so).

VERIFIED
