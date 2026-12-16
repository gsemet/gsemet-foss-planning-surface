# Investigation CR-642 surface-slots

Paths under `skills/chantier/scripts/cli/src/chantier/` unless stated. The spec's file list matches the code; nothing found contradicts it.

## Entry points found

- Slot count: `rails.held(d)` (working CRs + open QA orders), `slot_free`, `check_slot` (rails.py 51-67); `check_take` calls `check_slot` only when `c.status != "working"` (the resume case is already skipped).
- Take chain: `commands/take_checks.check_take_all` (refuse_held, refuse_parked_waiting, `check_take`, lease, release branch, publish) is called by `commands/driver.py:203` (`take`) and `commands/access.py:127` (`claim`). Put `check_surface` right after `check_take`, skipped for `working` and `take stack` (stack take is not in `check_take_all`'s path; verify at `driver.py`).
- `order qa`: `commands/orders.py:116` `check_slot(b.record, "a QA driver")`.
- `take` line: `commands/driver.py:214`. `status` slots line: `commands/batch_status_rows.py:116`, `status/ready_line.py:214`, `status/state_line.py:30`. Due list: `status/due.py:73` (`_takes`). `commands/next_advice.chief_view`.
- Board state: `board/state.py:128` (`slots`), `:131` (`timeline(events, d.crs)`); dashboard `status/views.py:380`.
- Other projects' batches: `core/surface_batches._one` (reads `batch.json` through `SurfaceStore`, no lock); `core/repo.surface_projects`, `repo.surface_root`, `repo.external`. Reuse its reading for the surface count.
- Save hook: `core/batch.py` `__exit__` -> `after_save` (warns on stderr, never undoes). `lifecycle/session.RenderedBatch.after_save` is the place; it only sees the record after, so the "held fell" test needs the held count captured at `__enter__` (or a before/after pair) in `Batch`; `_events` is available to tell the freeing event (`take`/`handback`/...).
- Config: layers in `playbook/layers.py` (surface, surface project, repository already labelled); `playbook/limits.py` reads `LIMIT_KEYS` per layer; `limits_check.LIMIT_KEYS`; `defaults_check.py`; `config.py` `_KEYED`. Write path: `playbook/edit.py` (Target is the project file only), `edit_write.edit_surface_file`, `edit_views`, `board/config_api.py`.
- Journal: `hub/schemas.py` + `hub/schemas.json`, `hub/watch_lines.FOREMAN_TYPES` (line 165), read in `hub/watch_reads.py:55`. `config@1` lines with `old`/`new` already exist for limits (read for the limit history).
- Timeline: `board/times.timeline(events, crs)` (docstring says nothing but times/kinds leave it); `open` event is logged at `commands/opening.py:332` (`b.log("open", None, crs=...)`), where `slots` must be added. `order slots` sets `record.slots` in `commands/orders_apply.py:186` (event is an `order` event with the note as the number).

## Smallest change (order of work)

1. `core/surface_slots.py` (count, ranking, reservations file + lock, sentence) and `playbook/surface_check.py` + `surface_limits(repo)`; defaults `surface: reservation: 3m`. This is everything the rest depends on.
2. `check_surface` in `take_checks` and `orders.py`, `take` under the surface lock, the three wordings (`status`, `due`, `next_advice`, `take` line).
3. Reservation + `surface-slot@1` in the save hook; schema, `FOREMAN_TYPES`, docs.
4. `core/slot_series.py` + `open` event `slots` + `timeline.slots` (the 638 server part).
5. Board state fields, Configuration page surface group, web client labels/i18n, cards, docs, AGENTS.md.

## Risks

- Lock order: `take` already holds the batch lock/record; the spec adds `surface-slots.lock` around check + record write. Always take the surface lock after the batch's, never the reverse, and never from `access claim` (read-only: check without the lock, no reservation use).
- `after_save` runs on every saved change and for every command: the held-before count must be cheap and only computed when a limit is set; a reading failure must warn only. Reading other projects' `batch.json` on each save adds I/O; skip fully when no `surface.slots`.
- "held fell" also happens with `order slots` down? No: held is the count, not slots; but `order slots` up frees a project slot, not a surface one. Do not reserve on it.
- A project's own `rails.held` excludes the stack driver (matches Q1), while `surface_batches._one` prints `drivers` including `stack_agent`. Do not reuse that `drivers` figure for the count; the P14 line stays as is.
- Reservation lapse is by clock: tests need an injectable clock (`core/clock.py` exists).
- `defaults_check` requires the new default; the shipped file and the checks (`test_limits.py` reads the file at the head) must change together. Search the old rule "four limits" (`LIMIT_KEYS` stays four) and the unknown-key message text in `config.py`; tests assert it.
- In-project (no surface) `repo.external` false: `surface_root` raises; the reader must check `external` first.
- `board/times.py` docstring and any test asserting `timeline`'s exact keys (`test_board_times.py`, `test_board_timeline_web.py`, docs `server-api.md`) change. CR 638 is `1-pending` and is stacked after this one; its spec's "Server" part moves here, so its spec should be trimmed by whoever owns it (not this CR's files).
- Limit history comes from `config@1` lines across the surface's projects' journals; a hand-edited file is not in it (spec says so).
- Web client: `DESIGN.md` read first; i18n files en/fr both. Tests `test_board_design.py` check the design doc.
- The AGENTS.md edit is long and rule-heavy: one coherent addition, keep the existing sentences.
- The CR is large (about 25 files); consider the 3-round limit when sizing the first round: steps 1-3 first.

## Questions only the user can answer

None blocking. Two points the spec leaves to the implementer, decided here: (a) `order slots` up creates no reservation; (b) `access claim` never consumes or writes a reservation.

## Evidence plan

- Kind: CLI behaviour + served data + three web pages.
- Before/after: tests named in the spec (in-process); `status` / `next --epoch` / `take` refusal text pasted from a prepared two-project surface in the evidence folder; `board.get` JSON excerpt for `slots.surface`/`reason`/`timeline.slots`.
- Screenshots of batch head, home card and Configuration page, before/after, by `.agents/guidelines/screenshots.guidelines.md` (no username or home folder).
- Cannot be shown: two real machines, the real watcher wake across projects (covered by `test_watch_foreman.py`); the Timeline drawing (CR 638).
