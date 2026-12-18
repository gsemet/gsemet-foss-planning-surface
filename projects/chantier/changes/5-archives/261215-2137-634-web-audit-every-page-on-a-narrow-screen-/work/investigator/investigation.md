# CR-634 investigation (read at base 4933875a, read only; nothing measured in a browser yet)

`W/` = `skills/chantier/scripts/cli/src/chantier/clients/web/`.

## Files and entry points

- Shell: `W/css/shell.css`. `.app` is a grid `var(--side-width)=248px 1fr`; `.main` has `min-width:0; overflow-x:hidden` (the cut-off cause). The single shell step is `@media (max-width:760px)` (sidebar hidden, `.phonebar`, `.bnav`). Tokens in `css/tokens.css` (`--side-width` 248, `--gap-main` 32, `--ticket-width` 420, `--phone-max` 760, used by no sheet).
- Costs: `css/views/costs.css` `.cwrap` is `display:flex` row, `.cside` flex:1 min-width:0; `.ticket` (`costs-receipt.css`) is `width:var(--ticket-width); flex:none; position:sticky`. Only step is 760px (`.cwrap` becomes a column). This is the user's 830px case: 830-248-64 gives about 518px, minus 420 and the 28px gap leaves about 70px for `.cside`.
- Every sheet with one `@media (max-width:760px)`: batch-nav, components (3 rules), components/card, components/column, crumbs, dialog, editor, panel, shell, sidebar, batch-views (nested), batch (3), config, config-limits, config-models, costs, costs-models, costs-receipt, costs-stamp, dashboard, history, home, inbox, overview, postit, triage, writer. Other steps: `batch.css` 1100px (PR column), `batch-views.css` 1100px+coarse, `config-timing.css` 900px, `batch-gantt.css` `(width <= 700px)`. No narrow rule: `prs.css`, `help.css`. Only container query: `triage.css:102` `container-type:inline-size` (`.tri`).
- JS that picks by width: `js/views/batch.js:130` `narrow()` 1100px, `js/views/batch-touch.js:14` `NARROW_TOUCH`, `js/core/store.js:6` `defaultTab` 760px, `js/ui/cr-column.js:15` `PHONE` 760px (live `change` listener at :110). Only those four read widths.
- `scripts/docs_screenshots.py` (455 lines): `SIZES` = pc 1400x860 / phone 375x812 only; `Cfg.only` + `--views`, `--out`, `--checkout` exist; steps `simple`, `inbox`, `tab`, `config`, `panel`, `writer`, `editor`, `new_dialog`, `picker`, `selection`; no PRs/History/Dashboard/Limits/Timing steps. `is_mobile`/`has_touch` is tied to size name `phone`, so the intermediate widths must be desktop contexts (mouse), which also keeps the 1100px+coarse rule out of the audit unless a touch context is added deliberately.
- Docs: `W/DESIGN.md` (900 lines; names 760 at lines 77, 292 (`--phone-max`), 528, 555, 586, 786; 1100 at 522, 542, 591); `docs/web-board.md`; `docs/web-board/`.
- Tests to update with the steps: `tests/test_board_phone.py`, `test_board_graph_arrows.py`, `test_board_pan_web.py`, `test_board_title_row.py`, `test_board_home_layout.py`, `test_board_design.py` (as listed by the spec; `test_board_archived.py` also greps 760/1100/900, check it).

## Smallest change that meets the spec

1. Audit first, on the base: extend `docs_screenshots.py` with `--widths` (default unchanged) and the missing views, run on `docs/demo/`, plus one measuring script (Playwright: no element's right edge past `.main`'s, except inside an `overflow-x:auto|scroll` ancestor; `document`/`.app`/`.main` `scrollWidth` equals `clientWidth`). Keep the measuring script in `work/` or, if the user says yes to question 2, in `scripts/`.
2. One idea for the layout: make `.main` (or `.view`) a size container (`container-type:inline-size`, name `page`) and turn the page sheets' 760px/900px/1100px page-layout rules into `@container page (...)` at 2 or 3 shared steps; keep the 760px viewport `@media` only for the shell (menu, `.phonebar`). Then the same page holds with the sidebar, the future collapsed strip and the bottom menu with no further change. Suggested steps (to confirm by the audit): about 640 (stack two columns, 1 figure row of 2), about 900 (Costs stacks the receipt above the data, Config's Timing, Dashboard two columns -> one), and the 1100 PR column rule judged by container, not window.
3. Costs: stack `.cwrap` when the container is under the receipt plus a usable column (420 + 28 + about 420 = about 870). That alone fixes 830px; the sticky receipt must be re-checked after containment.
4. Menu threshold: derive from the audit, likely 900 (the window where `.main` falls under about 650 with the sidebar). It is only written in DESIGN.md and tests; the shell stays at 760.
5. JS: `batch.js narrow()`, `store.js`, `cr-column.js` read the same step constants (a shared tiny module, or the same literal strings that the test compares with DESIGN.md).
6. `--phone-max`: either use it in a JS/CSS comment-tested way (CSS custom properties cannot go in `@media` or `@container` conditions, so it cannot be used by the sheets) or remove it and say so in the DESIGN.md token table. Removal is the honest option.

## Risks

- Containment changes the containing block: `container-type:inline-size` on `.main` applies layout and style containment; `position:fixed` descendants (selection bar in Triage, writer panel `writer.css:182` on phone, dialogs, pickers, toasts) are not re-anchored by inline-size containment alone, but a `contain:paint`/`transform` would. Check each, and keep the sticky `.head`, `.ticket`. Safest container is a wrapper below `.main`'s head (`.view`), not `.main`.
- A container query cannot style the container itself: rules on `.view` or `.main`'s own padding must move to a child. `.view:has(> .triage)` and `.tri`'s own container already exist; a nested container inside `.view` is fine.
- Container units differ from viewport: the 760px step on the phone equals the container 760 only with no sidebar; with the phone, the container is the window (375 minus padding), so thresholds in `@container` are on the main area width (about window minus 248 beside the sidebar). Every value must be re-derived, not copied. Search for old values: `760`, `761`, `900`, `1100`, `700` in `css/`, `js/`, `DESIGN.md`, `tests/`, `docs/web-board.md`.
- `batch-views.css` nests `@media (max-width:760px)` inside a rule and uses `min-width:761px` in `batch.css:271`: keep pairs (max/min) consistent when moving to container steps (a gap or overlap at 760/761).
- JS and CSS drift: `NARROW_TOUCH` says the text is kept the same in the `@media`; `batch.js narrow()` (1100) controls the graph layout in JS and `batch.css` 1100 the PR column; if CSS moves to container queries, JS must use a `ResizeObserver` on the same element or the two disagree.
- `docs/web-board/` pictures: only retake where the page visibly changes; 1400px pages must stay unchanged (evidence 7), so run the before/after pairs at 1400 as a diff.
- The copied image (`costs-image.js`) reads `costs-receipt.css`; it must not depend on the container or the window.
- The French pass doubles the grid; run the measuring script with `lang=fr` (language button/localStorage) at five widths.

## Evidence plan

Kind: visible UI change. Technique: `.agents/guidelines/screenshots.guidelines.md` (read it before capturing; before from a detached base worktree via `--checkout`, after from the PR worktree, same `--out` names, light only, made-up paths) driven by the extended `docs_screenshots.py`. Before and after: the audit grid per page and width, Costs at 830px not finished (user's case), 1400px pairs. Command output: the measuring script's table at base (finds the Costs defect) and at head (clean), at 761, 900 and the threshold with and without the sidebar (`display:none` on `aside.side` injected in the browser), in EN and FR. Test output: `just test` for the new width tests. Cannot be shown: real touch devices (the coarse-pointer rule needs an emulated touch context, only emulation), the Griller conversation unless the demo holds one, states the demo lacks (a batch not finished may need a record edit in the copied demo; check `docs/demo/`), the future collapsed strip and bottom menu at the new threshold (only simulated by hiding the sidebar).

## Questions only the user can answer

None beyond the two in the spec for the Chief of Staff (threshold approval before `web-sidebar`; `docs_screenshots.py` gaining options permanently). Recommended answers: show the user the threshold number with pages just above and below at the ask to merge; yes to the script options with the default run unchanged.
