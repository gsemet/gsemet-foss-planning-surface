# CR-530 investigation: any CR that leaves a batch leaves nothing behind in the stack

Read in the worktree `batch-33-CR-530` at `2b677586` (main `5776b305` + CR-528). Paths are under
`skills/chantier/scripts/cli/src/chantier/` unless they say otherwise. Read only; no check was run.

## Files and entry points

| File | What is there today | What changes |
| --- | --- | --- |
| `commands/orders_drop.py` `drop` (l. 66-98) | `_apart_line` computes `dependents(...)` then `held`/`parked` are unset; then `marked = carries.mark(b, c) if c.kind == "release" else []`; `release_gone` and `carries.route(..., f"to {to}")` | drop the kind test; compute `deps = dependents(b.record.crs, c, b.record.mode)` once, before the unset, pass it to `_apart_line` and to `mark`; `_apart_line` keeps its head and drops its tail when `mark` marked at least one of `deps` (so `mark` must run before the line is built, or the line is built from `deps` + `marked` after). `release_gone` stays release-only. |
| `commands/carries.py` `mark`, `above`, `route`, `_stack_route`, `_series_route`, `recorded_heads` | `mark` returns `[]` outside `ORDERED`; `above` = ranked-above or `start_on == r.branch`, open, `has_started`, not `fix_apart` | `mark(b, r, deps=())`: keep the merged/no-head early return; the mode test moves into the rule-1 branch only. Rule 1 (ORDERED): `above` as today. Rule 2 (every mode): open, started, not `fix_apart`, `r.id in x.after`. Rule 3: `deps` filtered by open + `has_started` + not `fix_apart`. Union, de-duplicated, in `ranked`/`order` order. `route`: parallel = the series notes without the `series, bottom up: ` prefix (today a parallel batch falls into `_series_route`, prefix included). Docstrings say "CR" for the mark. |
| `commands/release_rail.py` `cleared_marks`, `_release_refs`, `_holds` | `below = under_without(d, c, marked(c), landed)`; refusal `was abandoned` / `left the batch` already neutral | parallel branch: `below` = open `after` CRs of `c` other than the leaving id, then the leaving CR's open `after` CRs that do not carry that mark; `on` = first with a PR, `base` = default branch when none. `under_without` reads `ranked`, and `in_order` does not filter by mode, so today in a parallel batch it returns every lower-`order` open CR (too wide): the new branch is needed. `below` is computed once for all marks, but the leaving CR differs per mark: compute per mark in the parallel case. Rename `_release_refs` / docstrings to CR words. |
| `commands/delivery.py` `ship` (l. 258-275) | calls `cleared_marks`, `unset("carries")` on success | unchanged |
| `core/release_records.py` `Carry` | field `release` | docstring only; key stays |
| `core/releases.py` `marked` (l. 73), `has_started`, `fix_apart`, `ranked` | reader | docstring of `marked` only |
| `stack_words.py` `held_reason` (l. 26), `draft_waits` (l. 204); `rails.py` `_unmet_word`, `_met`; `stacks.py` `start_on_for`, `_start_candidate`, `stacked_on`, `under_without`; `status/due.py` l. 87; `status/release_due.py` `marked_restacks` (l. 124) | read any mark by id | docstrings only ("release" -> "CR"); `marked_restacks` already words a parallel/series note `rebase: <id> dropped` |
| `commands/orders_abandon.py` | `carries.mark(b, c)` before `held`/`parked` unset | pass `dependents(...)` too (rule 3 applies to a release: spec section 1, "Consequence for a release"); else unchanged |
| `commands/release.py` `cancel` (l. 147) | writes no mark | unchanged; test only |
| `commands/came_back.py`, `lifecycle/moveout.py` `_record_origin` | carry `carries` through `formerly.json` | unchanged; docstring at moveout l. 123 says "releases" |
| `stack_apart.py` `dependents` | open non-apart CRs whose `apart_owner` is `c` (via `rails.candidates`: series `start_on` owner, then `after`) | unchanged; must be read while `c` is still apart |

Cards (`skills/chantier/references/topics/`): `stack-drop.md` l. 3 (the `rebase: <cr> dropped` and
"ask the Chief of Staff once" sentences) and l. 4 (release dropped or abandoned); `retake-notes.md`
l. 4-5; `drop.md` (the `<crs> carry <release>'s changes` line); `order-drop.md` l. 9;
`docs/protective-rules.md` row R2 (l. 27). Read each at the rebased head: the base is CR-528's
branch, which does not hold the batch's card CRs (CR-516 to CR-519, CR-524) yet.

## Smallest change

1. `carries.mark(b, r, deps)` with the three rules; `orders_drop.drop` calls it for every kind, with
   `deps` read before the unset; `orders_abandon.abandon` passes `deps` too.
2. `_apart_line(d, c, to, deps, marked)`: no tail when `set(deps) & set(marked)`.
3. `carries.route`: a parallel branch with no prefix.
4. `release_rail.cleared_marks`: a parallel `below`, per mark.
5. Docstrings and card sentences; no new command, field or migration.

## Risks

- Existing tests whose assertions this flips:
  - `tests/test_release_carries.py::test_the_drop_of_another_cr_marks_nothing` (to remove, per spec).
  - `test_no_cr_is_marked_when_nothing_of_the_release_is_under_it` parallel cases: C and D are
    joined with no `depends`, so rule 2 does not fire; they stay green.
  - `test_hold_live.py::test_the_drop_of_a_held_cr_names_who_waited_with_it`,
    `test_park_back.py::test_dropping_a_parked_cr_frees_its_dependent_...`,
    `test_park.py::test_dropping_a_parked_cr_names_its_dependents_...`: the dropped CR has no
    recorded head (no `head`, no `ship`/`push` event), so no mark and the tail stays. A new test
    gives it a head (or a `ship` event) for the marked case.
  - `test_order_drop_to.py::test_a_release_or_fix_cr_leaves_the_batch_for_any_destination`: a fix
    with a head now marks too; check whether its CRs above have started.
- Over-marking by rule 1 when the leaving CR is held or parked in a stack or series: every started
  CR above it in `ranked` order is marked, though `leave_stack_starts` already moved non-dependents
  off its branch. The spec accepts it (cleared by the next clean `ship`), but such a CR reads
  `do not merge` until re-shipped; say so in Known gaps if it shows.
- `fix_apart` reads `is_leaving(r)` through `left_to`; `mark` runs before `left_to` is set, so a
  fix of the leaving release stays apart and unmarked (as today). Keep the call order.
- `cleared_marks` refuses on the first mark held and clears all marks at once (`unset("carries")`
  in `ship`): "each cleared on its own" means each checked on its own; a two-mark test must show a
  refusal naming the one still held, then both cleared.
- `route`'s `turn the PR ... back to draft` lines and `drop`'s `pr_clause` line (`if w.clause and
  (direct or marked)`) now print for ordinary drops with marks; check the order of lines the
  existing stack/series assertions read (`out[0]` in the scenario's section 5 is the
  `[chief-of-staff→foreman]` line and does not change).
- `scenario/run_scenario.py` drops CRs in several places (section 5 l. 1472, `drop_then_cancel`
  at l. 4669, 5564, 6134, 6233, 6745, 6925, 7896-7897, 10432). Any drop of a CR with a recorded
  head and a started CR above it (stack, series) or naming it in `after` now marks and adds lines;
  a later "ready to merge" check on that CR would read `do not merge`. The long gate is waived for
  this CR (validated by CR-543), so the first run that shows it is CR-543's: run
  `just scenario` locally once if time allows.
- No value or size that other code measures from changes; the `Carry.release` key is kept.

## Questions only the user can answer

None. Spec "Points taken for the owner" settles the open ones.

## Evidence plan

- Kind of change: CLI behaviour (record and printed lines) and card text; nothing visual, no pane
  field (`just mod` and the screenshot are not owed).
- Before / after: the output of `order drop <ordinary cr> --note ready` on a stack with a started
  CR above it (before: `dropped ...` only; after: `<c> carry <cr>'s changes: do not merge them
  until it is out` and the route), the `status` `handed back:` line (`do not merge: carries <cr>'s
  changes`), and a refused then accepted `ship`: captured by the tests, in-process.
- Technique: `pytest` in `skills/chantier/scripts/cli/tests/`, extending
  - `test_release_carries.py`: `world(..., kind="release"|"ordinary")` (ordinary: `open_batch`
    A, B, then `join` C, D, B patched `ready` with `pr`/`head`), parametrize the first test and the
    working-CR test over kind x mode x destination; the middle-of-three case; the never-shipped and
    merged-PR cases; the come-back test widened to an ordinary CR; the two-marks case;
  - `test_release_rail.py`: `stood_on_a_release` with the middle CR ordinary, plus an
    `as_parallel(w)` helper (mode `parallel`, C's `after` = [B]) for the parallel refusal/clear,
    and the case where B waited for a kept A (A's commits excused);
  - `test_hold_live.py` / `test_park_back.py`: a dropped held/parked CR with a head and a started
    dependent: the dependent carries the mark, the line keeps its head and has no tail, the route
    prints once;
  - `test_order_drop_to.py`: `cancel` after the drop of a working marked CR keeps the mark, prints
    no second route;
  - `test_card_homes.py` / `test_card_names.py` read the edited cards and R2's quotes.
  Then `just check` and `just eval-dry-run` in the worktree, and `just test` time within its 30 s
  allowance.
- What cannot be shown: a real forge drafting a PR, and a commit rewritten in a conflict (another
  patch, out of scope); the long gate is waived (CR-543).
