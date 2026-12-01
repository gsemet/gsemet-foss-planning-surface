# Answers

Short name: `scroll-back`

- 2026-12-01, owner: put this CR in batch-11 ("scroll taken ... dans le batch en cours").
- 2026-12-01, Chief of Staff, shown to the owner with no objection: the user's scroll wins. A
  scroll made after `stabilizeLayout` took its anchor is kept, not taken back. The fix comes with a
  Chromium test that reproduces the case (5 of 5 today) and then passes. First check, by a run,
  whether the case already happens on the commit before CR-516 (1fc9528).
- 2026-12-01, Chief of Staff, rulings on the specification's open points:
  1. If Chromium sends no `pointerdown` for a press on the scroll bar, that input is written as a
     Known issue of the SwRS and does not block.
  2. The page's own scrolls in the same frame as a height change stay out of scope. Confirm them
     by a run, then file an inbox item.
  3. The Coder fixes the `LIFE-119#S8` marker of the existing test (its case is in S4) in this CR.
  4. Holding the main thread is accepted as the test's way to hit the frame. A cleaner,
     deterministic way is welcome if the run before the fix still fails 10 of 10.
