## Summary

Links on the web board showed the browser's default blue on several pages, and a CR or PR number such as `CR-507` could be cut in two lines after its hyphen (seen in the Dashboard's "Most expensive CRs"). Every link now takes the theme's link colour, and the numbers the board writes stay on one line.

## Deliverables

- `a` takes `var(--link)` (the theme's teal) in `base.css`; buttons and labels that are links (`a.btn`, `a.lbl`) and the All projects PR pill take it too. Buttons and labels that are not links keep their colour, as do whole rows and cards that are one link.
- A shared helper `whole()` in `js/core/dom.js` escapes a text and keeps each `CR-n`, `#n` and `!n` on one line; copied text and search still see the plain number. It is used in the Dashboard, Costs (tables, history, receipt), activity, All projects, Home's backlog, the panel's head, PR rows and cards, and the Batch page.
- `DESIGN.md` has a "Links" rule; a new test `test_board_links.py` checks the colour rules and the use of the helper.
- **UNVERIFIED:** computed colours in a browser, line breaks at 1400px and 375px, and before/after screenshots.

## Blast radius

Grade: 1. Web client styles and text helpers only; a plain `git revert` restores the previous look.

## Autonomous decisions

- Buttons and labels read their colour from a custom property set on `a.btn` and `a.lbl` in `base.css`, because their sheets are at the line limit and the components check forbids styling them elsewhere.
- Whole-row links, the gate link inside a PR card, Home's PR rows and `.tag` chips are left as they are.

## Known gaps

- Computed colours, line breaks and screenshots are not yet proven in a browser.
- Text the board only repeats (titles, reasons, notes, files) is not kept whole.

<details>
<summary>Details</summary>

## Changes

`css/base.css`, `css/components.css`, `css/components/chip.css`, `css/views/overview.css`, `js/core/dom.js` and the views that write numbers, `DESIGN.md`, `tests/test_board_links.py`, `tests/test_board_design.py`.

## Human decisions

Every link of every page, buttons and labels included; light theme only; no number cut in two in any view.

## Impacts

Download buttons and PR, issue and gate labels that are links turn teal.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-635, batch-36.
