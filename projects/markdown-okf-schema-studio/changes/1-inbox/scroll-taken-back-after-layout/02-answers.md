# Answers

Short name: `scroll-back`

- 2026-12-01, owner: put this CR in batch-11 ("scroll taken ... dans le batch en cours").
- 2026-12-01, Chief of Staff, shown to the owner with no objection: the user's scroll wins. A
  scroll made after `stabilizeLayout` took its anchor is kept, not taken back. The fix comes with a
  Chromium test that reproduces the case (5 of 5 today) and then passes. First check, by a run,
  whether the case already happens on the commit before CR-516 (1fc9528).
