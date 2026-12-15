# Change Specification: web links in the theme colour, numbers whole

Short name: `web-links`. Read at chantier main `4933875a` (v0.18.0). `W/` below is
`skills/chantier/scripts/cli/src/chantier/clients/web/`. Everything said of today's board was read
in the code; nothing was measured in a browser.

## Goal

On the Dashboard's Spending tab, the list "Most expensive CRs" shows its CR links in the browser's
default blue, with the number cut in two lines ("CR-" then "507"). The user: "les liens sont coupés
et respectent pas le theme".

After this CR, every link of the web board, buttons and labels included, takes a colour of the
board's theme, and no CR or PR number is cut in two in any view.

## Decisions

| Question | Decision |
| --- | --- |
| Q1, which links | All of them, on every page, not only the Dashboard's. No CR or PR number is cut in two in any view. |
| Q2, destination | Back to the backlog (P1), no specification for now. Replaced by Q4. |
| Q3, buttons and labels that are links | Included: one pass of colours for every link of the page (user, 2026-12-15). This replaces Q1's and the intent's "links already styled do not change". |
| Q4, theme | Light only: the board has no dark theme. This replaces "light and dark" in Q1 and in the intent. |
| Q4, proof | Before and after screenshots in the PR. |
| Q4, destination | The running batch, `batch-36` (user, 2026-12-15). |

Points marked **(proposed)** below are not in the answers. Each has its question at the end.

## Why it happens

- **Colour**: `W/css/base.css` has `a { text-underline-offset: 3px; }` and no `color`. A link whose
  page gives it no colour falls back to the browser's. The theme already has the token for it:
  `--link` in `W/css/tokens.css`, which is `var(--accent)`, the deep teal `#1d5c63`.
- **Cut numbers**: a browser may break a line after the hyphen of `CR-507`. In "Most expensive CRs"
  (`row()` in `W/js/views/dashboard-spend.js`) the title's cell takes the whole width
  (`td.tt { width: 100%; max-width: 0 }`), so the number's cell is squeezed, and nothing keeps the
  number on one line.

## What changes

### 1. One colour rule for links

`W/css/base.css` gives `a` the colour `var(--link)`. This alone fixes the links with no colour:

| Link | File |
| --- | --- |
| "Most expensive CRs" | `W/js/views/dashboard-spend.js` |
| History, the PR number | `W/js/views/history.js` |
| Help, "read more" | `W/js/views/help.js` |
| Costs, the local link of the copy message | `W/js/views/costs.js` |
| CR panel, links in a document | `W/js/panel/markdown.js`, `W/css/panel.css` |

A visited link keeps the same colour as one not visited. Colours come from tokens only, as
`W/DESIGN.md` requires; no new colour is created.

### 2. The links that already have a colour

The rule of section 1 does not reach them: their classes win over it. Each is handled in its own
sheet, as `DESIGN.md` requires of components.

| Link | Files | Today | After |
| --- | --- | --- | --- |
| Buttons, `a.btn`: a Notifications entry's link, the panel's download | `W/js/inbox/entry.js`, `W/js/panel/file-view.js`, `W/css/components.css` | `--ink` | `--link` **(proposed)** |
| Labels, `a.lbl`: the long gate, PR or MR, and issue in the panel's head | `W/js/panel/head.js`, `W/css/components/chip.css` | `--ink2` | `--link` **(proposed)** |
| Home's "Project" address, the Gantt's PR link | `W/css/views/home-project.css`, `batch-gantt.css` | `--link` | unchanged; a colour the base rule makes redundant may go |
| All projects' PR pill, `.prlink` | `W/css/views/overview.css` | `--accent` | `--link`, the same colour on screen |
| Whole rows and cards that are one link: `a.x`, `a.pvrow`, `a.card` | `W/css/views/home.css`, `prs.css`, `W/css/components/card.css` | the text's colour | unchanged **(proposed)** |

- A `<button class="btn">` or `<span class="lbl">` that is not a link keeps its colour: only the
  `a` form changes.
- Backgrounds, borders, shapes, sizes and underlines stay as they are. Hover and keyboard focus
  stay visible.
- Link text stays readable on its background: a contrast of at least 4.5:1, on the buttons' and the
  labels' grounds too.
- Buttons that only look like links (`.dlink` on the Dashboard, `.hbatch` in History) already use
  the theme's colour and do not change. The gate link inside a PR card (`.gl`) is not an `a` and
  has no colour of its own; it is left as it is **(proposed)**.

### 3. No number cut in two

Every CR number (`CR-507`) and PR or MR number (`#566`, `!12`) that the board itself writes stays
on one line, as a link or not, alone, in a list or in a sentence. A list or a sentence may still
break between two numbers.

One shared way to do it, used everywhere, rather than one fix per page. The means is the Coder's
choice, with three limits: text copied from the page still holds the plain `CR-507`, with an
ordinary hyphen; the filters and searches still find it; values stay escaped through `html`
(`W/js/core/dom.js`).

Places found with nothing to keep the number whole. The Coder confirms the list and completes it:

| Where | File |
| --- | --- |
| Dashboard, "Most expensive CRs", with a link or without, one project or All projects (project's mark, then number) | `W/js/views/dashboard-spend.js` |
| Costs, the CR tables and the closed batches' table | `W/js/views/costs-tables.js`, `costs-history.js` |
| Costs, the receipt's CR lines | `W/js/views/costs-receipt.js` |
| Home and Notifications, recent activity | `W/js/model/events.js`, `W/js/views/activity.js` |
| All projects, activity and PR pill | `W/js/views/overview.js` |
| Home, the backlog block | `W/js/views/home-backlog.js` |
| Sentences that name a CR or PR: the long gate's words, a PR's base, "merged into", the next CR to start, the shipped PR | `W/js/model/gate.js`, `semantics.js`, `events.js`, `W/js/views/prs-row.js`, `batch.js`, and the words in `W/js/i18n/` (English and French) |

Chips (`.tag`), labels (`.lbl`) and Home's PR rows already stay on one line.

- Text the board only repeats is not covered **(proposed)**: CR titles, a blocked CR's reason,
  notes, and the files shown in the CR panel.
- Keeping a number whole must not cut it off or push its page sideways. Where room is short, the
  text beside it shortens. A label keeps its present ellipsis and maximum width.

### 4. Documents

`W/DESIGN.md` gains a short rule on links: the colour is `--link`, for buttons and labels that are
links too; which links keep the text's colour; a CR or PR number is never cut in two, and how a
view does it. Its passages on the links changed here are kept true, and its token table stays equal
to `tokens.css`. Pictures in `docs/web-board/` are retaken only where the change shows.

### 5. Tests

In `skills/chantier/scripts/cli/tests/`, few and fast, beside the sheet checks of
`test_board_design.py`. They read the shipped sheets and scripts at the head under test, never a
copy, and fail on the base commit:

- `a` has `color: var(--link)` in `base.css`;
- a link that is a button or a label has the colour section 2 gives it;
- "Most expensive CRs" uses the shared way to keep a number whole.

No browser is added to the test suite; the line breaks themselves are proved by the Verifier.

## Order with CR-634

CR-634 (`web-audit-every-page-on-a-narrow-screen`), active in the same batch, changes the layout of
every page and edits `DESIGN.md`, `docs/web-board.md`, the page sheets, the panel's sheet and
`scripts/docs_screenshots.py`. Both CRs will touch `components.css`, `panel.css`, `overview.css`
and `DESIGN.md`. They do not need each other's result, but whichever lands second rebases and
repeats its number check on the merged layout. This CR changes no layout width.

## Out of scope

- A dark theme.
- The layout at narrow widths: CR-634.
- A new look for buttons, labels, rows or cards beyond the link colour.
- Where links lead, and turning more numbers into links.
- `chantier live`, the server, its API and the CLI's commands.

## Evidence

1. **The user's case**: Dashboard, Spending, "Most expensive CRs", for one project and for All
   projects. On the base, the default blue is seen, and the cut number when the width brings it
   out. At the PR's head, the links are teal and every number is on one line.
2. **Colour, measured**: in a real browser, on every page and in the open CR panel, a script reads
   the computed colour of each `a`. Each is the one sections 1 and 2 give; none is the browser's
   default, visited links checked too. The same script on the base finds the links of section 1,
   which proves it can see the fault.
3. **Numbers, measured**: on the same pages, a script checks that each CR or PR number covered by
   section 3 occupies one line only and is not cut off, at 1400px and 375px, in English and in
   French. It is shown to see a cut number, on the base or on a cell narrowed for the test.
4. **Nothing else moved**: buttons and labels that are not links have the same colour before and
   after.
5. **Copy and search**: a number copied from the page is the plain `CR-n`; the activity filter
   still finds it.
6. **Screenshots in the PR**: before and after pairs, light only, at 1400x860 and 375x812, made on
   the demo data (`docs/demo`) per `.agents/guidelines/screenshots.guidelines.md`, captioned with
   their commits: Dashboard Spending, History, Help with a topic open, the CR panel's head, and
   Notifications. No picture shows a username or a home folder.
   `scripts/docs_screenshots.py` has no Dashboard or History view today, and its Help view opens
   no topic. CR-634 plans to add the missing pages; if it has not landed, the pictures are taken
   by hand with the same data, clock and sizes, and the script is left alone.
   A page the demo data cannot show with a link is said so in the PR.
7. **The gates**: `just check` in the PR's jobs on the three systems, and the long gate
   `just scenario`, since the web client ships in the CLI's package; its Windows run as the
   batch's mode asks.

## Questions for the Chief of Staff

1. **Which colour do buttons and labels that are links take?** Q3 includes them in the pass but
   names no colour. Proposed: the same teal as the other links (`--link`), on their present
   background. The visible effect: "Download" and the PR, issue and long gate labels turn from grey
   or black to teal, while the buttons beside them that are not links stay black.
2. **Do whole rows and cards that are one link change?** On Home, All projects, PRs and Batch, a
   whole PR row or card is a link, its text in the normal colour. Q3 says "every link of the page";
   taken to the letter, all their text would turn teal. Proposed: they keep the text's colour.
3. **Does the gate link inside a PR card count?** It opens a PR but is underlined text in the
   card's colour, not a link in the page's code. Proposed: leave it. Including it is one line.
4. **Does "no number cut in two" cover text the board only repeats** (titles, reasons, notes, files
   in the panel)? Proposed: no, only the numbers the board writes itself.
5. **Does this CR wait for CR-634?** Proposed: no dependency; the second to land rebases and
   repeats its check.
