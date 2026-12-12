## Summary

On a phone the board's sidebar is hidden, and the language switch lives at the foot of the sidebar, so a phone user could not change between French and English. The phone's top bar now carries the same button.

## Deliverables

- A language button at the end of the phone's top bar, shown wherever the sidebar is hidden (760px or less). It switches French and English exactly as the desktop button does and names the other language. It takes no slot of the bottom bar.
- On a desktop nothing changes: one button only is visible per screen. The choice is kept as before, and `?lang=` still sets it.

## Blast radius

Grade: 1. A markup line, a paint call and a few CSS lines in the web client; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The phone's button reuses the existing `lang.switch` words and the existing `data-lang` click delegation, so no new string and no new handler.

## Known gaps

- Not tried on a real phone.
- The suite has no browser harness: the test checks the shipped files' structure, not a click at 390px on a touch emulation. **UNVERIFIED:** the click itself, until the Verifier proves it.

<details>
<summary>Details</summary>

## Changes

- `index.html`: a `button#lang-phone.lang.langph[data-lang]` at the end of `.phonebar`.
- `js/main.js`: the frame paints it with the same `languageButton()` as the sidebar's.
- `css/sidebar.css`: `.langph` sits at the end of the bar.
- `DESIGN.md`: the language button paragraph.
- `tests/test_board_phone.py`: a structure check for the phone's button.

## Impacts

Phone users can switch language from any page.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `5377c0b`: `just check-changed origin/main` pass; long gate `just scenario` pass
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>
