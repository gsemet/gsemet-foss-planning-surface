# CR-693 conflicts: rebase of bfe1290 onto origin/main 17f10de5

- Result: rebased, new head c0d32648c31f7d54a7ae281c362810a4a32a8173, one commit ahead, tree clean, not pushed.
- Fast gate: `just check` at c0d32648: passed (no failing lines; total 696.6 s).
- Also: `just compile`; test/core/render 985 pass, 0 fail, 0 skipped; `just requirements-update` (no file changed by it); `just requirements-lint` passed (0 errors).
- Changelog figures of CR-693 were measured on the former base, not measured again.
- open: none

## CHANGELOG.md, "Unreleased"
Both kept: the CR-693 line first (newest), then main's lines (CR-692, 688, 687, 686, 685) as they were.

## SwRS-MDOKFSTUDIO-MYST-010.md
- Scenarios (frontmatter and body): main's S5 (CR-686) then the CR's S6.
- `tested_in_files`: main's `scanCost.test.ts` kept beside the CR's `longLineCost.test.ts`.
- Verification notes: both Method lines, S5 then S6. Main's "Known issues" section kept.

## SwRS-MDOKFSTUDIO-WORK-015.md
- Scenarios (frontmatter and body): main's S18 (CR-686), S19 (CR-687), then the CR's S20.
- `tested_in_files`: main's `scanCost.test.ts` kept.
- Verification notes: main's S18 Method line, then the CR's S20 line; main's S19 notes unchanged.

## test/core/render/scanEquivalence.test.ts
- Imports: union (`resolveAnchorIds` and `normalizeAnchors`; `MystNode` type with `setHast`; `LABEL_NAME`, the three new exports).
- Tail: main's CR-686 references and two tests closed with their `});`, then the CR's references and four tests. No assertion changed on either side.

## Auto-merged, read for meaning
- `incrementalRender.ts`: main's tag truncation (CR-686) and `renderChunkedDocument` cache wrapper (CR-687) stand beside the CR's footnote, label and bracket scans; no shared hunk.
- `mystInlineTransforms.ts`: main's `resolveAnchorIds` and the CR's `normalizeAnchors` are separate functions.
- `requirements/tiers/log.md`: the CR's entry sits under `## 2026-12-26` with its `###` topic; added the blank line the union merge dropped before it. Entry text equals bfe1290's; main's entries unchanged.
