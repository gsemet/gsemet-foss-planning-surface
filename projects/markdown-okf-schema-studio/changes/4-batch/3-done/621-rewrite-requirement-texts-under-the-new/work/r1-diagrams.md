# CR-621 round 1, scope diagrams

Worktree: `C:\Users\gaeta\Projets\markdown-okf-schema-studio.worktrees\batch-15-CR-621`. Scope: 8 StRS, 44 SwRS (+4 new), `index.md` untouched. Nothing committed.

Checklist: all items below done unless listed under Open.

## SwRS read, with decision

All 44 SwRS were read (title, description, scenarios, notes), and each got a new title, description and Normative text.

- 001 split (045, 046): three behaviours (the picture and its source disclosure; the compact size; hiding while edited).
- 003 split (047): JAR reuse of an identical earlier render is its own behaviour.
- 016 split (048): include refusals before any process starts are their own behaviour.
- 002, 004 to 015, 017 to 044: one behaviour; clauses became scenarios or Verification notes. 024 and 025 had two SHALLs with the boundary as a scenario; 027 is one export behaviour; 035 redraw merged into one EARS sentence; 008, 010, 018 are refusal clusters.
- 011, 012, 013 use the subject "the host" (actor is the host).

## Splits

| Original | New | Scenarios moved | Markers |
| --- | --- | --- | --- |
| 001 | 045 (compact size, author size), derives 001's StRS-001 | 001 S8 -> 045 S1, S9 -> 045 S2 | tests 001#S8 -> 045#S1, 001#S9 -> 045#S2; `@implements_req` 045 added in mermaidFont.ts, mermaidAuthorSize.ts, mermaidDisplaySize.ts, mermaidPreview.ts |
| 001 | 046 (hidden while edited) | 001 S7 -> 046 S1 | tests 001#S7 -> 046#S1; `@implements_req` 046 in editModeStyles.markers.ts |
| 003 | 047 (JAR reuse), derives StRS-DIAG-003 only | 003 S7 -> 047 S1 | `@implements_req` 047 in plantUmlRenderer.ts (cacheKey) |
| 016 | 048 (include refusals), depends_on 007 | 016 S7, S9, S10, S11 -> 048 S1 to S4 | tests 016#S7,S9,S10,S11 -> 048#S1..S4; `@implements_req` 048 in plantUmlIncludes.ts |

All new SwRS are `proposed`, with `relates_to` both ways. Known issues and Verification notes moved with the behaviour (001 elk spacing -> 045; 001 live preview and hidden redraw -> 046; 003 JAR cache -> 047). Test files touched (comment/marker only): bundleSplit, previewStyles, plantUmlJarIncludes, plantUmlRenderer, diagReq.diagramEdit, mermaidCompact, mermaidAuthorSize, mermaidDisplaySize, mermaidPreviewEntry, diagramCompactScenarios, scenarioDefinitions2.
Citations outside scope that follow the moved behaviour: `docs/security-evidence.md` lines 146, 148 (016 -> 048); `requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-008.md` lines 145, 163 (001 -> 046). Please list the EDIT-008 change as a cross-scope edit.

Scenario kind relabels: 006 S5 refusal; 008 S5 failure; 017 S6 failure; 018 S7 failure; 032 S2 failure; 041 S2 failure; 044 S2 refusal; 044 S5 refusal.

## Approved StRS changed (old ids StRS-DIAG-001 and -006)

New ids StRS-MDOKFSTUDIO-DIAG-001 and -002. Their old and new title, description and user_need are in the git diff of those two files (old text at HEAD). Same meaning kept; `approved_by` gaetan@xeberon.net, `approved_at` and `verified.at` set to 2026-12-16T11:16:00+01:00.

## Meaning corrected

- StRS-MDOKFSTUDIO-DIAG-008 Rationale said "SwRS-MDOKFSTUDIO-DIAG-033 to 137"; now "033 to 036".

## Uncovered scenarios

- SwRS-MDOKFSTUDIO-DIAG-047 S1 (JAR reuse of an identical render): `test/core/render/plantUmlCache.test.ts` exists but carries no `@tests_req` marker for it, and no marker was added (no test change allowed beyond markers; a later step may add it).
- No other new scenario was created.

## Requirements in the wrong scope

None certain. Candidates only: 027 (export, maybe `preview`), 026 and 036 (click behaviour, maybe `editing`). They stay where they are.

## Wording script (filtered to /diagrams/)

`uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements | grep -c /diagrams/` -> 0 (baseline 40).

## Script-blind checks

- Title equals `##` heading and description equals the Normative text in all 52 files: 0 mismatches.
- No "the Studio/extension/preview SHALL"; no first-person word in StRS user_need; no Use case diagram or Rationale in any SwRS; scenario ids in frontmatter equal the headings in all SwRS.

## Commands and results

- `okfreq validate --check-links --project-root .`: no error in the diagrams scope; only W2 "Broken cross-link" warnings, one in StRS-DIAG-004 (`path.puml`, present at HEAD) and others in other scopes.
- `just check-markers`: pass (576 in-force SwRS marked, 12 files on the baseline); `scripts/marker-baseline.json` unchanged.
- Not run: `just requirements-update` (forbidden); so `derived_by`, `implemented_in_files`, `tested_in_files` and the Links blocks of the StRS and of 001/003/016 are not regenerated; the Links of 045 to 048 only list "Derives from".

## Open

- Run `just requirements-update` to regenerate derived fields; add a `@tests_req` marker for 047 S1 if wanted.
