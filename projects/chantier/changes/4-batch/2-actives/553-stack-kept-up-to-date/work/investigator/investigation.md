# CR-553 stack-upkeep: investigation

Worktree `C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-553`, HEAD `022626fa` (main `8a052bbc`
with CR-534 `74a70275` merged, plus CR-550 `6cf0030c`, `882959a2` and CR-552 `ae3f8e3d`, `022626fa`
on top). The spec's base is there: rebasing on CR-550 and CR-552 is already done.

Paths below: `SRC` = `skills/chantier/scripts/cli/src/chantier/`, `TESTS` = `skills/chantier/scripts/cli/tests/`,
`TOPICS` = `skills/chantier/references/topics/`. Line ranges are at `022626fa`.

## 1. Size limits (`TESTS/test_code_targets.py`)

`MAX_FILE_LINES = 400`, `MAX_FUNCTION_LINES = 50`, applied to every `.py` under
`skills/chantier/scripts/cli/` (sources AND tests), plus **an import-cycle check that counts imports
inside functions too** (`_imports`, `test_files_and_functions_are_small_and_the_imports_have_no_cycle`).
`scenario/run_scenario.py` (13,103 lines) is outside that scope.

| file | lines | room |
|---|---|---|
| `SRC/stacks.py` | 393 | 7 |
| `SRC/hub/watch.py` | 400 | 0 (not touched) |
| `SRC/commands/brief.py` | 395 | 5 (not touched) |
| `TESTS/test_next_advice.py` | 387 | 13 (spec: new cases go in a new file) |
| `TESTS/test_card_homes.py` | 328 | |
| `TESTS/test_judge.py` | 280 | |
| `SRC/rails_release.py` | 273 | |
| `SRC/commands/batch_status.py` | 266 | |
| `TESTS/test_code_targets.py` | 251 | |
| `SRC/stack_words.py` | 232 | |
| `TESTS/test_stack_shape.py` | 219 | |
| `SRC/status/advice.py` | 188 | |
| `SRC/status/due.py` | 179 | |
| `SRC/commands/judge.py` | 125 | |
| `SRC/status/judge_words.py` | 113 | |
| `TESTS/test_brief_bytes.py` | 81 | |
| `TESTS/test_stack_due.py` | 75 | |
| `SRC/core/clock.py` | 64 | |
| `SRC/stack_shape.py` | 57 | |

## 2. Entry points, as they are

### `SRC/stacks.py`
- l.30 `FORMING = 2`; l.31 `TAKE_STACK = "`take stack --epoch <n>`"`.
- l.66-71 `chain(b_data: BatchRecord) -> list[CrEntry]` (`in_order` in a stack batch; open CRs only:
  `in_order` drops `ENDED`, held/parked, fix apart, merged release).
- l.123-130 `_open_after(b_data, c, landed=frozenset()) -> list[CrEntry]`.
- l.133-143 `forming(b_data) -> list[CrEntry]` (per-CR test; unchanged by the spec).
- l.146-156 `stack_due(b_data) -> list[CrEntry]`: `mode == "stack"`, `status == "running"`, no
  `stack_agent`, `[x for x in forming(d) if not x.stacked]`, `>= FORMING`. Docstring l.147-151 says the
  old rule (to update, 2.6).
- l.159-162 `take_stack_words(due: list[CrEntry]) -> str` → `take stack now: <ids> ready with a PR, not stacked yet (`take stack --epoch <n>`)`.
- l.165-168 `stack_line(b_data) -> list[str]` → `["stack: " + take_stack_words(...)]`.
- Module docstring l.1-3.

### `SRC/stack_shape.py` (imports `FORMING, chain, forming` from `stacks`)
- l.11-16 `shape_blockers(b_data, cr=None)`.
- l.19-35 `next_step(b_data) -> str`: own copy of the rule; its `waiting` branch (l.28-32) says
  `take stack` for one ready CR beside a stack (the disagreement the spec names). Does NOT check
  `status == "running"`.
- l.38-57 `shape_line(b_data) -> list[str]`; callers: `commands/batch_status.py` l.213 (`--refresh`),
  `commands/brief.py` l.241 (`_foreman_lines`).
- `next_step` callers: `shape_line`, and `rails_release.check_shape` l.212-251 (refusal text l.243-250,
  `(next: {next_step(d)}; …`).

### `SRC/status/due.py`
- l.28 `class Due(NamedTuple)`: `kind, unit, text`.
- l.56-71 `_takes(d: BatchRecord) -> list[Due]`: l.69-70 `if due := stack_due(d): Due("take", "stack", take_stack_words(due))`. **Has no `events` argument**: the new `step_lines(d, events)` needs one; `due()` l.172-179 passes `events` to `_judges` and `_restacks` already, so `_takes(d)` → `_takes(d, events)`.
- l.74-79 `_asked(d, key, since) -> bool` (uses `readiness_key`).
- l.82-84 `_free(d, c)`; l.87-94 `_stack_pieces(d)`.
- l.97-118 `_judges(repo, d, events) -> list[Due]`: the existing complete-stack item l.109-117
  (`Due("judge", "stack", "<ids> handed back stack-ready-to-merge, no ask yet (`asks "stack-ready-to-merge …"`)")`).
  The new grown item goes here, skipped when that item is appended ("one item, not two").
- l.172-179 `due(repo, d, events)`: replaces `--epoch <n>` with the batch's epoch for every item (so
  the take line's `(`take stack --epoch <n>`)` becomes `--epoch 3` in tests).
- `due()` callers: `status/advice.first_due` l.181-188, `commands/next_advice.py`, the `state:` count
  (`status --since`, `commands/batch_status_since.py`).

### `SRC/commands/judge.py`
- l.43-62 `_no_ask(repo, d, c, events, local_gate) -> tuple[str, list[str]]`: the blocked branch
  (l.47-53) and the "in the stack" branch (l.54-62, `stack_open(d, c)`).
- l.65-103 `judge(args) -> list[str]`: `no ask:` facts l.87-89, `wait_line` l.92-93, return l.94-97
  when `--record` is absent. The `next:` line goes last, before `return out` at l.97, only when
  `why == "in the stack"`: `out += next_line(out, line)` for the first line of `step_lines`.
  The `--record` path (l.98-103, `_record` l.106-125) is unchanged (it raises in the stack case).

### `SRC/status/advice.py`
- l.164-166 `next_line(out: list[str], text: str) -> list[str]` (one `next:` line at most).
- l.176-178 `handed_back(d, out)` (`HANDED_BACK`, the Driver's line: unchanged per spec).
- l.181-188 `first_due(repo, d) -> str`.
- Import check: `status.advice` imports `status.due`; `commands.judge` may import `status.advice`
  (no cycle: advice imports `commands.crs`, not `commands.judge`).

### `SRC/status/judge_words.py`
- l.52-56 `stack_open(d, c) -> list[CrEntry]` (`shape_blockers`).
- l.59-67 `stack_pairs(d, events) -> str` (`<cr>=<shown_pr>` for each ready CR of the chain with a PR):
  the format `grown` parses back.

### `SRC/stack_words.py`
- l.14-16 `READY_LOCALLY`, `PR_IN_DRAFT`, `READY_TO_MERGE = "ready to merge"`.
- l.109-115 `ready_word(d, c, repo) -> str | None` (record only; draft state unknown reads as draft;
  held → not ready to merge). Imports `stacks` (`chain, held_text, stack_base`).

### `SRC/rails_release.py`
- l.181 `CR_READINESS`, l.182 `STACK_READINESS = "stack-ready-to-merge"`.
- l.185-195 `readiness_key(text, crs) -> tuple[str, str] | None` (`("stack", "")` for the stack's ask).
- l.254-273 `record_ask(b, text, outside_stack=None)`: a new stack ask marks the unread one read; no change.
- Imports `stack_shape` (l.18) and `stacks`.

### `SRC/core/clock.py`
- l.21 `now() -> str` (honours `fix()`), l.36-41 `local_hhmm(ts: str | None) -> str`, l.51-53
  `parse(ts) -> datetime`, l.44-48 `age_minutes`. Stamps are `%Y-%m-%dT%H:%M:%SZ`.

### `SRC/commands/batch_status.py`
- l.57 `from chantier.stacks import held_lines, stack_line`; l.194-238 `status(args)`; l.205 `events`
  already read; l.229 `lines += stack_line(d)`: replace with the new `stack_upkeep` lines (the step line
  as `stack: …`, then `stack overdue: …`, then the state line). Plain and `--refresh` share this path.

### Events the new code reads
- Ready hand-back: `commands/driver.py` l.311-331 `_record_ready` → `b.log("handback", c.id, result="ready", …)`.
- Stack take: `commands/driver.py` l.96-116 `_take_stack` → `b.log("take", None, note=…, lease=lease.n)`
  (the only `take` event with `cr` None; it is logged before `agents set stack <agent>`).
- Driver cleared: `commands/agents.py` l.46 `b.log("agent", "stack", agent=None)` (unit `stack`; JSON
  `"agent": null`). `_end_live_lease` (l.50-55) ends a live lease but keeps `stack_lease`, so the
  take's `lease` still matches `d.stack_lease.n` while it is recorded; the latest `take` with `cr is
  None` is enough and safer after a reclaim.
- `EventRecord` (`core/records.py` l.232-251): `t, actor, kind, cr`, extras as attributes (None if absent).

## 3. Smallest change

1. **New `SRC/stack_upkeep.py`** (~140 lines; imports `stacks`, `stack_words`, `rails_release`
   (`readiness_key`/`STACK_READINESS`), `core.clock`, `core.records`): `unnoted(d, events)`,
   `step_lines(d, events) -> list[str]` (0 or 1 line, the take words with `(<PRs>)`, or the note to
   the driver), `overdue(d, events, now) -> tuple[list[CrEntry], str] | None` with `OVERDUE_MIN = 30`,
   `state_line(repo, d) -> list[str]`, `grown(d, asks) -> bool`, and one `status_lines(repo, d, events,
   now)` for `batch_status`. `take_stack_words` and `stack_line` move here from `stacks.py` (frees 10
   lines there); `TAKE_STACK` can move too.
2. **`stacks.py`**: the threshold. **Deviation needed from 2.1's letter**: the spec puts `standing(d)`
   in `stack_upkeep` and has `stack_due` call it; `stack_upkeep` needs `chain`/`forming` from `stacks`,
   so `stacks → stack_upkeep → stacks` is an import cycle, refused by `test_code_targets.py` (function-level
   imports included). Smallest fix: `standing(d)` (one line: `any(x.stacked for x in chain(d))`) and the
   threshold stay in `stacks.py` beside `stack_due` (`needed = 1 if standing(d) else FORMING`), and
   `stack_upkeep` re-uses them. Net `stacks.py` ≈ 393 − 10 + 4 = ~387. (Moving `stack_due` itself into
   `stack_upkeep` also avoids the cycle, but then `stack_shape` imports `stack_upkeep`, which imports
   `rails_release`, which imports `stack_shape`: a second cycle. Keep `stack_due` in `stacks.py`.)
3. **`stack_shape.next_step`**: `note to the stack driver` / `take stack` if `stack_due(d)` /
   `take stack at the next ready CR or merge` if `standing(d)` / `parallel until 2 …`. Drop the
   `waiting` branch. Imports stay `stacks`-only (no `stack_upkeep`), so no cycle via `rails_release`.
4. **`status/due.py`**: `_takes(d, events)` uses `step_lines(d, events)` for the `Due("take", "stack", …)`
   item (both the take and the note line); `_judges` appends the grown item (`Due("judge", "stack",
   "stack mergeable up to <cr> (<k> PRs), no ask yet for it (`asks \"stack-ready-to-merge …\"`)")`)
   when no driver is recorded, the mergeable prefix is non-empty, `grown(d, d.asks)` holds and the
   complete-stack item was not appended. `due.py` imports `stack_upkeep` (no cycle: nothing under
   `stack_upkeep` imports `status`).
5. **`commands/judge.py`**: in the "in the stack" case, `out += next_line(out, step_lines(d, events)[0])`
   when there is a line, as the last line.
6. **`commands/batch_status.py`** l.57 and l.229: the `stack_upkeep` lines, `now=clock.now()`.
7. Docstrings (`stacks.py` module and `stack_due`), topics (2.7), `scenario/README.md`, tests (section 5).

## 4. Risks (values other code measures from)

- **The take line's words change** (`(<PRs>)` added). Every quote of the old line:
  `TESTS/test_stack_due.py` l.22-24 `LINE`, l.57-59; `TESTS/test_next_advice.py` l.54 `STACK`, l.55
  `LATER_STACK` (rows "take stack", "take stack after a merge" l.71-78); `scenario/run_scenario.py`
  l.8131-8132 (`trigger()` prefix `stack: take stack now:` — prefix still holds), l.8161-8164 (exact
  line: must gain the PRs); `scenario/README.md` l.215-219; `TOPICS/stack-grows.md` l.3 (`take stack now: <crs> ...`, still true).
  PR format is not fixed by the spec: default `x.shown_pr()` joined by `, ` (the same link
  `stack_pairs` uses).
- **The threshold changes rows of `test_a_stack_is_due`** (l.27-59): l.35 `[cr(1, stacked=True), cr(2)]`
  `[]` → `["CR-2"]`; l.38 `[stacked, stacked, cr(3)]` `[]` → `["CR-3"]`; l.41-45 (CR-2 stacked open,
  CR-3 ready, CR-4 no PR) `[]` → `["CR-3"]`. l.36 (merged stacked CR-1, CR-2, CR-3) stays both. l.37
  stays `["CR-3","CR-4"]`.
- **`next_step` gains `stack_due`'s `status == "running"` and driver checks**: a paused stack batch's
  shape line and `check_shape` refusal now read `parallel until 2 …` (or `… at the next ready CR or
  merge`) where they said `take stack`. If unwanted, split the threshold part (`stack_due` without the
  status/driver gate) for `next_step`. `test_stack_shape.py` rows l.128-172 and `REFUSED` l.70-76 all use
  a running batch (default `status = "running"`) and keep their words with the new rule (checked by hand:
  `[cr(1, stacked=True), cr(2)]` → `take stack`; `BEHIND` → `WAIT`).
- **`status` gets up to three `stack:`-prefixed lines.** Consumers by prefix: scenario `trigger()`
  (`stack: take stack now:`, safe); `test_park.py` l.101 and `test_release_carries.py` l.86 match
  `stack: \`take stack` in other commands' output (not `status`), safe. The note line reaches
  `status` too (scenario l.8166 `held = trigger()` with a driver: the note line is printed but does not
  match the prefix).
- **`due` count grows** in stack batches (a one-ready-beside-a-stack item, the note item, the grown item):
  `state: … due N` in `status --since` and the watcher. Scenario exact checks on `next`: l.6448-6454,
  6513-6521 (parallel units), l.8327-8329 (`any`, safe). The `restack` rows of `test_next_advice.py`
  (l.105-118: driver recorded, CR-2 stacked) get no note (stacked → not unnoted).
- **`test_judge.py::test_a_stacks_top_gets_the_pairs_and_no_record_while_others_are_open`** (l.220-234):
  three ready, none stacked, no driver → `judge` now ends with `next: take stack now: …`; it reads
  `out[0..2]` only, so it passes; the new assertions go there or in a sibling test.
- **Brief bytes**: `shape_line` is in the Foreman's brief (`brief.py` l.241), but `test_brief_bytes`
  builds the Foreman in a parallel batch (no shape line); topic files are not in any brief. Card byte
  figures unaffected unless a role card changes (none does).
- **`hub/watch.py` 400/400**: untouched; nothing under `hub/` imports `stack_line`/`stack_due`.
- **`unnoted` before `agents set`**: `take stack` logs its `take` before the agent is recorded; between
  the two, `stack_due` still names the CRs (today's behaviour).
- `TOPICS/merge-stack-ready-p1.md` named by the spec does not exist: the sentences are in
  `TOPICS/merge-stack-ready.md` l.4 ("the top goes on growing silently", "A CR that turns ready reaches the
  user through the next report's partial-stack line, never as an ask.").
- `docs/`: no file quotes `take stack now`, "no stack made yet" or "reminder, not the rule" (searched):
  nothing to change there.

## 5. Tests and scenario to change

- `TESTS/test_stack_due.py` (75): new rows above, the line with PRs (import `stack_line`/`take_stack_words`
  from `stack_upkeep`), new parametrized tests for `unnoted`, `overdue` (inject `now`; expected time via
  `clock.local_hhmm`, as `test_writer_lines.py` l.23), `state_line`, `grown`, and the `stack overdue:` line.
- New `TESTS/test_next_stack_upkeep.py` (Q9): `due()` cases (helpers can import `batch`, `ev` from
  `test_next_advice`).
- `TESTS/test_next_advice.py` l.54-55: the two constants only (no new rows: 387 lines).
- `TESTS/test_stack_shape.py` (219): `next_step` four cases + agreement with `stack_due`.
- `TESTS/test_judge.py` (280): the `next:` line (take; note to the driver; none), and none for a CR alone
  (`test_a_stacks_top_alone_gets_a_per_cr_ask_with_the_local_gate` l.237-244 shape).
- `TESTS/test_brief_bytes.py`, `TESTS/test_card_homes.py`: run, no edit expected (`test_card_homes.py`
  l.302-303 pins `topics/stack-merge.md` and `topics/merge.md` only).
- `scenario/run_scenario.py`, `stack_batch` l.8073-8381 (unit `stack`): l.8161-8164 exact take line with
  PRs; add after `w.ready(four, …)` l.8245 (four is stacked by l.8224 `stack one two three four`): use the
  scenario's own record edits (`edit_batch`, l.8248) to set `four` `stacked=False` → `status` prints
  `stack: take stack now: <four> (<PR>) …` beside the standing stack; backdate the `t` of `four`'s ready
  `handback` and of the last `agent` `stack` event in `events.jsonl` by > 30 min → `stack overdue: <four>
  (<PR>) ready since <HH:MM>`; restore. Shape lines l.8109, 8138, 8170, 8179 keep their words.
- `scenario/README.md` l.215-222: the take-stack and shape bullets (new threshold, PRs, note, overdue).

## 6. Topics (2.7)

Sizes: `stack.md` 1,425 B (l.5 the "reminder" sentence; l.3 "the next one forms at the first take
(`next take stack`)"), `stack-grows.md` 1,506 B (l.3 trigger and "Events while a stack driver runs wait
for its end, except a merge."), `stack-joins.md` 1,802 B (l.3 the join bullet; CR-552 edited it),
`stack-asks.md` 1,231 B (l.6 "any other hand-back … no ask."), `merge-stack-ready.md` 3,468 B (l.4).
No role card, no agent file.

## 7. Questions only the user can answer

None. The spec's section 7 defaults stand; the one deviation (`standing` in `stacks.py`, section 3.2) is
an implementation detail forced by the import-cycle check, not a behaviour change.

## 8. Evidence plan

- Kind: CLI output (new and changed lines of `status`, `next --epoch`, `judge`, the shape line) and topic
  text. No UI: `STATUS.md`, `STATUS.json` and the CR pane are untouched, so no screenshot (the AGENTS.md
  pane rule is not triggered).
- Before/after: the outputs on the same prepared record at the base (`022626fa`) and at the head — one
  CR ready beside a standing stack (before: no `stack:` line and `next --epoch` silent; after: the take
  line with the PR), a driver recorded with a CR handed back after its `take` (after: the note line),
  a hand-back > 30 min old (after: `stack overdue: … ready since HH:MM`), a mergeable prefix
  (after: `stack: <k> of <n> PRs mergeable …`, and the grown `judge` item), and `judge <cr>`'s last
  `next:` line. Captured as text into `evidence/` from the unit tests' prepared records (a pytest run with
  `-s` printing the lines, or the CLI on a record prepared under `work/scratch`), plus the scenario's
  `stack` unit transcript lines of the new checks.
- Technique: `just test` (in-process, prepared state, injected `now`), `just scenario --unit stack`
  (backdated `events.jsonl`), then `just check`, `just eval-dry-run`, the pipeline's
  `just scenario (ubuntu-latest)` and the local Windows long gate `scenario`.
- Cannot be shown: a real Foreman acting on the lines (behavioural, the next batch's record), and the Chief
  of Staff's wake (out of scope: `stack-overdue-wake`).
