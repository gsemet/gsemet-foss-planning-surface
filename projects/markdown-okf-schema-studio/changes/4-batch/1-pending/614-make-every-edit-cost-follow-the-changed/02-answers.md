# Answers

Settled by the owner on 2026-12-12 (message "que recommandes-tu pour améliorer les performances ? ... une CR avec toutes les infos en P1 que je ferais lancer par Antigravity Neon"):

- Priority P1.
- The item is run by the owner, not by batch-14, with the model antigravity/gemini-4-neon: this is the owner's yes for a model outside the usual role list, for this item only. It stays in the backlog; it is not added to batch-14.
- The specification is written so that each step is checkable by a command (figures, test names, files), with no judgment left to the coder; several change requests in an ordered series are accepted, steps 1 to 3 first.
- It starts after CR-603 and CR-604 merge (batch-14) and takes what they leave; the four inbox items listed in the request are folded in.
- Everything else (corpus of documents for the equality test, stop-rule margins, the split into change requests) is for the spec-writer to propose and the critic to check; routine gaps are decided by the Chief of Staff.

Grill of 2026-12-15 (owner's answers, all the recommended option):
- mee-Q1: runs after #706 (CR-613) merges, on a main that holds it; it takes only the steps #706 leaves (read from the code of #706's head and the measures of CR-613), each step measured before and after.
- mee-Q2: run by batch-15 with the usual models, after CR-613 (replaces the 2026-12-12 decision to run it by the owner in Antigravity with gemini-4-neon).
- mee-Q3: the four inbox items of the request are folded into the steps of the spec and closed when it ships.

Destination: running batch batch-15, after CR-613 (order after).
Grilled enough: yes (owner, 2026-12-15: "grille et on met dans le batch").
Spec critic: yes, large performance change across host and page, overlapping #706.

Decided by the Chief of Staff (routine gaps, 2026-12-15), answers to section 10 of the first specification:
- Q1: three change requests: A (steps 1 to 3, the one that joins batch-15 after CR-613), B (comments), C (edit mode and diagrams). B and C are written as their own folders in the backlog (P1), each after A. The four inbox items are folded into the one whose step they belong to.
- Q2: targets at 2 MB: half the study's figure, or the limit if that is higher.
- Q3: stop-rule margins 20 to 50 % by step, before and after launches that do not overlap; adjusted once, after the baseline.
- Q4: machine time for the campaign (about an hour for the baseline, up to an hour per step) is the owner's to give: the spec says the Driver asks through the Chief of Staff; nothing is decided here.
- Q5: CR-101 goes first if it is ready when CR-613 merges, otherwise after part A; never both at once.
- Q6: 500 ms for reply, resolve, reopen and delete, as for Save.
- Q7: passed to CR-613 by an order note now; part A's lot 0 checks it again on the merged main.

## Spec critic corrections, decided by the Chief of Staff (routine, recommended), 2026-12-15

1. The PlantUML JAR engine's per-keystroke page parse is left out of part A (off by default, the campaign cannot measure it); the promise of a figure is dropped.
2. Step 3 runs when `keyToPreview` or `commitToRender` misses its target; `keyToPreview` is credited to steps 1 to 3.
3. If steps 1 to 3 meet their margins but a target is still missed, part A ships with the figures and a follow-up change request is filed for the missed target.
4. The zero page parse per keystroke holds for a chunked document; say whether `countPageParse` in the chunk sanitizer changes meaning; the small-document tests keep 1.
5. Name each step's "before" run (the step's own command at the previous commit) and one final full run; add `scroll`, `select`, `open` where the "must not get slower" rows need them; count all runs in the machine time asked of the owner. Parts B and C get the same: an "after" command for B, and the same command for baseline and steps in C.
6. Give no figure for the baseline duration, or derive it from launch times of an existing report.
7. `docs/user/review-comments.md` is described as "footnote syntax inside code"; the case computes its expected path from the detector.
8. Lot 0 commits the "References" cases as "full render expected"; step 1's commit changes the expectation per construct.
9. The corpus threads are stored in the Markdown; the web host test runs in `readwrite`.
10. The evidence gives the measured duration of both `test:breakout` tests, and names what is done if the `visual` job's budget is exceeded.
11. Name the items by folder; "never at once" with CR-101 also covers `rewrite-requirement-texts-*` (parts 1 to 4), which are chained after CR-101 anyway.

Decided by the Chief of Staff (2026-12-15), last questions of round 3:
- Step 3 of A, when it runs because `keyToPreview` missed its target: its margin is judged on whichever of `keyToPreview` and `commitToRender` missed its target.
- B and C are read by the spec critic with A (it checked them for consistency with A); their own grill stays to do before they join a batch.
