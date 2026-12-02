Head: 33365024008a50ed7f96a35daa7bdd651d198b52

Verifier of CR-547, PR https://github.com/gsemet/chantier/pull/523. A restack move: d67855b..3336502 (conflict-resolved
rebase onto CR-545's head, note "move d67855b..3336502 (conflict) inspector approved"). Worked in the CR's worktree,
clean and at the pushed head (`git rev-parse HEAD` = 33365024008a50ed7f96a35daa7bdd651d198b52; `git status --short`
empty, before and after every run below). No worktree created, no code edited. Every claim below was judged at 3336502
(the earlier judgment at d67855b is not carried: the move changed files the claims read).
Long gate: waived (O-11, stack, validated by CR-548): none run.

The move's hunks (work/conflict-resolver/conflicts.md): the `watcher-events.md` bullets, `test_watch_foreman.py`
docstring and imports, and the 400-line cap fixes: `conflict_event` now lives in `hub/schemas_forge.py` (not
`hub/journal.py`), `WAIT_ID` in `hub/schemas_base.py`, the hub-cycle table in `tests/test_forge_hub_cycle.py`
(moved from `test_forge_hub.py`). I re-judged every claim against that layout.

## 1. Hub flow (judged at 3336502)

Command: `cd skills/chantier/scripts/cli && uv run --locked --group dev pytest -p no:cacheprovider tests/test_forge_hub_cycle.py tests/test_event_types.py -v -k "conflict or hub_cycle"`
Output: `21 passed, 30 deselected in 81.56s`, each PASSED:
- test_a_hub_cycle_writes_each_event_once[merged into main, once], [into another CR's branch, then landed], [red CI by head] (unchanged cases)
- [conflict by PR and head] (one line over three cycles on one head, a second line for a new head)
- [conflict on a working CR's draft] (a draft PR of a working CR writes one)
- [conflict once the forge has computed it] (`checking`, none; then one at the cycle it shows conflicting)
- [no conflict for a merged CR], [... cancelled CR], [... abandoned CR]; [no conflict with no head]; [no conflict on a closed PR]; [none on a merged PR]
- [red CI and conflict both] (both lines)
Code read (`git diff 5776b305..HEAD -- hub/batch_prs.py`): `events_of` skips a row with no head; a conflict event needs
`r["cr"] in live` (`state not in ENDED`), `r["state"] in {"open","draft"}` and `r.get("conflicting")`; the red-CI
condition is unchanged (`ready`, `open`, `failing`); `conflict_event` is imported from `hub.schemas_forge`. Not required:
readiness. Own-project-only journal assertion is the table's (unchanged). Claim holds.

## 2. Published type (judged at 3336502)

Same run: test_event_types.py [pr-conflicting@1-payload9-True] (example valid), [payload10-False] (bad cr refused),
[payload11-False] (short head refused); [every_published_type...pr-conflicting@1] PASSED;
test_a_line_keyed_on_its_head_is_written_again_for_another_head [pr-conflicting@1-change1-0] (same key not rewritten),
[change2-1] (other head written), [change3-1] (other pr written).
Wider run, `pytest tests/test_forge_hub.py tests/test_forge_hub_cycle.py tests/test_event_types.py tests/test_watch_foreman.py
tests/test_watch_events.py tests/test_help_topics.py tests/test_brief_bytes.py tests/test_scenario_coverage.py
tests/test_code_targets.py -q`: `201 passed in 110.19s` (includes the shipped-schema-equals-model check, the 400-line cap
and the scenario-coverage naming of the moved test).
`just journal-schemas` then `git status --short`: empty (it added or changed nothing).
`git show HEAD -- hub/schemas.json`: only `+` lines, one entry `pr-conflicting@1` (batch, cr `^CR-[0-9]+$`, pr, head sha
pattern; all four required; additionalProperties false); no `-` line.
Printed text (`python -I -c` on `conflict_event('batch-33','CR-547','#523', <sha>)`):
`forge saw conflict: CR-547 #523 at 3336502, in conflict with its base; for the steering session: have the CR's Driver rebase it (help wakes-forge), record nothing`
Key: `('pr-conflicting', 'batch-33', 'CR-547', '#523', '<head>')` (PR and head). Claim holds.

## 3. Watchers (judged at 3336502)

`hub/watch_lines.py:99`: `FOREMAN_TYPES = ("merged@1", "checks-red@1", "pr-conflicting@1", "wait-cleared@1", "msg@1")`.
tests/test_watch_foreman.py and tests/test_watch_events.py are in the 201 passed above (Foreman's watcher wakes on the
conflict line of its batch and reads none of another batch's; the Chief of Staff's watcher tells it by its text). The move's
merged docstring/imports in test_watch_foreman.py import `conflict_text` and `SEAT` both and pass. Claim holds.

## 4. Cards and documents (judged at 3336502)

- `chantier help wakes-forge` (run from the worktree): first line `topic wakes-forge: a `forge saw …` line, a `checks red`
  line, a `forge saw conflict` line (foreman, chief-of-staff)`; line 7 gives the conflict bullet: record nothing, tell the
  user nothing; working `[foreman→driver <cr>] note rebase: PR in conflict at <head7>`; ready/blocked `take <cr> --note
  "rebase: PR in conflict at <head7>"`; stack `take stack --note "rebase: <cr> in conflict"`; `chantier push`
  (`--force-with-lease`), own branch; refused rebase or push `help refused-push`; a rebase already running: note, send
  nothing; direct mode: the Chief of Staff; Foreman mode `foreman watch: running` sends nothing, else sends the Foreman
  `conflicting <cr> <pr> at <head7>`; settle no content, `blocked`.
- The moved hunk: `watcher-events.md` carries the `forge saw conflict` bullet (resolution kept CR-547's bullet after the
  base's reworded `checks red` bullet; `git grep` finds it). `routing.md`, `host-heartbeat.md`, `topics.json` changed.
- AGENTS.md:172 and :176 name `pr-conflicting@1` (hub list; Foreman's watcher list); docs/planning-folder.md:127, 136, 143
  (type row, audience, wakes table `| pr-conflicting@1 | the hub | yes |`); docs/forge-connectors.md:33;
  docs/surface-server-texts.md:66 and docs/surface-server.svg:58 equal ("a merge, a red CI, a conflict, a wait met");
  docs/hosts.md:14; declare/watch.py, hub/__init__.py, hub/watch.py, tests' docstrings say "merge, red-CI, conflict, wait-met".
  `git grep -E "red-CI, wait|red CI, wait|a merge, a red CI|merge, red-CI" -- . ':!docs/proofs'`: every hit is an updated line
  but one, `watcher-events.md:4` ("merge, red-CI and met-wait lines are the Foreman's", the `forge saw merged` bullet, base
  text): a wording the spec does not list; the conflict bullet in the same file says the conflict line is the Foreman's
  too. Not a failure, noted.
- docs/server-api.md: not changed; no hub-line list there (spec allows). docs/proofs/claude-code.md untouched.
- `git show --stat HEAD`: no change to a role card, roles.yaml, an agent file or `connectors/`. Cards' tests
  (test_help_topics.py, test_brief_bytes.py) are in the 201 passed. Claim holds.

## 5. Known gap (judged at 3336502)

`gh pr view 523 --json body`: "GitLab conflict reading not proved on a real MR: the line is written for GitLab by the same
code from the connector's `conflicts` field, tested with prepared facts only (no stand-in forge)." Confirmed, not proved.

## CI (judged at 3336502)

`gh pr view 523 --json headRefOid,baseRefName,isDraft,mergeable`: head 33365024008a50ed7f96a35daa7bdd651d198b52, base
chantier/batch-33/cr-545-..., draft, MERGEABLE. `gh pr checks 523`: all five (just check x3, eval-dry-run, scenario
ubuntu) still `pending` at the time of this run: no CI claim is made; the Driver's `just check` after the rebase (exit 0,
3329 passed, per conflicts.md `check.log`) is the Driver's, not re-run here in full (the 201-test selection above is mine).

VERIFIED
