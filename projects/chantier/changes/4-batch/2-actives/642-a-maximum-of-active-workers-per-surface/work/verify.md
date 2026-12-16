# Verify CR-642

Head: 26320f66452ab79862dc432e7a0316a254acbf22

Judged at 26320f66452ab79862dc432e7a0316a254acbf22 (PR 667's head; `git rev-parse HEAD` in the worktree and `gh pr view 667 --json headRefOid` agree). Every CLI run below used the worktree's code on a scratch planning surface (git repo with two projects, shop-api and mobile-app, a fictional demo copy, hand-made batch records as the repository's tests make them, a board over it for the planning sync). Logs: verifier/cli-run.log, verifier/cli-wake.log, verifier/cli-board.log. Paths in logs are made generic.

## Claim 1: the take's surface check, at 26320f6

- surface.slots unset: `take CR-147 --epoch 1` -> `took CR-147 (3 of 4 slots held), lease 1 ...`; `status` has no surface line, `next --epoch 1` gives the usual `due: a free slot ... take CR-147` (cli-run.log, case A). The state and the records change as a take does today.
- limit 4, shop-api holds 2, mobile-app holds 2 (case B):
  - `take CR-147 --epoch 1` -> `error: no surface slot for CR-147: the surface runs 4 of its 4 workers (mobile-app 2, shop-api 2); wait for a hand-back, or the user raises surface.slots (chantier.yaml or the board's Configuration page)` (exit 2).
  - `order qa --note ...` -> `error: no surface slot for a QA driver: the surface runs 4 of its 4 workers (...)` (exit 2).
  - `access CR-147 --lease 1` -> `claim: refused: no surface slot for CR-147: ...` (same text).
  - `status`: `slots: 2 of 4 held; surface 4 of 4` then `slots held back: the surface runs 4 of its 4 workers (...)`; `next --epoch 1` and plain `next` print the same sentence (and no `take` due line).
  - Case B2, the same full surface: `take CR-144 --epoch 1 --note "resume: after the review"` (after `agents set CR-144 -`) -> `took CR-144 (2 of 4 slots held, surface 4 of 4)`; `take stack --epoch 1` prints the stack. Not checked, as the specification says.
- limit lowered to 3 while 4 run (case C): `take` -> `no surface slot for CR-147: the surface runs 4 workers, above its limit of 3 (...); nothing is stopped: the load falls at each hand-back; wait, or the user raises surface.slots (...)`; `order qa` the same with "a QA driver"; `status` `surface 4 of 3`; no CR changed (the refused take wrote nothing).
- limit 5 with a live reservation for mobile-app (case D): `take` -> `no surface slot for CR-147: the free surface slot is reserved for mobile-app until 10:37 (less served: 2 of 4 slots held, CR-147 ready); wait for it to take its CR or for the reservation to lapse, or the user raises surface.slots (...)`; `order qa` the same; `status` and `next --epoch 1` carry the sentence.
- same reservation lapsed 10 minutes before (case E): `take CR-147` -> `took CR-147 (3 of 4 slots held, surface 5 of 5)`; the reservation file was left with `"reservations": []` and no `forge-journal.jsonl` existed in either project: no line, no new reservation.
- One sentence in `status`, `next --epoch`, the `take` refusal and (claim 4) the board: identical text in cases B, C and D (compared by eye in the log; the repository's own test compares text).
- Observation, no fault: the sentences print the surface's file as `chantier.yaml` (the surface's root, as `layers.display` gives it, relative to the session root), where the specification's table writes `<surface>/chantier.yaml`. Same meaning when the session is at the surface root; not failed.

## Claim 2: the wake, at 26320f6 (cli-wake.log)

- W1: limit 4, mobile-app holds 1 of 4, shop-api holds 2 of 4 and takes CR-147 (`surface 4 of 4`), then `handback CR-147 blocked ... --lease 1`: mobile-app's forge-journal.jsonl holds exactly 1 line `{"type":"surface-slot@1","source":"cli","audience":["project"],"project":"mobile-app","batch":"batch-07","cr":"CR-147","until":"...09:31:19Z","from":"shop-api CR-147"}`; shop-api's journal holds 0.
- W2: limit 6, mobile-app holds 3 of 4, shop-api takes CR-147 (6 of 6) and hands it back: both journals hold 0 surface-slot@1 lines; the reservation file holds one entry for shop-api itself (the least served).

## Claim 3: configuration (cli-run.log not used; commands re-run, output as printed)

- `surface:` (slots and reservation) in projects/shop-api/chantier.yaml: `models: not readable: projects/shop-api/chantier.yaml:7: surface: set in the planning surface's root chantier.yaml (chantier.yaml), not in a project's`.
- the same key in the project's code repository file (projects/shop-api/.repo/chantier.yaml): `projects/shop-api/.repo/chantier.yaml:1: surface: set in the planning surface's root chantier.yaml (chantier.yaml), not in a project's` (exit 2).
- an in-project plan (scratch repo with `.agents/changes`, run from it): `chantier.yaml:1: surface: this project plans in its own repository; a planning surface's root chantier.yaml holds the surface's limit`.
- the surface root's own checks: `reservation: 0m` -> `"reservation" is a duration of 1 minute or more: <n>s, <n>m or <n>h, found "0m"`; `slots: 0` -> `"slots" is a whole number, 1 or more, found "0"`; `frog: 1` -> `unknown key "frog": one of slots, reservation`.
- shipped defaults: `config/chantier.defaults.yml` lines 217-220: `surface:` with `reservation: 3m` and no `slots`.
- tests at the head (this machine, Windows): `pytest tests/test_surface_slots.py test_limits_surface.py test_board_config_surface.py test_board_slot_series.py test_watch_foreman.py test_event_types.py test_limits.py test_board_times.py test_rail_refusals.py test_help_topics.py` -> 232 passed, 1 failed: `test_event_types.py::test_the_shipped_schemas_are_the_published_models_in_canonical_form` (CRLF; `.gitattributes` line 7 names `hub/schemas.json`, the file is `forge/schemas.json`: CR-637's miss, as the CI Windows 1/2 log shows: `1 failed, 2292 passed`, the same single test). Not this CR's.

## Claim 4: the board (cli-board.log)

- `project.state` (shop-api): `batch.slots` = `{taken 2, total 4, surface {running 4, limit 4, others {mobile-app 2}, above false, reserved_for null, until null}, reason <the sentence>}`; the CR-147 row has `held_back` = the same sentence; `batch.timeline.slots` has `project` and `surface` lists whose open last stretches equal `slots` (`used 2 total 4 held_back true`; surface `used 4 total 4 others 2 capped true`).
- `board.get` has no `timeline` (see Failed: description); the data is on `project.state`, as docs/server-api.md says.
- `config.get` has the `surface` group; `config.put surface.slots 5` wrote the surface root's chantier.yaml only (git status: that file alone), appended `config@1` (key surface.slots, old 4, new 5) to the saving project's journal, and, with mobile-app entitled, one `surface-slot@1` line to mobile-app's journal and the reply's `lines` carried its text; `surface.reservation 5m` saved; a stale `base_sha256` -> 409.

## Claim 5: screenshots (evidence/before-after.md)

Three pairs (batch head, project Home card, Configuration Limits) at 11ba166 and 26320f6, opened and looked at: made-up paths only, no user name, no home folder. The after images show "Surface 2 of 2", the reason sentence and the new group. Not in the PR's description yet (below).

## Gates and CI at 26320f6

- Long gate `scenario`: log 20261216-092932.log, first line `gate CR-642 branch chantier/batch-36/cr-642-surface-slots-a-cap-on-drivers-across-a- head 26320f66452ab79862dc432e7a0316a254acbf22`; `$CHANTIER log CR-642`: `driver gate result=pass head=26320f66452ab79862dc432e7a0316a254acbf22 command=just scenario`; the handoff prints `result: pass at 26320f66452ab79862dc432e7a0316a254acbf22`. Run on this Windows machine.
- `gh pr checks 667`: ubuntu check, macos 1/2 and 2/2, windows 2/2, eval-dry-run ubuntu and windows, scenario ubuntu: pass; windows 1/2: fail, only test_event_types (CR-637's `.gitattributes` miss, red on its base too, not this CR's).
- Review: `$CHANTIER log CR-642` shows the inspector's approval at 26320f66452ab79862dc432e7a0316a254acbf22 (move fe46a4f..26320f6); the PR's Review box is unchecked, no fault.

## The PR description as posted (claim), second pass at 26320f6

Read with `gh pr view 667 --json headRefOid,body`: headRefOid 26320f66452ab79862dc432e7a0316a254acbf22 (the judged head). The three earlier failures are cleared:
- Screenshots: Deliverables carries six images (three before/after pairs: batch head and Slots card, project Home card, Configuration Limits tab), captioned `11ba166` and `26320f6`, all six resolve (curl: HTTP 200, image/png, each downloaded to a scratch folder, since deleted) and open as images: sidebar shows only `shop-api`, `/home/demo/...` paths, `github.com/demo/shop-api`; no login name, no home folder. They match evidence/before-after.md (after: "Surface 2 of 2", the reason sentence, the "The whole surface" group; before: the base's `unknown key "surface"` line). The Known gaps screenshot line is gone.
- `project.state ... batch.timeline.slots`: matches cli-board.log (claim 4).
- Test plan: `<sha7>` is `26320f6`; boxes unchecked (closing owes them); "long gate scenario pass" is proved at 26320f6 (gate log, claim above).
- Card figures (topics 369,000 -> 371,153, references 700,000 -> 703,253): `git show origin/main:.../test_help_topics.py` holds 369_000 and 700_000; the head holds 371_153 and 703_253 (PR base is main, so the description is true against its diff).
- Render: sections, fold, lists and images in order; Review box unchecked; no STALE mark; internal references only in Internal references.

Wording: Test plan: "- [ ] Local gates at `26320f6`: long gate `scenario` pass" -> "- [ ] Local gates at `26320f6`: long gate `scenario` pass; `just check-changed`: 1 failed, the base's `.gitattributes` path (test_event_types, CRLF), not this diff" (optional: the Driver's note says so; the PR does not)

VERIFIED

## Closing description pass at 26320f66452ab79862dc432e7a0316a254acbf22

Read with `gh pr view 667 --json headRefOid,baseRefName,body`: head 26320f66452ab79862dc432e7a0316a254acbf22, base chantier/batch-36/cr-637-name-the-server-chantier-board-its-clien.
- Card figures: `git diff <cr-637 branch> HEAD -- skills/chantier/scripts/cli/tests/test_help_topics.py` shows TOPICS_TOTAL 370_500 -> 371_153 and REFERENCES_TOTAL 701_500 -> 703_253: the description's figures are true against the CR-637 base.
- Test plan boxes: "New or changed tests" unchecked, no recorded proof they fail on the previous code (correct). Local gates box: gate log pass and the check-changed failure are in the Driver's notes. Review box: `$CHANTIER log CR-642` shows the approval at 26320f66 (correct). Verified box: this pass. CI box unchecked on purpose: `gh pr checks 667` shows only `just check (windows-latest, 1/2)` red (test_event_types CRLF, the base's .gitattributes path), the rest pass.
- Deliverables, Blast radius, decisions, gaps and Details match the diff and claims 1-5 above. No STALE mark, no image beyond the six checked earlier.

Wording: Test plan: "on the CR-637 base" -> "on the base branch"
Wording: Test plan: "red on the base's `.gitattributes` path (`forge/schemas.json` CRLF)" -> "red on a `.gitattributes` path the base left stale (`forge/schemas.json` CRLF)"

VERIFIED
