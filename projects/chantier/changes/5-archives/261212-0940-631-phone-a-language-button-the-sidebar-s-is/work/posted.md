## Summary

On a phone the board's sidebar is hidden, and the language switch lives at the foot of the sidebar, so a phone user could not change between French and English. The phone's top bar now carries the same button.

## Deliverables

- A language button at the end of the phone's top bar, shown wherever the sidebar is hidden (760px or less). It switches French and English exactly as the desktop button does, with the same label. It takes no slot of the bottom bar.
- On a desktop nothing changes: one button only is visible per screen. The choice is kept as before, and `?lang=` still sets it.
- Phone Home, English, before `bcf51c1`, after `5377c0b`:

  ![phone, English, before](./phone-en-before_bcf51c12.png)
  ![phone, English, after](./phone-en-after5377c0b.png)

- Phone Home, French, before `bcf51c1`, after `5377c0b`:

  ![phone, French, before](./phone-fr-before_bcf51c12.png)
  ![phone, French, after](./phone-fr-after5377c0b.png)

## Blast radius

Grade: 1. A markup line, a paint call and a few CSS lines in the web client; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The specification says the button names the other language; the desktop button, which this one must match exactly, shows the label of its own `lang.switch` word, so the phone's copy does the same.
- The phone's button reuses the existing `lang.switch` words and the existing `data-lang` click delegation, so no new string and no new handler.

## Known gaps

- Not tried on a real phone.
- The suite has no browser harness: the test checks the shipped files' structure, not a click at 390px on a touch emulation. The click is proved on a 390px touch emulation at `5377c0b`, but not by the suite.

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

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `5377c0b`: `just check-changed origin/main` pass; long gate `just scenario` pass
- [x] Evidence: before at `bcf51c1`, after at `5377c0b`
- [x] Review: approved at `bcf51c1` (committed as `5377c0b`)
- [ ] Verified at `5377c0b`
- [x] CI green at `5377c0b`

</details>

![phone, English, before](https://github.com/user-attachments/assets/e5633a87-d7b7-4e51-8cdd-093eb6fafdd6)

![phone, English, after](https://github.com/user-attachments/assets/d703644e-2ddc-44de-a110-ebc6eda800d5)

![phone, French, before](https://github.com/user-attachments/assets/3433f26e-f72a-412a-a8f4-ebef96e37645)

![phone, French, after](https://github.com/user-attachments/assets/bdee1f3e-f11b-4fba-9dce-16028b54d419)
