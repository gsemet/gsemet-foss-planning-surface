# Answers

This change request was split out of `make-every-edit-cost-follow-the-changed-` (part A). The answers below were given there, for the whole change, and are copied here where they apply to edit mode and diagrams. No grill of its own has taken place.

Owner, 2026-12-12:

- Priority P1.
- The specification is written so that each step is checkable by a command (figures, test names, files), with no judgment left to the coder. Several change requests in an ordered series are accepted, steps 1 to 3 first.
- It starts after CR-603 and CR-604 merge (both merged) and takes what they leave.
- The stop-rule margins, the corpus and the split are for the spec-writer to propose and the critic to check; routine gaps are decided by the Chief of Staff.

Owner, 2026-12-15:

- mee-Q1: it takes only what #706 (CR-613) leaves, on a `main` that holds it, each step measured before and after.
- mee-Q2: the usual models (this replaces the 2026-12-12 decision to run the whole change in Antigravity with gemini-4-neon). The owner's answer put the whole change in batch-15; the Chief of Staff's split then sends only part A there.
- mee-Q3: the related inbox items are folded into the steps and closed when it ships.
- Spec critic: yes, for the whole change.

Chief of Staff, routine gaps, 2026-12-15:

- Three change requests: A (steps 1 to 3), B (comments), C (edit mode and diagrams, this one). B and C are written as their own folders in the backlog, P1, each after A. The inbox items go with the part that holds their step; for this one: `open-a-block-and-toggle-edit-mode-under-`, `draw-diagrams-when-they-come-near-the-vi` and `find-why-leaving-edit-mode-can-take-14-t`.
- Targets at 2 MB: half the study's figure, or the limit if that is higher.
- Stop-rule margins of 20 to 50 % by step, before and after launches that do not overlap; adjusted once, after the baseline.
- Machine time for the campaign is the owner's to give: the Driver asks through the Chief of Staff.

Batch: none yet. It waits in the P1 backlog until part A has merged.

## Spec critic corrections, decided by the Chief of Staff (routine, recommended), 2026-12-15

1. Step 6: profile `comment` on `diagrams` first (as 7.1 does for the toggle); the change and its margin follow what the profile names. The campaign waits for all diagrams before clicking Comment, so the pause cannot show in `buttonToBox` as measured today.
2. Blank-line blocks take room: they are placed for the whole page at the toggle; only handles that take no room (table and list handles, insert points) are built near the viewport.
3. Step 7.2 names the cause of `blockOpen` from a `--profile` of `type` on the baseline before any change (the open path calls none of the four page-wide refreshes), or cites the code that does the page-wide work.
4. Split: this CR delivers the diagnosis of the 14 to 32 s toggle and the failing test; the fix is its own CR, filed with the profile.
5. Give the whole `--profile` command and its launch count, the condition that makes `type` profiled, and the outcome when the profile launch stays under 1000 ms.
6. Outcome wording: "with edit mode off, no handle is visible, focusable or exported"; requirements: "every requirement marked in the six files of 7.2".
7. Add a `diagrams` row to the targets table: `buttonToBox` 325 to 163, `firstContent` 1631 to 2000.
8. The 30 % margin of step 7.2 applies to each journey that missed its target in the "before" run; the other falls under the 10 % rule.
9. "Draw every diagram in the end" is the owner's decision recorded in section 2 (from #706); `complete` must not rise by more than 10 %; an open editor or compose box alone does not hold the pause.
10. Section 6 copies part A's order rule (never at the same time as CR-101 and the `rewrite-requirement-texts-*` items).
11. Add: a follow-up change request is filed for each target of this part still missed.
12. A launch whose `loadBefore` in `report.json` is 20 % or more does not count and is repeated.

Decided by the Chief of Staff (2026-12-15), last questions:
- Section 10: when step 6 runs only because `firstContent` misses its target (2003 ms against 2000), the Driver only reports the figure and files the follow-up change request; no `open` profile.
- Point 1: the Driver's proposal of the change and its margin (20 to 50 %) is confirmed by the Chief of Staff, not by the owner, unless the change touches behaviour the owner can see.
- Point 5: the `type` profile may be repeated up to 3 launches while the toggle stays at 1000 ms or less; after 3 launches the result is "seen, not explained" and the follow-up CR keeps the profile as its first step.
