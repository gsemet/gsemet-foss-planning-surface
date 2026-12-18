# Verify CR-642

Head: c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291

Judged at 08a70a2b117d74ea61fc68f837a46735d82549c8 (`git rev-parse HEAD` in the worktree; `gh pr view 667 --json headRefOid` gives the same). The earlier pass at 26320f6 is kept in verifier/verify-at-26320f6.md.
Between 26320f6 and 08a70a2: `git range-diff 4b4ddd2d..26320f6 f06566f..08a70a2` shows the CR's feature commit rebased onto CR-637's f06566f (context-only hunks changed, in docs/chantier-web.md and batch-graph.js), the size-figure and style commits equal (`=`), and one new commit 08a70a2 (tests only, 3 files, 6 lines: clocks moved to 2030-01-01).

## Claim 1: the surface cap by the real CLI, at 08a70a2
Scratch planning surface (git repo, project `demo` opened with `open`/`foreman set`/`take`, project `other` with a hand-made running batch; the board over it only for the planning sync, stopped below). Logs: verifier/cli-v5-a.log, -b, -c, -d (paths made generic).
- No limit (A): `take CR-101 --epoch 1` -> `took CR-101 (1 of 3 slots held), lease 1 ...`, no surface text; `status` has no surface line.
- Full (B, limit 2, demo 1 + other 1): `take CR-102` -> `error: no surface slot for CR-102: the surface runs 2 of its 2 workers (demo 1, other 1); wait for a hand-back, or the user raises surface.slots (chantier.yaml or the board's Configuration page)` (exit 2); `order qa --note ...` -> same with `a QA driver` (exit 2); `access claim CR-102` -> `claim: refused: no surface slot for CR-102: ...`; `status` -> `slots: 1 of 3 held; surface 2 of 2` then `slots held back: ...` (same sentence); `next --epoch 1` and plain `next` print that sentence and no take line.
- Above (C, limit 1): `take` and `order qa` -> `... the surface runs 2 workers, above its limit of 1 (demo 1, other 1); nothing is stopped: the load falls at each hand-back; wait, or the user raises surface.slots (...)`; `status`: `surface 2 of 1`.
- Reservation (D, limit 2): demo hands back CR-101 (`handback CR-101 blocked`): the file `chantier/surface-slots.json` holds one reservation for demo itself (the least served), no journal line anywhere; demo's `take CR-102` then uses it (`took CR-102 (1 of 3 slots held, surface 2 of 2)`).
- Reservation for another project (E, limit 3, demo holds 2, other 1 and the older batch): demo's `handback CR-102 blocked` -> reservation for `other` (CR-2, 3 minutes), and exactly one line in other's forge-journal.jsonl: `{"type":"surface-slot@1","source":"cli","audience":["project"],"project":"other","batch":"batch-other","cr":"CR-2","until":"...","from":"demo CR-102"}`; demo's journal has none; demo's `order qa` -> `no surface slot for a QA driver: the free surface slot is reserved for other until 13:29 (less served: 1 of 3 slots held, CR-2 ready); wait for it to take its CR or for the reservation to lapse, or the user raises surface.slots (...)`.
- Lapse (G): the reservation's `until` set to 09:00Z, `order qa` goes through (`order O-1: qa ...`), the file holds `"reservations": []`, other's journal still has 1 line: no new reservation, no line.
- Resume (not re-run here): `take --note "resume: ..."` and `take stack` unchecked: carried from 26320f6 (case B2 of the earlier pass), and covered by `test_every_kind_of_take_is_refused_alike_and_a_resume_is_not_checked` (passes below). My attempt at the resume here was refused by the held lease, not by the surface.

## Claim 2: configuration keys, at 08a70a2 (cli-v5-d.log)
- `surface:` in the surface's project file: `projects/demo/chantier.yaml:1: surface: set in the planning surface's root chantier.yaml (chantier.yaml), not in a project's`; same text for the code repository's file. Root checks: `"reservation" is a duration of 1 minute or more: ... found "0m"`; `"slots" is a whole number, 1 or more, found "0"`. `config/chantier.defaults.yml` line 219-220: `surface:` / `reservation: 3m`, no `slots`.
- The in-project plan refusal text and the board's `project.state`/`config.put` claims (claims 3 and 4 of the earlier pass): carried from 26320f6, the behaviour code is unchanged by the rebase (range-diff above); their tests pass below.

## Claim 3: the tests no longer read the wall clock, at 08a70a2
- `pytest tests/test_surface_slots.py tests/test_board_slot_series.py tests/test_watch_foreman.py tests/test_limits_surface.py tests/test_board_config_surface.py tests/test_help_topics.py` as the machine's clock stands (2026-12-16): `106 passed in 30.34s`.
- Same run with the wall clock of `chantier.core.clock` faked to 2031-06-01 (a pytest plugin, verifier/fakeclock.py; a sanity run printed `clock.now()` = 2031-06-01T12:00:00Z): `106 passed in 28.95s`.
- Hard-coded dates left in the round-5 files: `grep` shows only 2030-01-01 in test_surface_slots.py, test_watch_foreman.py (`until`), test_board_slot_series.py (line 279), and `2026-06-18` in the same file's helper `at()` (a fixed past stamp of hand-made events, with no clock read; the test passes with the clock faked).
- Card figures: `git diff f06566f 08a70a2 -- tests/test_help_topics.py`: TOPICS_TOTAL 370_500 -> 371_153, REFERENCES_TOTAL 701_500 -> 703_253.

## Gates and CI at 08a70a2
- Long gate `scenario`: log verifier-cited `gates/20261216-130834.log`, first line `gate CR-642 branch chantier/batch-36/cr-642-surface-slots-a-cap-on-drivers-across-a- head 08a70a2b117d74ea61fc68f837a46735d82549c8`; `$CHANTIER log CR-642`: `driver gate result=pass head=08a70a2b117d74ea61fc68f837a46735d82549c8 command=just scenario`; `$CHANTIER handoff CR-642`: `result: pass at 08a70a2b117d74ea61fc68f837a46735d82549c8` (Windows).
- `gh pr checks 667` (run 49788377608, PR head 08a70a2): just check ubuntu, macos 1/2 and 2/2, windows 1/2 and 2/2, eval-dry-run ubuntu and windows, scenario ubuntu: all `pass`.

## The PR description as posted, at 08a70a2 (claim): FAILS
`gh pr view 667 --json body` still names `26320f6` everywhere and was not updated for the head 08a70a2 (zero mentions of 08a70a2):
- Test plan: `[x] Local gates at 26320f6 ...: one failure, test_event_types`, `[x] Review: approved at 26320f6`, `[x] Verified at 26320f6`, `[ ] CI green at 26320f6: all jobs pass but just check (windows-latest, 1/2) ...` are stale: at the head all checks pass and the long gate passed at 08a70a2; the checked boxes' proof is for another SHA (head moved past a proof).
- Review box checked: `$CHANTIER log CR-642` has the approvals at 26320f66 (`r5 approved at 26320f6, committed as 41029608`) and no note of an approved pass, or a carried one, at 08a70a2 (the rebase moved the head after it).
- The screenshots are captioned `after at 26320f6`: fine as captured, but the size figures sentence says it is "measured on the merged cards"; true against f06566f.
- Everything else (Deliverables, Blast radius, decisions, gaps) matches the diff and claims above.
Wording: Test plan: "Local gates at `26320f6`: long gate `scenario` pass; `just check-changed` on the base branch: one failure, `test_event_types` (CRLF, the base's `.gitattributes` path)" -> "Local gates at `08a70a2`: long gate `scenario` pass"
Wording: Test plan: "Review: approved at `26320f6`" -> "Review: approved at `08a70a2` (to be noted by the Driver, then checked)"
Wording: Test plan: "Verified at `26320f6`" -> "Verified at `08a70a2`"
Wording: Test plan: "CI green at `26320f6`: all jobs pass but `just check (windows-latest, 1/2)`, red on a `.gitattributes` path the base left stale (`forge/schemas.json` CRLF)" -> "CI green at `08a70a2`: every job passes"

Cleanup: the scratch surface is removed; the board I started (PID 20900, port 61966) was stopped with `POST /api/v1/call/board.stop` (answered `stopping: true`), the board entry left `board.json`, the port is silent and the PID is gone. The Windows `tasklist` finds no such process.

## Re-check of the description at 08a70a2 (second pass)
Head: 08a70a2b117d74ea61fc68f837a46735d82549c8 (git rev-parse HEAD; `gh pr view 667` headRefOid the same)
- `gh pr view 667 --json body` re-read: Test plan names `08a70a2` for gates, Review, Verified and CI; no `26320f6`/`11ba166` left; no STALE mark; Deliverables, size figures (371,153 / 703,253, matches `git diff f06566f 08a70a2 -- tests/test_help_topics.py` above), Blast radius, decisions and gap match the diff and claims above; the screenshots are the earlier captures, the body says the rebase changed no screen.
- CI line: `gh pr checks 667` at 08a70a2 (run 49788377608): all 8 jobs pass, as the body says.
- Review box: `$CHANTIER log CR-642`: `2026-12-16T12:33:05Z driver note note=r5 approval at 26320f6 carried to 08a70a2: rebase onto CR-637 f06566f, range-diff shows same patches` -> carried note at this SHA exists.
- Verified box left unchecked until this verdict: correct.
- Wording: Test plan: "[ ] New or changed tests (they fail on the previous code)" -> checked, its proof is Claim 3 and the passing tests above (unchecked box whose proof is recorded).

VERIFIED

---
# Pass at c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291 (the head above; earlier sections are history at 08a70a2)

Head: c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291

Judged at c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291 (`git rev-parse HEAD` = PR 667 headRefOid). `git range-diff f06566f..08a70a2 d0979f6..c1e22ae`: 4 patches, all `=` (same patches rebased onto main d0979f6). Previous claims carried from 08a70a2 where not re-run, keeping that SHA.

## Claim A: the real flow, at c1e22ae (scratch planning surface, two projects `demo` (real `file`/`open`/`foreman set`/`take`) and `other` (hand-made running batch); worktree build; board over it only for the planning sync, stopped below)
- No limit (`surface.slots` not set): `take CR-101` -> `took CR-101 (1 of 4 slots held), lease 1 ...`; no surface text in `status`.
- Limit 2 in the root `chantier.yaml`, full (demo 1 + other 1): `take CR-102` -> `error: no surface slot for CR-102: the surface runs 2 of its 2 workers (demo 1, other 1); wait for a hand-back, or the user raises surface.slots (chantier.yaml or the board's Configuration page)` (exit 2); `order qa --note probe` -> same sentence with `a QA driver`; `access claim CR-102` -> `claim: refused: no surface slot for CR-102: ...`; `status` -> `slots: 1 of 4 held; surface 2 of 2` then `slots held back: ...` (same sentence); `next --epoch 1` prints that sentence.
- Limit 3, demo hands back CR-102 (`handback CR-102 blocked`) while demo is the least served: `surface-slots.json` holds one reservation for `demo`, no line in any journal (`grep -c surface-slot` demo journal 0).
- Entitled other project: other's slots set to 10 (1 of 10 least served), demo `handback CR-101 blocked`: reservation for `other` (CR-2, 3 min), exactly one line in other's journal `{"type":"surface-slot@1","source":"cli","audience":["project"],"project":"other","batch":"batch-other","cr":"CR-2","until":"...","from":"demo CR-101"}`, none in demo's. demo `take CR-103` -> `error: no surface slot for CR-103: the free surface slot is reserved for other until 15:02 (less served: 1 of 10 slots held, CR-2 ready); wait for it to take its CR or for the reservation to lapse, or the user raises surface.slots (...)`; `status` and `next --epoch 1` print the same sentence.
- Lapse: `until` set in the past: `take CR-103` -> `took CR-103 (2 of 4 slots held, surface 3 of 3)`; file `{"schema":1,"reservations":[]}`; other's journal still 1 line (no new reservation, no line).
- Keys outside the surface layer: `surface: slots: 5` in `projects/demo/chantier.yaml` and in `.repo/chantier.yaml`: `models`/`take` -> `projects/demo/chantier.yaml:1: surface: set in the planning surface's root chantier.yaml (chantier.yaml), not in a project's`.
- `project.state` (call to the scratch board): `batch.slots` = `{"taken":2,"total":4,"surface":{"running":3,"limit":3,"others":{"other":1},"above":false,...},"reason":"slots idle: no queued CR"}`; `batch.timeline.slots` has `project` and `surface` lists whose last stretch is `used 2 total 4` / total 3, equal to `slots`; earlier stretches 0,1,2,1,2,1,2 follow the takes and hand-backs.
- Not re-run here, carried from 08a70a2 (cli-v5 logs): resume (`take --note "resume:..."`) and `take stack` unchecked, in-project plan refusal text; covered by passing tests.
- Cleanup: board stopped with `POST /api/v1/call/board.stop` (`stopping: true`), `board` entry gone from `board.json`, PID 31712 gone (`tasklist` finds none), scratch folder removed.

## Claim B: tests at c1e22ae
`pytest tests/test_surface_slots.py tests/test_board_slot_series.py tests/test_watch_foreman.py tests/test_limits_surface.py tests/test_board_config_surface.py tests/test_help_topics.py`: `106 passed in 41.54s`.

## Gates and CI at c1e22ae
- Long gate `scenario`: log `gates/20261216-144058.log`, first line `gate CR-642 branch chantier/batch-36/cr-642-surface-slots-a-cap-on-drivers-across-a- head c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291`; `$CHANTIER log CR-642`: `driver gate result=pass head=c1e22aeb... command=just scenario run=20261216-144058-41148`; the earlier fail at the same head (`a live lease is never named`, a 3 s window on a machine over budget, leases.py untouched) is the Driver's recorded flake, passed on rerun, and CI's `just scenario (ubuntu-latest)` passes at this head.
- `gh pr checks 667` (run 49801480059): just check ubuntu, macos 1/2 and 2/2, windows 1/2 and 2/2, eval-dry-run ubuntu and windows, scenario ubuntu: all `pass`.
- Review: `$CHANTIER log CR-642`: `r5 approval ... carried` and `long gate scenario passed locally (Windows) at c1e22ae on rerun; approval carried (range-diff same 4 patches)`.

## The PR description as posted: FAILS (head moved past a proof)
`gh pr view 667 --json body`: the Test plan names `08a70a2` in four boxes (local gates, review carried to, Verified, CI green); the head is c1e22ae. The PR is a draft based on main; those proofs are for another SHA. Box states otherwise match (Verified is checked: it is the Verifier's box, to follow this verdict).
Wording: Test plan: "Local gates at `08a70a2`: long gate `scenario` pass; `just check-changed` on the base branch passes" -> "Local gates at `c1e22ae`: long gate `scenario` pass (on its rerun); `just check-changed` on the base branch passes"
Wording: Test plan: "Review: approved in round 5, carried to `08a70a2` by the rebase onto CR-637 (same patches)" -> "Review: approved in round 5, carried to `c1e22ae` by the rebases onto CR-637 and main (same patches)"
Wording: Test plan: "Verified at `08a70a2`" -> "Verified at `c1e22ae`"
Wording: Test plan: "CI green at `08a70a2`: every job passes (`gh pr checks 667`)" -> "CI green at `c1e22ae`: every job passes (`gh pr checks 667`)"

## Re-read of the description at c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291 (second pass)
Head: c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291
`gh pr view 667 --json headRefOid,body`: headRefOid c1e22aeb4ebc407ec84a368c4ea9e9dcb4060291 (draft, base main); the only SHA in the body is `c1e22ae`, in the four Test plan boxes (local gates, review carried, Verified, CI green); no `STALE` mark. `gh pr checks 667`: all 8 jobs pass (macos 1/2 and 2/2 included). The gate, review note and rest match Claims A and B above; the earlier Wording lines are applied. The Verified box is checked ahead of this verdict, on the claims above.

VERIFIED
