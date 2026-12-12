# Batch navigator: "Go to latest" instead of the Latest badge

## Goal

On the web board's Costs page, beside the batch selector (`‹ batch-NN ›`), a small pill reads
"Dernier" (French) or "Latest" (English). The user, on a phone (2026-12-11), did not understand
what it is: it reads as a status badge, not as something to tap. It becomes a "go to latest"
action, worded as one, that opens the latest batch, and it shows only while an older batch is
shown (costs-badge-Q1, Q2, Q3).

## What the code does today

`skills/chantier/scripts/cli/src/chantier/clients/web/js/ui/batch-nav.js`, `navigator(state)`:
the pill is a `<button class="bn-pill" data-batch-go="">` with the text `t('batchnav.latest')`,
rendered only when `at !== latest` (the page is not on the latest batch). `js/main.js` routes a
click on `[data-batch-go]` with an empty value to `{ batch: null }`, which is the latest batch.
So the behaviour Q2 and Q3 ask for is already there: only the words say "a state" where the user
expects "an action".

## What changes

1. **Label** (costs-badge-Q2, and the Chief of Staff's settled point on the language):
   - `js/i18n/en-board.js`: `'batchnav.latest': 'Latest'` becomes `'Go to latest'`.
   - `js/i18n/fr-board.js`: `'batchnav.latest': 'Dernier'` becomes `'Aller au dernier'`.
   The key may keep its name or be renamed (for instance `batchnav.go_latest`); if renamed, both
   files and `batch-nav.js` change together and no other file uses it (checked: only
   `batch-nav.js` reads it).
2. **When it shows** (costs-badge-Q3, option A): unchanged rule, kept and now covered by a check:
   the action is rendered only while an older batch is shown; on the latest batch nothing stands
   beside the batch's id (no button, no empty placeholder).
3. **What a tap does** (costs-badge-Q2): unchanged: it opens the latest batch (`data-batch-go=""`,
   the address's `b=` cleared), on whichever page the navigator stands.
4. **Comments**: the header comments of `js/ui/batch-nav.js` and `css/batch-nav.css`, which say
   `a "Latest" pill`, are updated to say `a "Go to latest" action`.
5. **Look**: the button keeps its class `bn-pill` and its current style (accent tint, pill
   radius); see open question 1. The longer label must still fit on a phone: at 760 px and below
   `.batchnav` already takes the full row (`flex-basis: 100%`), and the action stays on that row
   without wrapping the arrows or the id at 360 px wide, in French (the longer label).
6. **`DESIGN.md`** of the web client: it says nothing of the navigator's pill today (checked); the
   Coder reads it first (project rule) and adds a line only if this change makes something there
   untrue.

The navigator is one shared component (`BATCH_VIEWS = ['costs', 'batch', 'prs']` in
`js/core/router.js`): the new label shows on the Costs, Batch and PRs pages alike. See open
question 2.

## Decisions (from `02-answers.md`)

- costs-badge-Q1: the "Dernier" badge is not clear to the user as displayed; it changes.
- costs-badge-Q2: it becomes a "go to latest" action that opens the latest batch.
- costs-badge-Q3 (A): it shows only while an older batch is shown; on the latest batch nothing
  stands beside the name.
- Settled by the Chief of Staff: the label follows the board's language, "Go to latest" in
  English, "Aller au dernier" in French; the "au moins" wording is not changed.

## Out of scope

- The "au moins" wording of the Costs page (the user only asked about it).
- Any other "Dernier …" text of the board (`costs.computed`, `costs.last_merged`,
  `home.sign_foreman`, …).
- The arrows, the batch's id, the navigator's place, and the rest of the phone views
  (`phone-views`).
- Any server or CLI change.

## Evidence

- A test in `skills/chantier/scripts/cli/tests/` (beside `test_board_history_client.py`, the
  board's client tests, or in it), reading the shipped `js/ui/batch-nav.js` and the two i18n files
  at the head under test, not a copy, proves:
  - on an older batch, `navigator()`'s markup holds the `data-batch-go=""` button whose text is
    "Go to latest" with the English words and "Aller au dernier" with the French ones;
  - on the latest batch, the markup holds no such button;
  - neither i18n file still maps the key to `Latest` or `Dernier`.
  If the board's client tests cannot run a JS module, the check reads the two i18n files' values
  and the render condition `at === latest` in `batch-nav.js`, and the screenshots below carry the
  rest.
- Screenshots by `.agents/guidelines/screenshots.guidelines.md`, before and after, in the PR: the
  Costs page on an older batch, in French, at a phone width (360 px) and at desktop width; and
  the Costs page on the latest batch, showing nothing beside the id.
- `just check-changed <base>` green for the Coder; the PR's `check` jobs green.

## Open questions for the Chief of Staff

1. Look: the answers change the words only. Should the button also stop looking like a badge
   (for instance a plain text link or an outlined button with an arrow such as "Aller au dernier
   ›"), or does it keep its pill style with the new label? The spec keeps the pill style.
2. Scope: the navigator is shared by the Costs, Batch and PRs pages, so the new label shows on
   all three. The spec assumes that is wanted (one component, one word); confirm.
