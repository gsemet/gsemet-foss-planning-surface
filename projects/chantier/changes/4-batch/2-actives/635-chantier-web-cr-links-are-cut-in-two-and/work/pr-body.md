## Summary

Links on the web board showed the browser's default blue on several pages, and a CR or PR number such as `CR-507` could be cut in two lines after its hyphen (seen in the Dashboard's "Most expensive CRs"). Every link now takes the theme's link colour, and the numbers the board writes stay on one line.

## Deliverables

- `a` takes `var(--link)` (the theme's teal) in `base.css`; buttons and labels that are links (`a.btn`, `a.lbl`) and the All projects PR pill take it too. Buttons and labels that are not links keep their colour, as do whole rows and cards that are one link.
- A shared helper `whole()` in `js/core/dom.js` escapes a text and keeps each `CR-n`, `#n` and `!n` on one line; copied text and search still see the plain number. It is used in the Dashboard, Costs (tables, history, receipt), activity, All projects, Home's backlog, the panel's head, PR rows and cards, and the Batch page.
- `DESIGN.md` has a "Links" rule; a new test `test_board_links.py` checks the colour rules and the use of the helper.
- Measured in a real Chromium on the demo board, at 1400px and 375px, in English and French: before, 72 plain links were the browser blue and 44 numbers were cut in two lines; after, the 72 links are the theme teal and 0 of 900 numbers are cut. The 72 links and the 44 cut numbers were measured against 4933875; at the current base (d0fb823, which already holds CR-634's width fixes) the probe still finds the 72 links in browser blue and no cut number, and at the PR's head 03d375f all 72 links are teal and 0 of 900 numbers are cut.
- Before (4933875) and after (38cb499, identical to 03d375f by range-diff), light theme, 1400x860, on the demo data. Dashboard Spending, "Most expensive CRs": the CR links turn teal and `CR-33` is no longer cut.

![Dashboard spending before 4933875](https://github.com/user-attachments/assets/277b0be0-8906-4399-b350-2a6941be8bc8)

![Dashboard spending after 38cb499](https://github.com/user-attachments/assets/4aec79e0-fbc3-449a-8082-24f8a10dfdec)

Home, recent activity: `CR-141` was split in two rows and is whole.

![Home activity before 4933875](https://github.com/user-attachments/assets/6c3421e5-61b0-4566-9391-9cd47044850d)

![Home activity after 38cb499](https://github.com/user-attachments/assets/9158e96b-89d3-47d6-9d59-7959dfeadc6b)

Costs, the Per CR table: `CR-33` and `CR-34` were cut after the hyphen and are now whole (the rows are whole-row links and keep the text colour).

![Costs per CR before 4933875](https://github.com/user-attachments/assets/d815e9bf-0ae5-4845-ad98-98a232ea1c9e)

![Costs per CR after 38cb499](https://github.com/user-attachments/assets/d33d8110-e06f-4a40-841a-30f587a22cd1)

History: the PR links turn teal.

![History before 4933875](https://github.com/user-attachments/assets/cf014bdf-9292-4309-97ee-4cf4126741aa)

![History after 38cb499](https://github.com/user-attachments/assets/4584c151-0afb-4529-bb28-322875a78a43)

- No screenshot of Help with a topic open (the capture script opens no topic) or of the CR panel's head (it needs a click into a CR).

## Blast radius

Grade: 1. Web client styles and text helpers only; a plain `git revert` restores the previous look.

## Autonomous decisions

- Buttons and labels read their colour from a custom property set on `a.btn` and `a.lbl` in `base.css`, because their sheets are at the line limit and the components check forbids styling them elsewhere.
- Whole-row links, the gate link inside a PR card, Home's PR rows and `.tag` chips are left as they are.

## Known gaps

- The demo shows no panel-head label, All projects PR pill or download button as a link: their colour was checked on a synthetic element only (contrast 6.84:1 and 7.60:1).
- Inbox card titles ("CR-144 · title") are not wrapped; none was cut in the probe, but one could break in a narrower cell.
- Text the board only repeats (titles, reasons, notes, files) is not kept whole.

<details>
<summary>Details</summary>

## Changes

`css/base.css`, `css/components.css`, `css/components/chip.css`, `css/views/overview.css`, `js/core/dom.js` and the views that write numbers, `DESIGN.md`, `tests/test_board_links.py`.

## Human decisions

Every link of every page, buttons and labels included; light theme only; no number cut in two in any view.

## Impacts

Download buttons and PR, issue and gate labels that are links turn teal.

## Test plan

- [x] New or changed tests (`test_board_links.py`, 52 passed with `test_board_design.py`)
- [x] Local gates: the PR's CI is the pre-push gate; long gate `scenario` passed locally at 38cb499 and again at 03d375f
- [x] Evidence: before at 4933875, after at 38cb499 and 03d375f
- [x] Review: approved at 189e68b (round 2), identical to 03d375f by range-diff
- [x] Verified at 03d375f
- [x] CI green at 03d375f

</details>

## Internal references

CR-635, batch-36.
