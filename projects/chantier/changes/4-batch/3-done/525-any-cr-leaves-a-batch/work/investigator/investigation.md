# CR-525 investigation (base b600ec4f, worktree untouched)

Paths: `S` = `skills/chantier/scripts/cli/src/chantier`, `T` = `skills/chantier/scripts/cli/tests`,
`R` = `skills/chantier/references`, all from the worktree root. `Lx` = line at b600ec4f.
Line numbers come from reading and search; confirm each before editing.
Bare names: `rails*.py`, `stack*.py`, `history.py`, `gate_queue.py` sit in `S/`; `moveout.py`, `stages.py` in `S/lifecycle/`;
`due.py`, `steps.py`, `words.py`, `now_next.py`, `state_line.py`, `ready_line.py`, `judge_words.py`, `advice.py` in `S/status/`; other command modules (`carry.py`, `came_back.py`, `closing.py`, `facts.py`, `opening.py`, `delivery.py`, `driver*.py`, `release.py`, `orders*.py`, `forge_stack*.py`) in `S/commands/`.

## 0. Smallest change

- Add one shared "ended" set (with a new status `abandoned`), per-release fields on `CrEntry`, and release predicates; move every literal test to them.
- Drive the order of a stack or series from each release's own `after`; every consumer of `chain`/`order` then follows.
- Add the refusals, the `abandon` order, the `carries` mark and its `ship` rail, the "do not merge" and "held for grant" words.
- No new git write, no new forge call, no new command besides `order abandon`. `hooks/` and `types/` need no code change (section H).

## A. Shared definitions first

| Item | Where today | Do |
| --- | --- | --- |
| Ended set | `S/core/waits.py` L34, `S/rails.py` L24, `S/status/words.py` L21 (three copies); `S/board/overview.py` L15; web `js/model/semantics.js` L7; `scenario/run_scenario.py` L72 | One definition low in `core/`, with `abandoned`; others import or mirror it |
| New status | `CrEntry.status` is a free str, `S/core/records.py` L98 (no enum, no schema enum) | `abandoned` (recommended over `cancelled` + flag, which reads dropped everywhere) |
| Entry fields | `records.py` is at the 400-line cap; `ReleaseGrant` L173-179; `BatchRecord.release` L246 | New module for grant, amount, recorded actions, abandonment words, `carries`; fields on `CrEntry` (L114-161) |
| Legacy grant | live batch-32: `release` = {autonomous 0, fixes false, published 0, cr CR-524} | Accessor: entry grant, else `d.release` when `d.release.cr == cr`; move on first write; never break the old shape (session runs the CLI live) |
| Predicates | none | `finished` (released, gone, abandoned), `started` (`orders_release._started` L27-30), `acted`, `running` (started, not finished), `grant_allows_merge` (autonomous > published), `fix_apart` (its `fix_for` release in the batch and unfinished), `held_back`, `marked` |
| Placement | `stacks.chain` L38-54: key `(kind=="release", order)` | One total order over all CRs: a CR sits under the first release (add order) whose waits hold it, else above the last; `chain` filters it |
| Placement stability | CR-524 order 10 waits for CR-525 order 11: raw `order` is wrong | Compute from every release entry's waits (finished too) or renumber `order`; open releases only would flip two built CRs when a release finishes. Test it |

## B. Order of work

1. A (statuses, fields, legacy accessor, predicates).
2. Rails and placement: `rails.py`, `stacks.py`, `stack_chain.py`, `rails_release.py`, `orders_merged.py`.
3. Orders: add releases, `after` + split check, drop, `abandon`, `leave_batch` lapse, come back, `cancel`, `release.py` refusals.
4. Grant and budget per release.
5. Marks: write, `ship` rail, out-of-draft refusal, no start on marked, formerly.json.
6. Words: do not merge, held for grant, re-ask, restack (`stack_words.py`, `ready_line.py`, `judge_words.py`, `due.py`).
7. `forge-stack` both forges. 8. Stack waiver per part. 9. Status, views, history, board, web, TUI. 10. Close, retro.
11. Tests, scenario, cards, docs, brief-byte caps.

## C. Every ended-CR test (found by search)

| Kind | Sites (`S/` unless said) |
| --- | --- |
| Import `ENDED` | `board/crs.py` L18,39; `commands/driver_checks.py` L30,47; `commands/facts.py` L38,94; `commands/forge_stack_gh.py` L19,175; `opening.py` L43,149,155; `commands/orders_apply.py` L33,195; `orders_hold.py` L12,45; `orders_merged.py` L16,25; `orders_release.py` L10,68,80; `orders_reorder.py` L7,65; `orders_waive.py` L11,70; `leftover.py` L9,51; `core/waits.py` L107; `rails_release.py` L67; `stack_apart.py` L71; `status/steps.py` L9,62; `status/views.py` L31,349; `stack_chain.py` L24,36; `stacks.py` L66,115,133; `rails.py` many |
| Literal `merged`/`cancelled` | `stacks.py` L49; `rails.py` L150; `commands/batch_status_rows.py` L100; `batch_status_since.py` L84,90-92; `came_back.py` L61; `carry.py` L60; `closing.py` L168,171; `delivery.py` L196; `driver.py` L318; `endpause.py` L80; `forge_stack_apart.py` L75; `intake.py` L207; `opening.py` L79-80,119; `orders_after.py` L64; `orders_apply.py` L100; `orders_drop.py` L37,39,63; `orders_merged.py` L31,33; `orders_release.py` L36; `release.py` L133,135,141,145; `board/history_page.py` L145; `hub/batch_prs.py` L65; `status/state_line.py` L14; `evals/kit/audit.py` L915 (C14) |
| Open/live sets (check each) | `access.py` L130,144; `activity.py` L43,64; `closing.py` L89-92; `conflicts.py` L146,157; `driver.py` L150-156,230,301; `judge.py` L46,76; `take_checks.py` L32; `orders.py` L225; `status/gate.py` L96; `status/words.py` L66; `rails.py` L171 (met set) |
| Not affected | `core/leases.py` `ENDED` (lease), `core/endblockers.py` |
| Needs its own event | `core/cr_times.py` L16-37; `board/times.py` L13-30 (order merged/drop end a CR) |

## D. Single-release and single-grant sites

| What | Sites |
| --- | --- |
| `record.release` / `ReleaseGrant` | `core/records.py` L173,246; `rails_release.py` L12,54,102,111,127,153; `commands/crs.py` L21,266 (`grant_line` L266-278); `facts.py` L214-218; `opening.py` L188-228,311; `commands/opening_record.py` L42-95; `orders_apply.py` L55-58,72-78,164,175-190; `orders_release.py` L13-14,45; `commands/release.py` L55; `status/ready_line.py` L128; `declare/release.py` L13,25 |
| Release helpers (callers) | `release_waits_for_all` opening L144/228, orders_release L47/71; `check_release_open` orders_apply L74; `join_release` L78; `release_cr` L55/164/175/190; `release_merged` L127; `chains_kept` orders_reorder L20/70, park L118; `release_holds` orders_apply L233; `next_merge` `gate_queue.py` L77; `series_predecessor` board/crs L58, stacks L225/318, rails L173; `top_cr` driver_checks L38, stacks L313; `stack_top` orders_waive L50, stacks L88/95/100; `open_ids` orders_merged L35, orders_apply L197; `release_retro_line` `close_archive.py` L150 |
| `kind` release/fix tests | board/crs L125; history_page L150; batch_status_rows L65; carry L98; driver L313-314; driver_checks L39,47,328; facts L192,214,224; forge_stack L100; forge_stack_gh L174; history L150; hub/batch_prs L52; opening L113,126,149,183-184,225; orders_after L57,83; orders_apply L82,121; orders_drop L41; orders_hold L24,30; orders_merged L35,69; orders_release L36,68,80; orders_reorder L65; orders_waive L37,70; park L38,113,117; rails L66,143,149,168,265-283; release L40; stack_chain L22,27; stack_shape L31; stack_words L28; stacks L50,53,68,77,116,124,259,312,352; status/advice L156; due L97,132; steps L62; words L50,194 |
| `chain()` consumers | `commands/forge_base.py` L20; `push.py` L65; `core/leases.py` L108; `judge.py` L60; `judge_words.py` L53-61; board/crs L52,103,151; facts L357,384; forge_stack L61,107; rails_release L186; `stack_shape.py` L16-45; `stack_words.py` L30,64,148; orders_waive L22,37; chain_check L74; orders_merged L71; delivery L311,353; stacks L142,182,209,252,361; due L87,131 |

## E. Map per specification section

### 1. Any CR leaves

| Rule | Where |
| --- | --- |
| Kind refusal goes | `commands/orders_drop.py` `drop` L32-69, refusal L41-46 |
| Working release with open PR refused | same, before `check_drop_free` L47; "working" = `LIVE` (`records.py` about L357) |
| Working, no PR | existing early return L55-61; `commands/release.py` `cancel` L115-155; `lifecycle/moveout.py` `leave_batch` L163-172 ends the lease |
| PR close/draft words, apart | `moveout.pr_clause` L148-160; `forge_stack_apart.dropped` L68-77 |
| formerly.json | only `moveout.move_out_cr` L111-125 writes it; see 3 |
| Fixes stop holding | `rails.pending_fixes` L235-237; `check_take` L283-289 |
| Help | `declare/orders.py` L10-53; `commands/orders.py` `DROP_USAGE` L256, `_drop_folder` L267 |

### 2. Acted, stays or abandoned; marks

| Rule | Where / how |
| --- | --- |
| Record the action | `rails_release.release_go` L93 (log `release-go` result go), `release_merged` L30-42, `release.py` published L54-62 (event `release-published`) |
| Old records | derive from `merged_pr`, legacy `published > 0` for `d.release.cr`, those events (rails see only the record: pass events or derive on first read/write) |
| `drop`, `cancel` refuse | `orders_drop.drop`; `release.cancel` L115-155, whose L135-140 text suggests `order drop` |
| `release start/go/published` refuse left, leaving (`left_to` set), abandoned | `release.release` L23-65 (kind L39-41, lease checked only when LIVE L42-44) |
| `order abandon` | `orders.py` `ORDER_KINDS` L34, `_check_args` L39-67 (L63), `_ordered` L311-352 (`w.ended` L340-341); `orders_apply` `CR_ORDERS` L43, `HANDLERS` L264-281; body in a new module (size caps) |
| Name clash | `chantier abandon <folder>` exists (`commands/intake.py` L114-130); help and cards must keep the two apart |
| Folder to `3-done` | `lifecycle/stages.done_cr` L227-244 sets `merged_at`, writes delivery.md: write a sibling; `archive_name` L274-282 uses `merged_at` |
| Last CR ends batch | `commands/endpause.py` `end_of_batch` L66-109; `rails.all_merged` L218-219; texts L60,77,86,97 |
| Way-out lines | `closing.py` `_close_target` L106-134 (L122-127), `pause` L89-93; `leftover.way_back` L57-74; `rails_idle.py` L34,45 |
| Keep branch/worktree | `closing._kept` L182-196 (moved_to only: add abandoned); `_to_remove` L162-179; cleanup L80 already merged only |
| Mark written | `drop` and abandon: open started CRs above (chain, series, or `start_on` the branch), held/parked too; working release at drop time; no recorded head = no mark; heads from entry and `ship` events (`release_merged` and `reopen` unset `head`) |
| Mark rail | `delivery.ship` L235-284, beside `_refuse_foreign` L262 / `chain_check.refuse_off_chain` L32-66 (call L264); `carry` names there mean long-gate carry (`carry.py`, event at L279): name events apart |
| Marked not mergeable | `stack_words` `_ready_word` L49-58, `ready_word` L84; `ready_line._line` L85-99; `judge_words.ask_text` L82-108; board/crs `to_review` L141; `delivery._check_out_of_draft` L347-371; `forge_stack_shared.draft_checks` L24-49 |
| Nothing built on it | `rails.waits_for` L161-178; `stacks.start_on_for` L214-230 and `_start_candidate` |
| Restack owed | `status/due.py` `_restacks` L120-138 |
| Mark follows | `came_back.py` `Formerly` L22-30, `came_back` L33-52 (optional keys), `reopen` L88-103; `moveout` L111-125; `joining.py` `join_cr` L82-126 (fresh branch drops it); merge `orders_apply._merged` L114-128 |

### 3. Lapse and return

| Rule | Where / how |
| --- | --- |
| Lapse on leave and abandon | `moveout.leave_batch` L163-172 (a working drop defers it to `cancel`): approvals `records.py` L126, procedure L125, grant, count, amount |
| Lapsed notes | writers `orders_apply` L168 `approved:`, L210 `procedure:`, `commands/waits.py` (`wait:`); reader `facts._status_lines` L236; cards `release-merged.md` L4, `release-take.md` |
| `reopen` clears | `came_back.reopen` L88-103 today KEEPS `fix_for`, `approvals`, `procedure` |
| Removed from every release's `after`, then joins as new | `joining.join_cr` (`came_back` L90, `reopen` L108) |
| Former release only as release | `join_cr` before any move; `orders_apply._add` L52-85; `opening._open_crs` L217-231 |
| GAP: kind in formerly.json | a trashed CR gets none (`stages.trash_cr` L264-271); `intake.restore` L176-213 writes none: a restored release would come back ordinary. Write it on the trash route for a release (check effect on number and branch reuse via `holds` L55-66) |
| Orphan fix is ordinary | every `kind == "fix"` site of D via one predicate; board row `kind` (`board/crs.py` L125) should follow so the web needs no logic |
| Waits follow | "stops being a fix" (leave, abandon) adds it to not-started releases; a returning release pulls its fixes out of other releases' waits |

### 4. Several releases

| Rule | Where / how |
| --- | --- |
| Accept more | `orders_release.add_release` L33-61 (refusal L36-42; `record.release` L45; text L53-55) |
| `approve/grant/confirm/--fix-for` | `release_cr` L13-19 (single choke point): any unfinished release, else name the open ones |
| Remove `check_release_open` | L79-87; caller `orders_apply` L74 |
| Arriving CR joins waits | rewrite `opening.release_waits_for_all` L144-161 (adds one CR to not-started releases); new release waits all unfinished, earlier releases included; `join_release` L64-76 voids each gaining release's procedure |
| `order after <release>` | `orders_after._checked` L51-66 (L57-61), `after` L81-106 (L83-87; queued only L88-93; `check_cycles` L97-101); earlier release not removable, later never added |
| Split-dependency check | new, used by `after` (release and queued CR, answer 23) and by every join; `opening.check_cycles` L164-179 does not cover it |
| Messages "waits for every other CR" | `opening._dependency` L113-118; `orders_after` L57-61 |
| One at a time | `rails.waits_for` L161-178 picks the met set from the WAITER (L162-176): make it per (waiter, dependency): a release dependency is met only when finished; `check_take` L271-282 text |
| Rails read own waits | `release_go` L66-74; `orders_merged.open_ids` L22-26 + `check_merged` L29-40; `orders_apply._confirm` L195-197; `rails._check_no_held` L292-302; `driver_checks.check_release_branch` L34-70 |
| Do not merge while running | words as in 2; `delivery._check_out_of_draft`; `draft_checks` |
| Ask again | `due.py` `_handed_back` L69-74, `_asked` L77-82, `_judges` L85-106: floor = latest of ready hand-back, end of each holding release, mark-clearing ship, `pr-draft draft=False`; new `next` note `release done: <release>` for the stack driver |

### 5. Per-release grant and budget

| Rule | Where |
| --- | --- |
| Field move | D, first row; `crs.grant_line` |
| `open` | `opening_record.release_grant` L42-60, `new_record` L63-96, `opening.open_batch` about L303 |
| `budget=` no longer sets the batch | `orders_apply._grant` L173-185 (L177-178) |
| Grant needs either budget | `rails_release.check_grant` L153-158; help `declare/opening.py` L16 |
| Spent amount (release + fixes `cost_usd`) | `rails.check_take` L264 area, `check_round` L305-317, `release_go` L59-61, `fix_go` L97-105, `check_granted_fix` L108-121 (count `MAX_GRANTED_FIXES` L18); words `release._answer` L72-76; exit 5 |
| Refresh | `batch_status.refresh_for_check` L125-136 returns early on L130 without a batch budget; `cost_usd` set at L149; callers driver L189,227, release L36, orders L321 |
| Shown | facts L214-218; `opening._brief_text` L203; `ready_line.batch_line` L117-136 (L128-135) |

### 6. Merge under a grant

| Rule | Where |
| --- | --- |
| Held draft word | `stack_words` `draft_waited` L126-157, `draft_clause` L160-177 ("its turn" L171-172), `draft_waits` L180-185; `driver._record_ready` L328-370, `_ready_lines` L373-381 |
| Release PR opened draft; stack driver keeps it | cards `release-driver.md` L11, `stack-driver.md`, `handback-gate-draft.md` |
| forge-stack silent | `draft_checks` L44-49; rebuild asks `forge_stack.py` L225-240, `forge_stack_gitlab.py` L205-213 (also L140) |
| "You merge what is under, from PR n" | `forge_stack_shared.mergeable` L52-61, `ready_tail` L64-88; outputs `orders_apply._grant`, `orders_release.add_release` L48-61, `ready_line.batch_line`, `release_go` refusal L66-74; cards listed in spec |
| `release go`, `order merged` | read no draft state: no change; `stack --draft` exists (`delivery` L322-344) |

### 7. Stack and series

| Rule | Where |
| --- | --- |
| Order | `stacks.chain` L38-54 (empty in series); merged_pr release leaves it |
| Series predecessor | `rails.series_predecessor` L140-153 (excludes release/fix L143,149; L150 literal), `waits_for`; `stacks.start_on_for` L224-226, `start_base` L317-320; `stack_chain.chain_below` L12-39 (L22,27); `opening.check_series_order` L122-132 |
| Next merge | `stacks.next_merge` L106-119 (L116) |
| Release base and branch | `stacks.top_cr` L57-71, `start_base` L312-314, `stack_base` L352-353; `check_release_branch` L34-70 (waited CRs only) |
| Merged release restack | `orders_apply._merged` L121-128: read `chain_above` BEFORE `release_merged`; `orders_merged.chain_above` L65-75 drops release at L69 |
| `stack <crs>` refusal | `delivery.stack` L287-319, `_check_place` L374-388 (`after` only) |
| Reorder, park, unhold | `orders_reorder` L20-74; `orders_apply._mode` L218-254; `park.place_on_top` L105-129; `orders_hold` L96-98 |
| Due | `_restacks` L132 compares raw `order` (and `kind == "release"`): use placement; `_judges` L97-105: pieces under the lowest unfinished release, minus held-back and marked |
| forge-stack check 5 | `forge_stack` `_plan` L45-84 (L66-68), `_row` L87-102, `_checks` L309-335 (L329-334), `_show` L359-381; gitlab `_check_5` L119-123, `_lines` L126-143, make L183-213; gh `unstack_rows` L168-189; `forge_stack_apart` L18-77; "release on top" shared L86-87 |

### 8. Long gate per part

| Rule | Where |
| --- | --- |
| Per part | `stacks.stack_top` L74-77, `waived_gate` L80-89, `validating_cr` L92-95, `validated_ids` L98-103 |
| MISSED by spec | `commands/judge.py` L60 `local_gate_clause(chain(d)[-1], …)`: use the part tops |
| Lines | `orders_waive` `USAGE` L14, `waive_stack` L28-54; `orders_apply` L81-84; readers facts L240-250,289, driver_checks L305-307, `status/gate.py` L104-107, `advice.py` L83 |
| Cards and rules | spec list; `AGENTS.md` long-gate bullet |

### 9. Web board (and the abandoned state elsewhere)

| Item | Where |
| --- | --- |
| Order | `semantics.js` `chain` L54-60, `mergeOrder` L97-108, `prLists` L111-118, `placeOf` L121-128, `baseOf` L71-89; file 297/300 lines. Cheapest: server sends one rank per CR (row has `after`, `order`, `pr_merged` already), web sorts by it |
| Server | `board/crs.py` `_open_after` L37-39, `base_of` L48-63 (L57-60), `_row` L100-143 (`chain_place`), `merge_order` L146-154 (does not put release last today) |
| Strings | `i18n/en.js` L123,125,127,226 and `fr.js` L123,125,127,227; `en-mr.js`/`fr-mr.js` L25,27,29; `batch-pr-card.js` L6-30,81; `batch-prs.js` L4,14; `en.js`/`fr.js` at 300 lines: new keys in `en-batch.js`/`fr-batch.js`, same keys both |
| French clash | `fr-history.js` L12,23,27 "abandonnee(s)" means DROPPED: pick distinct words |
| Abandoned look | `semantics.js` `CLOSED` L7, `STATE_ORDER` L8-17; `ui/parts.js` L22-25,29-30,60-69; `ui/icons.js` about L43-63; `css/components/chip.css` L132-260 (284/300); `css/tokens.css`; `views/batch-graph.js` L33-108; `batch-gantt.js` L76-102; `batch-head.js` L41; `batch-kanban.js` L4; `model/columns.js` L28; `model/history.js` L56; `views/costs.js` L94; `model/receipt.js` L58; `history-filter.js`, `history.js`, `batch-timecards.js` L43-44, `home-batch.js` L10; `DESIGN.md` L57-66, L352-370 |
| TUI | `clients/tui/model.py` L266-273; `parts.py` `STATE_COLOURS` L12-22 |
| Words | `status/words.py` `step` L48-49 (reads "Merged"), `icon` L157 (KeyError), `label` L160-177, L187-196; `now_next.py` L65-78; `state_line.py` L14; `batch_status_since.py` L90-92 |
| Views | `status/views.py` `_done_rows` L318-328 and `_past` L254-295 list every `3-done` folder: abandoned would show under Merged and in `merged_total`; `dashboard_view` L349,369-374 |
| Board history/hub | `board/history_page.py` L88 drops unknown results, L145-153; `overview.py` open PRs L33-62; `prs.py` L28,105,227-244,341; `state.py` L146,192,267; `dashboard_records.py` L58-59; `hub/batch_prs.py` L44-65 |

### 10. Close, retro

| Item | Where |
| --- | --- |
| Close passes | `closing.pause` L74-103, `_held` L137-150, `_closing` L227-269; `rails_idle.py`; `endpause` L72 |
| Record and Completion table | `history.py` `cr_entry` L44-66 (L49,53: non-merged reads dropped/trash), `close_record` L69-92, `close_markdown` L155-185 (one `release`) |
| Retro | `history.release_retro_line` L146-152 (first only) -> list |

### 11. Cards and docs saying old rules

| Where | Lines / files |
| --- | --- |
| Cards | `concepts.md` L6,9,39,55,57,63; `foreman.md` L3; `release-driver.md` L11; `stack-driver.md` L3,33; `chief-of-staff.md` L26 (abandon/restore on the user's word); also `release-template.md`, `pr-template.md`, `status-layout.md`, `hosts/claude-code.md`, `topics.json`, `demo-explorer.md` L7 |
| Topics, old release rules | `order-verbs-p1` L6; `order-drop` L3,6; `chain` L3-4; `delivery-time-p1` L4-5; `merge-series-stack-p2` L4; `merge-under-grant` L3; `merge-stack-ready-p1` L4; `release-chief-p1` L4, `-p2` L4; `release-chief-auto-p2` L3; `refusals-to-say-p1` L5, `-p2` L3; `stack-hold` L7; `trouble-gate` L6; `where-cr-goes` L7; `direct-mode-accept-p2` L3; `batch-close-p2` L4; `merge-recorded` L4 |
| Topics to read through | `release-chief-auto-p1`, `-approve-*`, `-after-*`, `release-merged/take/ship/stale/evidence/notes/tag/thread`, `refusals-to-say-more`, `hold`, `drop`, `merge-words-p1`, `ready-asks`, `retake`, `retake-notes`, `stack-drop/changes/joins/checks/make/run/takes` |
| "stack's top" (section 8) | `batch-plan-mode-p1` L3, `batch-plan-show-p2` L4, `ci` L9, `conflicts-local-gate` L3-6, `delivery-time-p1` L5, `demo-p2` L3, `handback-gate-draft` L6, `local-gate` L4, `long-gate-waiver` L5, `merge-gaps-p2` L7, `merge-stack-ready-p1` L4 `-p2` L3, `order-verbs-p2` L9, `stack-asks` L4, `stack-gate` L1,3, `stack-changes` L6, `stack-hold` L3,8, `stack-joins` L6, `stack-make` L3,7, `stack-run` L3 |
| Docs | `AGENTS.md` long-gate bullet, end-of-batch command lists, "merged or cancelled"; `CONTRIBUTING.md` L153,450-451,464; `README.md` L111,116,310; `docs/use-cases-foreman.md` L59,132-135,157,160-161; `use-cases-direct.md` L120; `batch-modes-texts.md` L3,103; `batch-modes.svg` L136; `batch-pace.svg` L168,171; check `cr-lifecycle*`, `release-driver*` texts/svg; `protective-rules.md` A13/B13 L45, P5 L66, L72, P6/D7 L76, B10 L77, B12 L86, B21 L87; `evals/SCORECARD.md` L44 and C2; `evals/claude-planted/RUNBOOK.md` L28,74,102; `evals/full/RUNBOOK.md` L71 (not in spec). Leave `evals/results/*`, `docs/release-notes/*` |
| CLI strings | `carry.py` L47; `endpause` L60,77,86,97; `forge_stack_shared` L87; `opening.py` L116,139,145 (`_release_tag` L135-141); `orders_after` L86; `orders_drop` L44; `orders_hold` L29; `orders_merged` L38; `orders_release` L40,53; `release.py` L24; `declare/forge_stack.py` L16, `declare/opening.py` L16, `declare/orders.py` L51; `stacks.py` L108,352; `batch_status_rows` L123,128; `rails.py` L77,163,276,288; `rails_idle` L34,45; `rails_release` L47; `board/overview.py` L35 |
| Card tests | new topic needs a `topics.json` entry (`test_help_topics`); floor words and no gone card names (`test_card_homes`, `test_card_names`); `test_brief_bytes.py` caps are tight (release-driver 10500, stack-driver 10300, foreman 22600, chief-of-staff 24400): expect to raise them |

## F. Tests that will break or need a look

| Test (`T/`) | Why |
| --- | --- |
| `test_order_drop_to.py` | L47-58 trash-only goes; L139-168, L201-224 (cr_entry, `_to_remove`, `_kept`) |
| `test_stack_hold.py` | `held_stack` L53-60 release has no `after`; L277-282 expects "CR-1, CR-2, CR-3 not merged or cancelled": add `after`; L273 literal |
| other hand-built releases | no `after` now means waits for nothing: search fixtures with `kind: release` |
| `test_ready_line.py` | L19, L215-224 (`ReleaseGrant`, grant clause text) |
| `test_spend_check.py` | L28-66 legacy grant (not in spec's list); `test_rail_refusals.py` L313-330: both must still pass |
| `test_batch_end.py` | L67-99 add abandon to the end cases; L131-199 (a drop of a merged_pr release is now refused) |
| `test_park*.py`, `test_hold_live*.py` | `test_park` L42-183; `test_park_close` L25-98; `test_park_back` L27,48; `test_hold_live` L91-97; `_stack` L127-144 |
| order and chain | `test_stack_base` L226-341; `test_stack_chain` L197-382; `test_stack_due` L41; `test_stack_shape` L44-88; `test_place_base` L84 |
| `test_open_empty_batch` L81-83, `test_external_archive` L167-184, `test_board_history` L201-350, `test_board_prs_release` L21-32, `test_board_graph_arrows` L92 | texts, history rows, web order |
| New cases | answer 23 in `test_order_after.py` (world A, B, C) |
| Limits | `test_code_targets`: 400 lines/file, 50/function, no import cycle; JS 300, CSS 300. ruff complexity 10, 5 args; mypy strict. At cap: records 400, driver 400, config 400, watch 400, facts 396, journal 395, delivery 388, stacks 387, views 386, forge_stack 381, orders 369: split before adding |

Scenario `scenario/run_scenario.py` (CI long gate must pass it):

| Part | Lines |
| --- | --- |
| Scripted Foreman | L72, L893-934; L912,919 read `d["release"]` grant: read the entry |
| `release` unit | L9514-9705; L9620-9633 relies on grant `budget=` then `order budget` |
| `granted_fixes`, `release_last` | L9708-9900; L9793-9796 batch grant dict; L9804-9808 and L9848-9864 expect removed refusals |
| `release_on_stack` | L9939-10184 (L10005-10012 ready word under a grant; L10015-10017 goes) |
| Other | "the release on top" L8131,8806,8962,9076; ready words about L10969-11004; `release_merge_on_approval` L11205-11229; `scenario/README.md` L227-298, L642-658 |

## G. Running the checks (from the worktree; recipes in `justfile`)

| Command | What | Time (not run by me) |
| --- | --- | --- |
| `just test [path]` | `uv run --locked --group dev pytest -q -n auto --dist worksteal` | local Windows full run 150-300 s in batch logs; AGENTS.md's 18.5 s figure is stale |
| `just check` | `lint` (ruff format+check, mypy, `uv lock --check`, biome) + `test` + `release-notes` | CI ubuntu about 1.5 min, windows about 8 min; local lint not measured |
| `just eval-dry-run` | `evals/kit/dry_run.py`, no model, no network; offline lock needs a warm uv cache (`uv lock --refresh --dry-run --directory evals/kit/sandbox`) | CI ubuntu about 1m40; local not measured |
| scenario | `uv run --locked python scenario/run_scenario.py [--unit U] [--jobs N]` | local gate WAIVED here (O-40): do not run; CI ubuntu 6-8 min must be green; local record 754-781 s |
| `just mod` | claude plugin validate + test | owed if H applies |

## H. hooks/, types/, STATUS.json

| Question | Verdict |
| --- | --- |
| Code change in `hooks/`, `types/` | None needed: state is a string (`types/index.d.ts` L25-26,81-84); pane shows labels (`hooks/register.tsx` L200-203), appends unknown count keys (L138-146), groups only live CRs (L1208-1215), past state raw (L1167-1179) |
| Condition | `abandoned` in the ended set (so not in dashboard `crs`, `views.py` L349) and excluded from "Merged (n of total)" (`register.tsx` L1430-1434; fix in `views.py` L318-339) |
| STATUS.json | Values the pane shows change (count and label `abandoned`): treat spec Evidence as triggered: `just mod`, plus a real-session pane screenshot at PR head, else Known gaps "no screenshot of the pane from a real session" |

## I. Risks

| Risk | Note |
| --- | --- |
| Live batch-32 | CLI runs live from main after merge: old `release` grant, release `order` below a waited CR, 515/522/523 merged, 516-521 cancelled, CR gate waivers. Keep a fixture of that shape |
| Mixed builds | a board server of an older build ignores new fields (`extra="allow"`); `abandoned` would KeyError in old `words.icon` until restarted |
| Value derived from the old single budget | scenario budget steps, `release._answer`, `check_budget` callers, `ready_line` clause, cards (`grant budget=`); a CR with no `cost_usd` counts 0, as unpriced spend does for the batch |
| Derived from "release is last" | chain sort, `top_cr`, `next_merge`, `_restacks`, `_judges`, forge check 5, `ready_tail`, web `rank`, strings, scenario |
| Derived from "ended = merged or cancelled" | section C; web and eval audit keep their own copies |
| Derived from "one release" | grant line, batch brief, retro line, forge check 5, `history.close_markdown` |
| Merged release leaves chain | anything reading its place after `release_merged` finds none; its later attempt's PR is outside the chain |
| Carries rail | git unreadable must refuse `ship` with "fetch and ship again", but never block `drop`/`abandon` (write from the record only); rewritten patches escape (say it in cards) |
| Leaving release | `left_to` set must already refuse `release go`; marks written at drop time, lapse at `leave_batch` |
| Size | very large diff against 400/300-line caps; split modules first or lint fails late |
| Unproved | no forge fake refuses a draft merge (`scenario/fake_gh.py`, `fake_glab.py`, `evals/kit/forge.py`, `sandbox_forge.py`): Known gaps, cards say unproved for GitHub and GitLab |

## J. Questions only the user can answer

None found. Open points above (status name, words, icon, formerly.json on the trash route, placement storage) are the coder's to decide inside the specification.

## K. Evidence plan

| Kind of change | Before / after | How |
| --- | --- | --- |
| CLI behaviour | `order drop <release> --note ready` and a second `order add --release` refused at b600ec4f, accepted after | in-process tests of spec Evidence (both outputs asserted) |
| Rules by answer 19-24 | the spec's table: one test and one card line each | pytest names listed in the PR |
| Old records | legacy grant read and written back; acted release refused | test on a batch-32-shaped record |
| Gates | `just check`, `just eval-dry-run` at the pushed head; CI `just scenario (ubuntu-latest)` green; waiver follow-up `long-gate-after-any-cr-leaves` | command outputs, CI link |
| Web order and words | tests reading shipped web files | `test_board_prs_release.py`, `test_board_graph_arrows.py`; no screenshot required by project rules |
| Pane | `just mod`; screenshot captioned with 7-char head SHA, no username or home path | else the Known gaps line of H |
| Cannot show | forge refusing a draft merge (GitHub, GitLab); local Windows scenario | Known gaps |
