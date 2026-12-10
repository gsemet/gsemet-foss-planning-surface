# CR-590 investigation: finish a CR that opens no PR, and archive it

Base read: branch `chantier/batch-34/cr-590-finish-a-cr-that-opens-no-pr-and-archive` at 99d463eb, clean.
Spec: `03-change-spec.md` (final, no open question). Read only; nothing was run against the code.

Paths: `cli/` = `skills/chantier/scripts/cli/src/chantier/`; `tests/` = `skills/chantier/scripts/cli/tests/`;
`web/` = `cli/clients/web/`; `refs/` = `skills/chantier/references/`. Line numbers are at 99d463eb;
`~` means approximate.

## 0. Smallest change, in short

1. New ended state `done` (`cli/core/ended.py`: `ENDED` = merged, cancelled, abandoned). Most
   `not in ENDED` readers then follow by themselves. Readers that compare the literal `"merged"`
   or fall through to a default do not (section E).
2. One new sub-record on `CrEntry` (`cli/core/records.py`), say `no_pr`: checked head, verdict,
   older VERIFIED head, own commits, CRs above, recorded PR link, release/fix warnings, then the
   user's words and the acceptance time. Records keep unknown keys and write only set keys.
3. One predicate "ready or done with no PR", next to `rails.apart` (89), meaning "holds no place".
4. One word funnel: `cli/stack_words.py` `_ready_word` (73) returns `findings ready` first.
5. Two commands' worth of code: `handback --no-pr`, `order accept`; one flag pair `triage --done --note`.

Design traps:

- Do NOT store the checked head in `c.head`. `c.head` drives `gate_owed`, `verdict_owed`
  (`cli/status/ready_line.py` 64, 75), `carries.recorded_heads`/`mark`, `_foreign_crs`,
  `check_release_branch`, the gate views. `c.head` and `c.pr` may already be set by an earlier
  `ship`; the new state must not depend on their absence.
- Clear the sub-record on take back (`cli/commands/driver.py` `_record_take` 148) and on
  `handback ... blocked`, or a re-worked CR stays "no PR".
- `done` already means other things: stage `3-done`, order kind `done` (`order done`),
  `OrderRecord.done`, `board/prs.py` `DONE=("merged","closed")`, the TUI count `done` (= merged).
- `cli/status/judge_words.py` `word_of` (24) and `cli/status/due.py` `_judges` (~98-120) build a
  key with `word.replace(" ","-").lower()`. A word `findings ready NOT VERIFIED` gives a key that
  `rails_release.readiness_key` (192, `CR_READINESS` 188) does not know. Keep the key
  `findings-ready` and carry the qualifier apart.
- Many readers default a ready CR to "PR in draft" (`ready_word(...) or PR_IN_DRAFT`, web
  `READY_STATE[...] ?? 'draft'`, `status/words.notify`) or file it under "Ready to merge" (pane).

## A. `handback <cr> ready <note> --no-pr --lease <n>`

| Where | What |
|---|---|
| `cli/declare/driver.py` ~80-100 | add `--no-pr` to the handback parser |
| `cli/commands/driver.py` `handback` 252, `_handback_locked` 265 | the new branch goes after the held, parked and lease checks and BEFORE the release branch (`prepared = c.kind=="release" and bool(c.pr)`, the released path, and the `if not c.pr: raise` line) |
| `cli/commands/driver.py` `_record_ready` 313, `_ready_lines` 358 | `_ready_lines` takes `ready_word(...) or PR_IN_DRAFT`: needs the findings line |
| `cli/commands/driver_checks.py` `handback_args` 77, `handback_blocked` 125, `handback_refusals` 278, `live_cr` 329 | do not call `handback_refusals` (pushed, gate, verdict, PR text); refuse only dirty/untracked files plus the usual ones. A blocked CR with a Driver recorded is accepted |
| `cli/commands/crs.py` `cr_worktree` 46, `short_head` 61, `dirty_files` 66, `judged_verdict` 125, `last_verdict` 256, `last_verdict_head` 262 | head, dirty list, verdict at head and the older VERIFIED head |
| `cli/commands/delivery.py` `verdict` 46 | already works with no `ship` (records at worktree head; VERIFIED needs `Head: <SHA>` in `work/verify.md`) |
| `cli/commands/next_lines.py` handback 51, `cli/status/advice.py` `handed_back` 176 | the `next:` line and the `handed back:` facts (verdict, number of commits, CRs above, PR) |

Own commits: commits of the worktree head not in the remote default branch nor in a CR below (CRs
under it in stack/series, and CRs it depends on); each with short SHA, subject, branch. "CR above
holding them": by its recorded head or local branch. All warnings, never refusals; never read or
close the PR. `carries.recorded_heads`/`above` (`cli/commands/carries.py`) and `stack_chain.chain_below`
(13) are the existing helpers for "below/above".

Release CR: `--no-pr` gets section A plus the warning naming `handback <cr> ready <release link or
tag>` without `--no-pr`. Fix CR: a warning naming the release (it will stop waiting; no code fixed).

Judge: `cli/commands/judge.py` ~79, `cli/status/judge_words.py` `ask_text` 83 (returns None on
`stack_open(d,c)`: a no-PR CR must get its ask in a stack batch too), `local_gate_clause` 34, the
DECIDE text says "the merge is the user's" (needs the acceptance wording). Record only, no git/forge.
`cli/rails_release.py` `CR_READINESS` 188, `STACK_READINESS` 189, `readiness_key` 192,
`shape_refusal` 205, `check_shape` 219, `record_ask` 261.

## B. `order accept <cr> --note "<words>"`, cleanup, close, history

Command:

- `cli/declare/orders.py`: kind `accept`; update the kind and `--note` help.
- `cli/commands/orders_apply.py`: `CR_ORDERS` ~47-58, `_need_note` 60, `HANDLERS` (just above
  `apply_order` 306). A new module (`orders_accept.py`) is the cleanest home.
- `cli/commands/orders.py`: `_check_args` 39, `_check_own` 82 (only `merged` and `add --fix-for`
  take `--epoch`, so `accept --epoch` is refused already; the note is required), `_ordered` 311
  (`stop_before_merge` is for `merged` only; `if w.ended: end_of_batch` covers the last CR).
- Output: verdict and warnings again, then the relay line. `next_lines.py` order 58
  (`if args.kind not in ("merged","done")`).
- `cli/commands/orders_merged.py` `check_merged` 29: refuse a `done` CR (as cancelled/abandoned)
  and a no-PR CR with no recorded PR, naming `order accept`; with a PR it stays as today.
- `cli/rails_release.py` `merge_done` 24-39 is the model (`done_cr`, clear the agent if the lease
  ended, set status). `fix_go` 118: a no-PR fix must answer "no" naming `order accept`
  (`cli/commands/release.py` `_answer` 103); today it says "only a ready fix merges" when not ready.
- `done` must be refused by `release.cancel` (147, refuses merged and abandoned) and
  `orders_drop._check_drop` (31).
- `orders_drop.drop` (72) calls `carries.mark` (53): do not mark CRs above for a no-PR CR.

Folder and files:

- `cli/lifecycle/stages.py` `done_cr` 228-251: moves to `3-done`, sets `merged_at` (do not reuse
  it for a done CR: readers at `board/crs.py` 143, `core/cr_times.py` 20-21, `stages.py` 246/295/312,
  `status/views.py` 314), writes `delivery.md` only on an external surface today. A done CR needs
  `delivery.md` in BOTH modes, and its `check_publish` list must include it.
- `stages.py` `_delivery` 282-297: add the done form: `- Result: done without a PR`, the time,
  `- Archive in the PR: no (no PR)`, the words, `- PR: none` or the link "recorded, not delivered by
  this CR", the verdict, the warnings trace. `cli/core/repo.py` ~178 parses
  `Archive in the PR: yes|no`; `cli/plugin_files.py` `archive_path` 180 must give none.
- `stages.py` `archive_name` 309 (`when = cr.merged_at` ~312): stamp with the acceptance time.
- `drop_links` 268 removes the links. `cli/core/cr_times.py` `ended` ~17 needs a `done` branch.

Cleanup and close:

- `cli/commands/tidy.py` `_cleanup` 21, `clean_merged` 43 (`c.status=="merged"`) and the `KEPT`
  text: include `done`; keep BOTH worktree and branch when the hand-back recorded own commits or
  the branch head differs from the recorded one. Test before any removal; `cleanup:` + `kept:` lines.
- `cli/commands/closing.py`: `_to_remove` 188 (`!= "merged": continue`; never a kept one),
  `_kept` 208, `_closing` 251 (own `kept` line), `close` 304.
- `cli/commands/close_archive.py`: `preview` 68, `done_lines` 89, `_final_pages` 165,
  `archive_and_delete` 241 (uses `archive_name`).
- `cli/history.py`: `last_closed_text` 26 (count done apart), `cr_entry` 53
  (`result = c.status if c.status in {"merged",ABANDONED} else "dropped"`: add done; `pr` None),
  `_fate` 78, `table_lines` 159 (Completion: `done`, PR `-`), `_abandoned_lines` 178 (model for
  the words under the table), `close_markdown` 216.

## C. `triage <item> --done --note "<text>"|@<file>`

- `cli/declare/intake.py` `_register_triage_choices` 45: `--done` in the exclusive group, plus `--note`.
- `cli/commands/intake.py`: `triage` 89-112 (`chosen` list, `TRIAGE_USAGE` in `lifecycle/stages.py`);
  `abandon` 114-130 is the model (stage check, `changes_lock`, `ensure_unclaimed` (`stages.py` 194),
  `move_directory`, `running_batch.clear_mark` 90, `write_dashboard`); `file_cr` 59 has the `@file`
  reading (`utf-8-sig`).
- Allowed: `1-inbox`, `2-backlog/P1..P4`, `3-ready` (QA folder included), no spec required. Refuse
  empty note, CR of a batch, claimed item: one line each with the way out; a refusal changes nothing.
  `ensure_unclaimed` skips ENDED CRs: check that "CR of a batch" is still refused for an ended one.
- Destination `5-archives/<YYMMDD-HHMM>-<slug>/` (a former batch CR keeps its number), plus
  `delivery.md`. No branch or worktree is touched, no batch record.
- Warnings (PR link, branch with commits not in the remote default; none for a missing branch):
  sources are `formerly.json` (`lifecycle/moveout.py` `_record_origin`: cr, batch, kind, branch,
  worktree, pr, ...) or the open batch record; an item restored from trash may have only the
  "formerly CR-n of batch-NN" line (`remember_cr`): check local `chantier/batch-NN/cr-n-*`.
- Edge: `lifecycle/layout_check.py` (~149-160) errors on an archive slug that claims the `outside-` form.
  `delivery.md` is already in `CR_FILES`.

## D. Kept findings

No code. Cards only: one `file` per kept finding, the item naming the CR (number or slug) and the
path inside its folder, never the archive path. The Chief of Staff lists findings after `order accept`
or `triage --done`.

## E. Readers of ended / merged / ready

### E1. A ready no-PR CR holds no place (it is NOT ended: ENDED does not cover it, even with a PR)

| File | Reader |
|---|---|
| `cli/stacks.py` | `in_order` 50 (feeds chain 67, top_cr 96, next_merge, forming, standing, stack_due, stack_parts, stack_shape, stack_upkeep, release_due, chain_above, `push --unit stack`, forge-stack, stack_rows, judge `stack_open`); `_open_after` ~125 (must skip it, else `start_base` starts a CR on its branch); `start_on_for` 212, `_open_pred` ~236, `_start_owner` ~245, `stack_base` 345 |
| `cli/stack_chain.py` `chain_below` 13; `cli/stack_parts.py` `merge_from` 60 | check they go through `in_order` |
| `cli/stack_apart.py` | `refuse_out_of_stack` 29 (add the refusal), `held_lines` 114 |
| `cli/rails.py` | `series_predecessor` 143 (~158 filter: skip it and done), `base_owner` 134, `out_of_order` 115 |
| `cli/board/crs.py` | `_open_after` 38, `base_of` 49, `_series_under` 66, `merge_order` 160 |
| `cli/commands/driver_checks.py` `check_release_branch` 37 | skips ENDED and non-change, then refuses `not x.head`: skip no-PR |
| `cli/commands/delivery.py` | `_foreign_crs` 189 (else `ship` above refuses), `stack` 293, `_check_out_of_draft` 354 |
| `cli/commands/forge_stack_gh.py` `unstack_rows` 169 and the GitLab twin; `forge_stack_apart.py` `dropped` 70; `forge_stack.py` `_row` 93 and `_rows`/state words; `forge_stack_shared.py` ~30-55 | never list it, even with a PR |
| `cli/commands/conflicts.py` 146, 157 | no merge-tree pair with it |
| `cli/commands/orders_hold.py` `_check_holdable` 21 | a ready CR in a stack can be held today: refuse for no-PR |
| `cli/stack_words.py` | `held_reason` 26, `_forge_case` 58, `_out_of_draft` 42 (exclude), `_ready_word` 73 (the funnel), `ready_word` 109, `draft_waited` 151, `draft_clause` 185, `state_word` 230 |

Unchanged on purpose: dependents are met as for any ready CR (`rails._met` 177); a release waits for
it as for any CR (`_met`: ready or ended in stack/series, ended in parallel). `_met` line 185 is
`c.status in {"ready","merged"}`: add `done`, or a dependent of a done CR is never freed.

### E2. `done` is ended (literal or default readers)

| File | Reader |
|---|---|
| `cli/core/ended.py` | add `DONE`, add to `ENDED` |
| `cli/commands/opening.py` | `archived_merged` 71-88 reads `STATUS.json` state and assumes merged on error: read `delivery.md` too (an item closed by `triage --done` has no STATUS.json, or a stale one); `_dependency` 107 (~123 `dep.status=="merged"`) |
| `cli/status/words.py` | `step` 45-55 (default reads "Merged"), `severity` 66, `READY_ICON` ~148, `icon` 151, `label` 164, `state_label` 184, `notify` 196-205 (else "PR in draft") |
| `cli/status/now_next.py` | `now_next` 47, ready branch 63, the step dict (add Done) |
| `cli/status/ready_line.py` | `owed` 87, `_line` 103 (`or PR_IN_DRAFT`, "no PR yet", long-gate tail, "`help merge`"), `ready_lines` 131, `batch_line` 153 |
| `cli/status/due.py` | `_free` 83, `_stack_pieces` 88, `_judges` 98, `_orders` 135 |
| `cli/status/steps.py` | `step_entries` 23, `AHEAD=("Shipped","Handed back")` (no Shipped for no-PR), an accept step |
| `cli/status/gate.py` ~96 | `status in {"ready","merged"}` |
| `cli/status/views.py` | `_past` 255-300 (archive list is the "merged" list; only skips abandoned: a done CR and a `triage --done` folder would show as merged, and `merged_total` counts folders: read `delivery.md`), `_merged_row` 303, `_done_rows` 324 (skips only abandoned in `3-done`), `_batch_merged` 336, `batch_figures` 347 (counts), `dashboard_view` 358-397 (a done CR leaves `active` rows, so the pane needs a done list like `merged`) |
| `cli/status/figures.py` `COUNT_ORDER` 19; `cli/status/state_line.py` `ORDER` 14; `cli/status/write.py` `write_final_pages` 47 | counts and pages |
| `cli/commands/batch_status_since.py` ~86-91; `batch_status.py` 230; `batch_status_rows.py` `_cr_row`, `_seen_lines` | `status`: count done; verdict, commits, CRs above, PR for a findings-ready CR |
| `cli/commands/facts.py` | `state_word` ~183, base ~54-57 and ~279, ~132-139 archive rule |
| `cli/core/releases.py` (marked 73, waited_open 84), `core/waits.py` ~105, `rails.pending_fixes` 291, `all_merged` 262, `rails_idle.py` 54, `orders_abandon/reorder/after`, `leftover.py`, `access.py`, `activity.py` | follow ENDED; `all_merged` and `rails_idle` deserve one check each |
| `cli/board/times.py` | `ENDING_ORDERS` (add accept), `_state_after` 21 (handback ready gives "draft"), the `ended and status=="merged"` test |

### E3. PR readers: a done CR's PR is not read, not an interest, not "open"

| File | Reader |
|---|---|
| `cli/hub/batch_prs.py` | `state_of` 59 (every CR with a PR link): exclude done and no-PR; covers `events_of` 83 and `collect` 112. `to_read` 78, `hub/lines.py` ~172, `watch_net.py` ~90, `hub/journal.py` `seen_merged` ~190 follow |
| `cli/board/prs.py` | `why_not` 100 (a done CR whose PR is merged reads "merged, not recorded"), `_in_order` 219, `_closed_rows` 227 (filters on `pr` only) |
| `cli/board/overview.py` `open_prs` 34 | `CLOSED=ENDED`; a ready no-PR CR with a PR is listed as an open PR |
| `cli/board/crs.py` `_row` 111-159 | state, label, readiness, severity, pr, merged_at, times, to_review |
| `cli/board/state.py` `project_line` 252, ~193 | merged count and totals |
| `cli/board/history_page.py` | ~29 `ENDING`, `_closed_cr` 87 (`result not in {merged,dropped,abandoned}: return`), `_running` 122 (non-merged reads dropped), `_counts` 216 (`counts[key] += 1`: KeyError unless the new key is added) |
| `cli/board/dashboard_records.py` `merged_of` 58; `dashboard_page.py` `_held` 43; `dashboard_spend.py` `_per_cr` 130 | done is not merged, and not dropped |

`cli/costs/` has no state reader. `validate` (`lifecycle/layout_check.py`) must raise no finding on a
done CR in `3-done` or `5-archives` (test it).

### E4. Web board (read `web/DESIGN.md` first, keep it true; FR and EN)

- `DESIGN.md`: Rules 9, Tokens 91, state tokens 138-162, 381/393 "Finished (merged, cancelled,
  abandoned)", 420, 433-435 (abandoned: own word, queued colour: the model), 505-526 History, 552
  (no new colour or component), 594. `tests/test_board_design.py` guards the tokens.
- `js/model/semantics.js`: `CLOSED` 6, `STATE_ORDER` 7-16, `isOpen` 20, `openPr` 24, `READY_STATE` 35,
  `READY_WORDS` 36, `vstate` 37-40 (unknown readiness shows "draft"), `mergedAt` 53, `toReview` 97+,
  PR columns 114-129 (a ready no-PR CR with a PR would sit in drafts).
- `js/model/history.js` 8, 50-56 (unknown result becomes cancelled); `receipt.js` 58, 112-113;
  `events.js` 40-47 (add accept); `js/core/router.js` 17, `store.js` 32; `js/ui/parts.js` 61, `ui/picker.js` 63.
- `js/views/`: batch-gantt 102, batch-graph 41/72/94, batch-timecards 43-44, batch 77, costs 95,
  costs-history 20, costs-receipt 36, dashboard-tiles 68-72, history-filter 8-11, history-view 12-14,
  history 28/90/143, home-batch 10-23, home-backlog 46-47 (`last_merged`), overview 35, prs-row 10-75, prs 29.
- CSS: `components/chip.css` 147-252, `views/batch-gantt.css` 86-103, `views/batch-graph.css` 131-148,
  `components/card.css` 191/276, `tokens.css` 54-74.
- i18n: `fr.js`/`en.js` (state.*, ev.merged ~176), `*-batch.js` (state.abandoned ~4), `*-history.js`,
  `*-dashboard.js` ~30-40, `*-prs.js`, `*-costs.js`.
- Out of scope: the History page's source (`triage --done` items show in the dashboard archives only);
  no button or drag.

### E5. Live TUI and CR board pane

- `cli/clients/tui/model.py` ~262-272 (`done` count = state merged: include done); `parts.py` 11-22
  (colours mirror tokens.css, `COUNT_COLOURS`); `times.py` 86-103; `ready.py` ~80-106 (CRs to review).
- `hooks/register.tsx`: `Group` 41, `COUNT_ORDER` 137, `countsText` 139-145, `perMerged` 153-157,
  `isWaiting` 190-193, groups 1261-1270 (every ready CR sits under "Ready to merge": findings need
  their own title; add a Done group), 1279, 1285, `index.merged` fold 1498-1499.
- `types/index.d.ts` 31, 63-64, 82, 126-127. `hooks/register.test.tsx` 815-845, 1608, 1630-1735.

## F. Cards and AGENTS.md

| File | Change |
|---|---|
| `refs/cr-driver.md` (14, 28), `refs/topics/cr-handback.md` | no-PR CR: Verifier as usual, `--no-pr`, findings in the CR folder, no commit expected, the note says why each warning stands |
| `refs/verifier.md` | verdict with no pushed head (minimal) |
| `refs/release-driver.md` (3, 8, 13, 27), release topics (`release-end.md` 8, `release-take.md`) | the two ways to end with no PR; a done CR has nothing to ship; a done fix is no longer waited, nothing fixed |
| `refs/spec-writer.md` or `topics/spec-writer-extras.md` | an analysis or QA spec says it opens no PR |
| `refs/concepts.md` (5-8, 18, 39, 47, 51, 57, 63, 71) | status done, "findings ready", two new ways to the archive |
| `topics/order-verbs.md` (7, 10), Chief of Staff and Foreman cards or topics (`chief-of-staff.md` 16, `foreman.md` 21-26, `merge-words.md`, `batch-close.md`, `cleanup.md`, `direct-mode-accept.md`, `drop.md`, `where-cr-goes.md`) | the ask, acceptance, kept findings, warnings shown before acceptance; no session closes a PR or deletes a branch on its own |
| `refs/griller-skill.md` 35, `topics/grill-backlog.md` | offer `triage --done`; the board Griller never runs it |
| `refs/status-layout.md` (17, 27 legend, 59, 76) | new word and icon |
| `topics/` also naming ended states | `batch-pause.md` 3, `handback-other.md`, `refusals-to-say.md` 8, `retro.md` 3, `chain.md` 5, `direct-mode-epoch.md` 3, `refs/topics.json` ~568 |
| `AGENTS.md` | ~48 and ~70-74 (cleanup covers merged and done, kept when own commits recorded or made after; `order accept` among the commands ending the last CR); ~177 and ~203 (ended lists gain done); ~281 if `next:` lines change |

Size guards (measured values that move with card growth):

- `tests/test_brief_bytes.py` 36-55 `BRIEF_BYTES`: cr-driver 8300, release-driver 7700,
  stack-driver 7900, verifier 6400, spec-writer 3100, griller 5700, chief-of-staff 10100,
  foreman 7100. Put the rare case in a topic.
- `tests/test_help_topics.py` 27-70 `_FIGURES`: a grown topic changes its figure in the same PR
  (spec-writer-extras 1314, cr-handback 1891, order-verbs 2625, release-end 1150, cleanup 1531,
  where-cr-goes 1586, grill-backlog 2123, direct-mode-accept 2250, merge-words 2242,
  batch-close 2438, handback-other 5180, merge 1668, retro 4589).
- A new topic needs a `refs/topics.json` entry (`{"readings","roles","trigger"}`), a file and a figure.
- `agents/` and `com.github.copilot/agents/` need no change unless a role body changes.

## G. Docs and diagrams

Prose: `docs/planning-folder.md` (22, 31, 49, 96-97, 109), `planning-modes.md` (13, 50),
`use-cases-foreman.md` (109, 122, 124), `use-cases-direct.md` (67, 80), `use-cases.md` 35,
`tutorial-claude-code.md` 188-194, `web-board.md` (40, 44, 54, 81, 106, 116-118, 245), `boards.md` 29,
`forge-connectors.md` 31, `protective-rules.md` (optional), `CONTRIBUTING.md` (105, 155).
`docs/demo` and release notes stay.

Five SVGs, each with its `<desc>` and its `*-texts.md`; keep CR-583's drawing (dba3be3a, 5beaa48d);
same visual language, text inside its box, no overlap. No test checks SVG content.

| Diagram | Places that become false or incomplete |
|---|---|
| `batch-lifecycle.svg` | desc 3 (merged or dropped; "merged, cancelled or abandoned"; "merged CRs' worktrees"; "close moves each merged CR"), text 69-70, 116-117; `batch-lifecycle-texts.md` 3 |
| `cr-folder-lifecycle.svg` | desc 3 (3-done on `order merged`; delivery.md "the PR and the merge time"), boxes ~120, ~181, ~211; add the direct inbox/backlog/ready to `5-archives` way and findings back to intake |
| `cr-lifecycle.svg` | desc 3 (already says some CRs give no PR), box 269 "3-done/ on order merged", 295, 308-309, 336 |
| `cr-lifecycle-simple.svg` | desc 3, 75, 81 |
| `cr-lifecycle-line.svg` | viewBox 1000x290, ten steps in one line (desc 3, text 64, 70): the findings branch is the hardest layout; plan time and a render check |

## Tests and scenario

Tests (few, parametrized, prepared state, in-process). Helpers: `tests/batch_helpers.py`
(`prepared` 37, `record` 64, `write_record` 76, `open_batch` 87, `open_bare` 118), `conftest.py`,
`stack_world.stack_of`.

- Refusals: a new parametrized file or `test_rail_refusals.py`, `test_gate_waiver_handback.py`:
  each refusal of `handback --no-pr`, `order accept`, `order merged` on no-PR, `release go` on a
  no-PR fix, `triage --done`; a refusal changes nothing.
- Readers: `test_batch_end.py` (74 cleanup and pause, 113 held Driver, 240 leftovers),
  `test_triage_moves.py` (29), `test_judge.py`, `test_ask_readiness.py` (26 `readiness_key`),
  `test_ready_line.py`, `test_next_advice.py`, `test_status_since.py`,
  `test_opening_and_restore.py` (dependency met with no STATUS.json), `test_forge_hub.py` (not an
  interest), `test_board_prs.py`, `test_board_history.py`, `test_validate.py`, `test_external_archive.py`.
- Guards likely to trip: `test_store_command_table.py` (78-151, command table),
  `test_near_misses.py` ~190, `test_doc_pages.py` (docs naming commands), `test_card_homes.py`,
  `test_card_names.py`, `test_board_design.py`, the two size tests above.
- Time budget: `just test` has a ceiling (AGENTS.md); prefer parametrizing over new fixtures.

Scenario (`scenario/run_scenario.py`, units at 85-132, case registry ~12958-13012; helpers `World`
356, `open_pr` 605, `Foreman` 691, `start_driver` 1012, `commit` 1028, `ship` 1050, `prepare_cr`
1074, `check` 201). Add cases to existing units (a new unit needs the user's word); raise a unit's
budget literal if needed.

| Accepted path | Unit, near |
|---|---|
| handback, accept, `3-done`, close, `5-archives`, delivery.md, `result: done`, Completion table; cleanup removes; keeps (own commits; head moved); close lists neither as leftover; `last closed:` | `direct` or `parallel` (`close_batch` 5991) |
| warnings: no verdict, NOT VERIFIED, own commits, CR above holding, recorded PR | `gates` (`handback_proofs` 7372) or `stack` |
| no-PR CR out of the chain, holds no PR above in draft | `stack` (`stack_batch` 8202) |
| release CR and fix CR warnings; release with no release PR unchanged | `release` (`release` 9717, `release_last` 9985) |
| `triage --done` from the inbox, and on an item with a PR and an unmerged branch | `direct` or `series-deps` (`changes_tree` 10676) |
| external surface: archive and delivery.md | `surface-board` (`external_surface` 12246) |

Each case gets a bullet ending `(unit: <name>)` in `scenario/README.md` (Coverage from 76, "Adding a
case" 741-759; guarded by `test_scenario_coverage.py`). Refusals go to pytest, not the scenario. A
check that guards a card, topic or diagram reads it at the head under test.

## Suggested coder passes (one PR, successive commits)

1. Core: `ENDED` + `DONE`, the sub-record, `handback --no-pr`, `order accept`, the `order merged` /
   `release go` / `cancel` / `drop` / `hold` refusals, `delivery.md`, `done_cr`, archive name,
   cleanup, close, history, `triage --done`, `archived_merged` and `_met`. With their refusal tests.
2. Place and words: E1 (the one predicate), the word funnel, judge and the ask keys, `status`,
   STATUS pages, E2. With reader tests.
3. Boards: E3, then web (DESIGN.md first, FR+EN), TUI, pane + types + `register.test.tsx` (`just mod`).
4. Scenario cases and README bullets.
5. Cards, topics, size figures, AGENTS.md, docs, five SVGs and their texts.

Adding `done` to `ENDED` in pass 1 leaves the literal readers wrong until pass 3: fine inside one PR,
not a head to hand back. Workers run `just check-changed origin/main`; the Driver runs `just check`.

## Risks

1. Safety of cleanup: a wrong keep test removes the only copy of a commit. Test before any removal,
   no `--force`, cover own commits and moved head.
2. A missed reader shows a done CR as merged (counts, History, dashboard, `merged_total`, cost per
   merged CR) or as dropped. After coding, grep again for `== "merged"`, `!= "merged"`,
   `'merged'`, `PR_IN_DRAFT`, `ENDED` and check each against E.
3. A missed E1 reader makes `ship`, `forge-stack` or a release branch check refuse CRs above, or
   starts a CR on the findings CR's branch.
4. Size: this is the widest part of the CR (web, pane, SVGs); card byte caps and test time can trip.
5. "Guide, do not constrain": only the refusals the spec lists; everything else is a warning.

Choices left to the implementer (not user questions; name them in the PR): the colour of `done` on
web, TUI and pane (DESIGN.md forbids a new colour; abandoned borrows queued); the icon and legend
for `findings ready`; the pane group titles; whether a findings-ready CR counts in "Waiting for you"
(suggested yes: it waits for the user's acceptance; the spec is silent).

## Questions only the user can answer

None.

## Evidence plan

Kind of change: CLI behaviour (new state and commands), generated files, two boards and a pane,
cards, docs, diagrams.

| What | Before | After | Technique |
|---|---|---|---|
| `handback --no-pr`, `order accept` | `ready` refused without a PR; `accept` is no order kind | command output with verdict, warnings, relay and `cleanup:`/`kept:` lines | scenario case on its sandbox; quote the output |
| Refusals and readers | none | pytest names and result | `just check-changed` per pass, `just check` at the pushed head (3 OS in CI) |
| Archive | no done form | `delivery.md`, `5-archives/<stamp>-...`, batch `.json`/`.md` Completion table, in-project and external surface | generated files from the scenario |
| `triage --done` | no such flag | output with warnings and the archived folder | scenario case |
| Eval kit | - | `just eval-dry-run` green at the pushed head (CLI `src/` changed) | local |
| Long gate | - | `just scenario (ubuntu-latest)` green at the PR head; local `chantier gate <cr> scenario` if this CR tops its part of the stack (AGENTS.md) | CI and gate |
| Web board | done and findings-ready not drawn | seen on a real board in French and English, screenshots with no username or home folder | a sandbox batch served from the PR head; the user's board is not restarted |
| Pane | same | `just mod`, plus one screenshot from a real Claude Code session at the PR head captioned with its 7-character SHA; else the Known gaps line "no screenshot of the pane from a real session" | AGENTS.md rule |
| Diagrams | five SVGs at the base | each parses as XML, rendered in a browser and looked at, one image each in the PR Deliverables | local render |
| Cards, docs | - | size and doc tests; read of the changed text at head | pytest |

Cannot be shown: behaviour on a real forge for a recorded PR (chantier never reads or closes it; the
sandbox forge stands in); whether agents follow the new card text (no host matrix; only the cards'
text is checked); macOS and Linux runs outside CI.
