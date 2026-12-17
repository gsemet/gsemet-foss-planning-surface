# Answers

1. Move the two SwRS to `preview`: owner "ok" (2026-12-16) on the CoS recommendation.
2. Re-approval of StRS-MDEXT-001: owner "ok" (2026-12-16).
3. Re-approval of the eight StRS of CR-622 and CR-630: owner answered "Oui, approuvées" in the chat of 2026-12-17.
4. Approval fields: `approved_by` and `verified` use the owner identity already present in each file's existing approval fields; `approved_at` is the date of the owner's answer.
5. No perf campaign, no code change, no wording change.

## CoS answers to the spec-writer questions (2026-12-17)

1. `approved_at` time of day: the time the change is made, on the date of the owner's answer, with the local UTC offset.
2. MDEXT-001 approval date: 2026-12-16 (the owner's "ok" of that day). The date 2026-12-17 in 01-intent.md was an error; the eight EDIT/REVIEW StRS are 2026-12-17.
3. `requirements/id-mapping-2026-12.md`: yes, also mark these two SwRS and the MDEXT-001 re-approval as resolved there.
4. Project guideline "Scopes" table: yes, the `preview` row also names the Studio's own styling of content (table tints are an example), not only display settings.

## Spec-critic corrections and owner answers (2026-12-17)

Owner answers (AskUserQuestion):
6. StRS-MDEXT-001 as it reads after PR #715 (legacy bold alert markers and coloured spans, no checkboxes): the owner's "ok" of 2026-12-16 covers it. Record it dated 2026-12-16. Use the time of the owner's "ok" if known; otherwise the time the request was first committed to the planning surface (2026-12-16T17:40:40+01:00), and say so in the log. The text of 01-intent.md and request.md that says "checkboxes outside list items" is wrong: remove it.
7. Eight more StRS reworded (form only) in PRs #715 and #717: GFM-003, DIAG-001, DIAG-002, PREVIEW-001, PREVIEW-004, PREVIEW-005, TABLE-001, TRUST-007. The owner approves them: record them in this CR, `approved_at` = 2026-12-17, as for the eight EDIT/REVIEW StRS. The change now records 17 StRS (MDEXT-001, 8 EDIT/REVIEW, 8 of this list). Do not assume their old stamps; check each file's current text.
8. The Preview sentence of `test/site/requirementsViewer/scopes.ts` (field `holds`) also names the Studio's own styling of the content, as in the guideline row. Run its tests.

CoS decisions on the critic's routine points:
9. Goal: say "two of the SwRS" (GFM-008 and GFM-001 also describe the Studio's own look); name the remaining `gfm` candidates as left in place, in "Out of scope" and in the log entry (a later decision).
10. Commit scope: `requirements` is not an allowed scope; write `docs: ...` and drop the precedent.
