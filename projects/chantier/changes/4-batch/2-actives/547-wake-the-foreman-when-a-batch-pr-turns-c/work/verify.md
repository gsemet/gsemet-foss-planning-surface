Head: d67855b8e020d9cc9ea2f658c2d23248970ada2d

Verifier of CR-547, PR https://github.com/gsemet/chantier/pull/523. Worked in the CR's worktree, which is clean
and at the pushed head (`git rev-parse HEAD` = d67855b8e020d9cc9ea2f658c2d23248970ada2d; `git status --short`
empty). No worktree created (the floor forbids it); no code edited. Every claim below was judged at d67855b.
Long gate: waived (O-11, stack, validated by CR-548): none run.

## 1. Hub flow (judged at d67855b)

Command: `uv run --locked --group dev pytest -p no:cacheprovider tests/test_forge_hub.py tests/test_event_types.py -v -k "hub_cycle or head or pr-conflicting or published"`
Output (36 passed, 37 deselected in 17.22s), among them, each PASSED:
- test_a_hub_cycle_writes_each_event_once[merged into main, once], [into another CR's branch, then landed], [red CI by head] (unchanged cases)
- [conflict by PR and head]: `[{10: C_A}]*3 + [{10: C_B}]` expects `[[ONE]]*3 + [[ONE, TWO]]`: one line over three cycles on one head, a second for a new head
- [conflict on a working CR's draft]: a draft PR of a `working` CR writes one
- [conflict once the forge has computed it]: `checking` writes none, then one at the cycle it shows conflicting
- [no conflict for a merged CR], [... cancelled CR], [... abandoned CR]: none
- [no conflict with no head], [no conflict on a closed PR], [none on a merged PR] (only `merged@1`)
- [red CI and conflict both]: `[[RED_ONE, TWO_A]]`, both lines
Every case also asserts beta, gamma, delta journals empty (own project only) and that the PR link was read.
Code read in the diff: `hub/batch_prs.py events_of` requires head, CR not in ENDED, state open or draft, `conflicting`;
red CI condition unchanged (ready, open, failing). Claim holds.

## 2. Published type (judged at d67855b)

Same run: test_event_types.py [pr-conflicting@1-payload9-True] (example valid), [payload10-False] (bad cr refused),
[payload11-False] (short head refused); [every_published_type...pr-conflicting@1] PASSED;
test_a_line_keyed_on_its_head_is_written_again_for_another_head [pr-conflicting@1-change1-0] (same key not rewritten),
[change2-1] (other head written), [change3-1] (other pr written);
test_the_shipped_schemas_are_the_published_models_in_canonical_form PASSED.
`just journal-schemas` then `git status --short`: empty (it added nothing, rc=0).
`git diff <base> HEAD -- hub/schemas.json`: only `+` lines, one new entry `pr-conflicting@1` (batch, cr, pr, head;
required all four; additionalProperties false); no `-` line. Claim holds.

## 3. Watchers (judged at d67855b)

Command: `pytest tests/test_forge_hub.py tests/test_event_types.py tests/test_watch_foreman.py tests/test_watch_events.py`
Output: `122 passed in 32.26s`. The diff of test_watch_foreman.py has CONFLICT in WAKING and
`{**CONFLICT, "batch": "batch-02"}` in QUIETLY (another batch's is not read), the watcher's first telling is
`[merged_text, red_text, conflict_text]`; test_watch_events.py adds CONFLICT to ENDS (ends 20 s after, wakes) and asserts
`conflict_text(CONFLICT) in out` (Chief of Staff's watcher tells it by its text).
Printed text, from `python -I -c "print(schemas.PUBLISHED['pr-conflicting@1'].text(journal.conflict_event('batch-33','CR-547','#523','d67855b8...')))"`:
`forge saw conflict: CR-547 #523 at d67855b, in conflict with its base; for the steering session: have the CR's Driver rebase it (help wakes-forge), record nothing`
`watch_lines.FOREMAN_TYPES` = ("merged@1", "checks-red@1", "pr-conflicting@1", "wait-cleared@1", "msg@1"). Claim holds.

## 4. Cards and documents (judged at d67855b)

- `chantier help wakes-forge` prints the trigger "a `forge saw …` line, a `checks red` line, a `forge saw conflict` line"
  and the bullet "`forge saw conflict: <cr> <pr> at <head7> …` ... record nothing, tell the user nothing; the CR's Driver
  rebases ... `[foreman→driver <cr>] note rebase: PR in conflict at <head7>` / `take <cr> --note ...` / `take stack --note ...`;
  a rebase already running: note, send nothing; direct mode: the Chief of Staff; foreman watch running/not running".
- references/routing.md row "Chief of Staff → Foreman" carries `conflicting <cr> <pr> at <head7>` with checks red's condition;
  references/topics/watcher-events.md carries the `forge saw conflict` bullet; topics/host-heartbeat.md names a conflict.
- AGENTS.md lines 170-175 (hub list and Foreman's watcher list), docs/planning-folder.md lines 112, 127, 136, 143,
  docs/surface-server-texts.md line 66 and docs/surface-server.svg line 58 ("a merge, a red CI, a conflict, a wait met", equal),
  docs/hosts.md line 14, docs/forge-connectors.md, declare/watch.py, hub/__init__.py, hub/watch.py all say the same;
  `git grep` for "red-CI, wait", "red CI, wait", "a merge, a red CI" outside docs/proofs: no stale text left.
- docs/server-api.md: not changed; it names `checks-red@1` only for the `open_prs` state (unchanged), no list of hub lines: spec allows.
- Cards' tests: `pytest tests/test_help_topics.py tests/test_brief_bytes.py` = 50 passed.
- `git diff --stat <base> HEAD`: no change to a role card, roles.yaml, agent files or connectors/. Claim holds.

## 5. Known gap (judged at d67855b)

PR body "Known gaps": "GitLab conflict reading not proved on a real MR: the line is written for GitLab by the same code
from the connector's `conflicts` field, tested with prepared facts only (no stand-in forge)." Confirmed, not proved.

## CI (judged at d67855b)

`gh pr view 523 --json headRefOid` = d67855b8e020d9cc9ea2f658c2d23248970ada2d. `gh pr checks 523`: just check macos,
ubuntu, windows pass; just eval-dry-run pass; just scenario (ubuntu) pass. Long gate local run waived by O-11.

VERIFIED
