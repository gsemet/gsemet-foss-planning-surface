# CR-541 rebase conflicts

Replayed c04d0681 onto `chantier/batch-33/cr-547-wake-the-steering-session-when-a-batch-p` (33365024)
with `git rebase --onto <base> d67855b8`; new head bdb9e99f.

## docs/costs.md (T3 Code spend)

- Base: T3 Code spend is measured (Claude-provider threads read through T3 Code's store, others `unknown`).
- CR-541: "On T3 Code the cost is not measured yet: `cost` refuses ...".
- Choice: the base's text, which matches the code (`commands/cost/t3rows.py`, `closing.py::_close_cost`).

## docs/web-board.md, the signal paragraph

- Base: "once per batch, CR and PR", "at most one line per batch, CR, PR and landed-or-not", the watcher's `prs.get` sentence.
- CR-541: `config@1` written for each key whose effective value a save changes (agent, model, escalation, both limits).
- Choice: the base's paragraph with CR-541's `config@1` sentence (AGENTS.md says the same of `config.put`).

## docs/web-board.md, Configuration

- Base: the single role-table paragraph and the new **Fallback models** paragraph (fallback lists now shown and edited).
- CR-541: the three tabs line (Models, Timing, Limits), then its Models paragraph saying the page "does not show or edit a host's `fallback` list yet".
- Choice: CR-541's tabs line and Models paragraph, then the base's Fallback models paragraph under it; in the Models
  paragraph the "not shown yet" sentence is replaced by the base's apply rule (agent/model at the next batch, fallback
  list from the next agent start) and `/chantier:configure` now "sets the models and the fallback lists". Checked
  against `clients/web/js/views/config.js` (tabs `timing`/`limits`, `fallbackBlock` under each host table).

## Left uncommitted for the stack driver

Outside the conflicts, CR-541's own text still said T3 Code cost is not measured; the base contradicts it:
- `docs/planning-folder.md`: `close` on T3 Code now "shows `Spent: unknown: <cause>`" for a steering thread it cannot read, the record keeping the cause beside a null cost.
- `docs/use-cases.md`: same, one sentence.

The phone-usable board and the project/plan paths in the pane and on the web Home: nothing in CR-541's text contradicts them.

## Fast gate

`just check` in the worktree at bdb9e99f with the two uncommitted edits: exit 0, 3359 passed, 39 skipped
(log: `work/scratch/check-rebase.log`).
