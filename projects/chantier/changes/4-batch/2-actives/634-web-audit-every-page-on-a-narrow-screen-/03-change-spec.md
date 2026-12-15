# Change Specification: every web board page works on a narrow screen

Short name: `web-audit`. Read at chantier main `4933875a` (v0.18.0). `W/` below is
`skills/chantier/scripts/cli/src/chantier/clients/web/`.

## Goal

The user opens the web board in a narrow window and some pages come out badly. Their example is
the Costs page in a window about 830px wide (`intake/costs-narrow.png`): the sidebar takes more
than a quarter of the width, the receipt keeps its fixed 420px, and the column beside it is
squeezed to a strip where the cards show a few words per line and "Recompute", "Copy as image" and
the "by model / by role" switch are cut off.

After this CR, every page of the board can be read and used at 375, 600, 760, 900 and 1100px.
One layout organisation, the same for all pages, says what stacks, what scrolls and what hides,
and at which width the menu moves to the bottom of the screen.

## Decisions

| Question | Decision |
| --- | --- |
| Q1, scope | The audit, the layout organisation and the fixes to every page, in this one CR (user, 2026-12-15). |
| Q2, widths | 375, 600, 760, 900 and 1100px. |
| Q3, destination | The running batch, `batch-36`, first. `web-sidebar` (`web-let-the-user-collapse-the-sidebar`) joins after it, with the menu threshold this CR gives (user, 2026-12-15). |
| Intent, theme | Light only: the board has no dark theme. The request's "light and dark" does not apply. |
| Intent, documents | `W/DESIGN.md` is kept true; the PR shows before and after screenshots. |

## Why the pages break

Read in the code, not measured. Nearly every page has one narrow rule,
`@media (max-width: 760px)`, which looks at the window. Above 760px the sidebar (248px) stays
beside the page, so in a window of 761 to 1100px the page itself has only about 510 to 850px, and
still uses its wide layout. `.main` (`css/shell.css`) has `overflow-x: hidden`, so what does not
fit is cut off with no scroll bar to reach it.

## What changes

### 1. The audit, before any fix

On the base commit, with the demo surface (`docs/demo/`), each page below is opened at the five
widths, about 800px high, and photographed where it has a defect.

| Page | States to open |
| --- | --- |
| Home | a project; All projects |
| Notifications | a project; All projects |
| Triage | at rest; with cards selected (the selection bar) |
| Batch | the five tabs (graph, timeline, gantt, kanban, cards); a closed batch |
| PRs | with PRs |
| History | a project; All projects |
| Costs | a closed batch; a batch not finished (the NOT FINISHED stamp, as in the user's picture) |
| Dashboard | Productivity and Spending; a project; All projects |
| Configuration | Models, Limits, Timing |
| Help | the page |
| CR panel | reading; its editor; its Griller conversation when the demo can show one |
| Over the pages | the project picker, the New dialog, the writer's panel |

A state the demo cannot show is listed as not audited, with the reason, never skipped in silence.

A defect is any of these:

- text, a figure or a control cut off with no way to reach it;
- a column squeezed until its text runs to a few words per line or its figures break;
- two elements that overlap and hide one another;
- a control that cannot be reached or used;
- the whole page scrolling sideways (a table, a tab bar or a chart scrolling in its own box is
  not a defect, provided it can be seen to scroll).

A title cut with an ellipsis and whole in its `title` is a rule of `DESIGN.md`, not a defect,
unless what is left no longer tells one item from another.

The report gives, per defect: the page and state, the width, its screenshot, the cause (file and
rule) and the fix. A page with no defect at a width is written down as such. The report and its
images go in this CR's `work/` folder, not in the code repository, and show made-up paths only: no
username, no home folder.

### 2. The layout organisation

Written in `W/DESIGN.md` as one section, before the fixes, and followed by every page:

- **A page follows the width it really has**, not the window's. The same page must hold with the
  sidebar beside it, with the collapsed strip `web-sidebar` will add, and with the menu at the
  bottom. The means is the Coder's choice (a container query, as Triage's `.tri` already uses, or
  another). Containment can change what a fixed or sticky child is placed against: the selection
  bar, the writer's panel and the sticky receipt are checked after such a change.
- **What stacks**: columns side by side go one above the other when one of them would be
  squeezed. The order stays that of reading, the page's main content first.
- **What scrolls**: only a wide table, a tab bar, a chart or Triage's columns, each in its own
  box. The page itself never scrolls sideways.
- **What hides**: only secondary detail, and it stays reachable on the same page or in the CR
  panel. A control never hides without another way to do the same thing.
- **The step widths** are few and shared by the pages. `DESIGN.md` names them and says what
  happens at each.

JavaScript that picks a layout by width follows the same steps as the sheets, so the two never
disagree: `js/views/batch.js` (`narrow()`, 1100px), `js/views/batch-touch.js`, `js/core/store.js`
(`defaultTab`, 760px) and `js/ui/cr-column.js` (`PHONE`, 760px).

### 3. The width at which the menu moves to the bottom

This CR gives the value; `web-sidebar` applies it. The value is:

- wider than 760px, as the user asked in `web-sidebar`;
- chosen from the audit's measures: the window width below which the pages are better without the
  248px beside them;
- one number, written in `DESIGN.md`'s section with its reason, and in the report.

**This CR does not move the menu**: the bottom bar still appears at 760px when it lands. So
between 761px and the new value, every page must work twice: with the sidebar beside it (as this
CR leaves the board) and without it (as `web-sidebar` will). `DESIGN.md` says plainly that the
value is the one to apply and that the menu moves at 760px today; it does not describe the future
behaviour as present.

### 4. The fixes, page by page

Every defect found is fixed in this CR. These starting points were read in the sheets; the audit
confirms, drops or adds to them.

| Page | Files | Starting point |
| --- | --- | --- |
| Shell | `css/shell.css` | `.main` cuts off what overflows. |
| Costs | `css/views/costs.css`, `costs-receipt.css`, `costs-models.css`, `costs-stamp.css` | The 420px receipt stays beside the four figures, the shares and the tables until 760px; the stamp covers the receipt's head. |
| Batch | `css/views/batch.css`, `batch-views.css`, `batch-gantt.css` and the other `batch-*.css`, `js/views/batch.js` | The 380px PR column goes below at a window of 1100px, whatever the page's width; four figures in a row; the gantt has its own step at 700px. |
| Triage | `css/views/triage.css`, `postit.css` | Three columns until 760px, each at most 30% of the page, so very narrow cards just above it. |
| Home, All projects | `css/views/home.css`, `overview.css` | Two columns and the project table stay wide until 760px. |
| History | `css/views/history.css` | Six figures in a row until 760px. |
| Dashboard | `css/views/dashboard.css` | Two columns until 760px. |
| Configuration | `css/views/config.css`, `config-models.css`, `config-limits.css`, `config-timing.css` | The Models table, with selects of 140px or more; Limits' two columns; Timing has its own step at 900px. |
| PRs, Help | `css/views/prs.css`, `help.css` | No narrow rule at all. |
| Notifications | `css/views/inbox.css` | One rule, at 760px. |
| CR panel | `css/panel.css`, `components.css`, `editor.css`, `griller.css` | Two columns (210px and the text) until 760px, while the panel narrows with the window. |

What the fixes keep:

- **The protected features of `DESIGN.md`**: the paper receipt, the NOT FINISHED stamp, "Copy as
  image" and the paper time cards keep their look. They may be placed elsewhere, or stacked; they
  are not restyled or flattened. The stamp must not hide a figure or a line of the receipt's head.
  The copied image does not change with the window's width.
- Components are styled in their own sheet, page sheets only lay out, and sizes come from tokens.
- The shell's height: the page fills the window and `html` and `body` do not scroll.
- The language button is visible once at any width.
- The Batch views' height, and the rule for a narrow touch screen
  (`(max-width: 1100px) and (pointer: coarse)`), unless the audit finds a defect in it.
- A window of 1400px looks as it does today.

Any new word is added in both languages (`js/i18n/en*.js` and `fr*.js`).

### 5. Documents

- `W/DESIGN.md`: the new section (2 and 3 above), and every passage that names 760, 900 or 1100px
  or describes a page whose layout changes. A token added or changed is in its token table. The
  token `--phone-max`, used by no sheet today, is used or removed, not left misleading.
- `docs/web-board.md`: "On a phone" and "Retaking the pictures" stay true; the narrow window is
  described in a few lines. Pictures in `docs/web-board/` are retaken only where the page visibly
  changes.

### 6. The screenshot script

`scripts/docs_screenshots.py` takes 1400x860 and 375x812 only, and has no step for PRs, History,
Dashboard, or Configuration's Limits and Timing tabs. It gains the widths 600, 760, 900 and 1100px
and the missing views **on request**, by an option, so the audit and the before and after pairs
come from one command. Its default run takes the same pictures as today.

### 7. Tests

In `skills/chantier/scripts/cli/tests/`, few, parametrized and fast. They read the shipped sheets,
scripts and `DESIGN.md` at the head under test, never a copy:

- the step widths in the sheets and the JavaScript are those `DESIGN.md` names;
- the menu threshold is written in `DESIGN.md` and is wider than 760px.

Tests that pin a width this CR changes are updated with it: `test_board_phone.py`,
`test_board_graph_arrows.py`, `test_board_pan_web.py`, `test_board_title_row.py`,
`test_board_home_layout.py`, `test_board_design.py`. No browser is added to the test suite.

## Out of scope

- Moving the menu to the bottom at the new width, and the collapsible sidebar: `web-sidebar`.
- Triage's three zones: `web-triage-three-zones-grill-current-batch-next-batch`. This CR only
  makes today's Triage work.
- A dark theme.
- A new look for the protected features.
- The server, its API, the CLI's commands and `chantier live`.

## Evidence

1. **The audit report**: every page and state of section 1 at the five widths on the base, each
   with its defects or "none", or "not audited" and why.
2. **The same grid at the PR's head**: every defect of the report is gone and no new one appeared.
3. **Measured, not only looked at**: at each page and width, a script in the browser finds no
   element past the right edge of the main area, except inside a box that scrolls, and no sideways
   scroll of the page. The same check run on the base finds the Costs defect, which proves it can
   see one.
4. **Costs at 830px**, the user's case, with a batch not finished: the receipt is whole, the
   figures and tables read normally, "Recompute", "Copy as image" and the model/role switch are
   whole and work.
5. **Between 761px and the menu threshold**: the check of point 3 passes at 761px, at 900px when
   it falls in the range, and at the threshold, both with the sidebar and with it hidden in the
   browser for the test.
6. **In French too**, whose words are longer: point 3 at the five widths.
7. **At 1400px**: before and after pictures of each page show no unintended difference.
8. **In the PR**: before and after pairs for each page that changed, light only, captioned with
   their commits, per `.agents/guidelines/screenshots.guidelines.md`.
9. **The documents**: `DESIGN.md`'s section, step widths and threshold match the sheets and the
   JavaScript; `web-sidebar` can take the threshold from it without another measure.
10. **The gates**: `just check` in the PR's jobs on the three systems, and the long gate
    `just scenario`, since the web client ships in the CLI's package; its Windows run as the
    batch's mode asks.

## Questions for the Chief of Staff

1. **Does the user see the menu threshold before `web-sidebar` starts?** The answers say this CR
   gives the value, not who approves it. Proposed: the Driver sets it from the audit, and the ask
   to merge this CR states the number and shows one page just above and just below it.
2. **May `docs_screenshots.py` gain the audit widths and views for good?** No answer covers it.
   Proposed: yes, as an option, with the default run unchanged (section 6). Otherwise the audit's
   script stays in this CR's `work/` folder and section 6 is dropped.
