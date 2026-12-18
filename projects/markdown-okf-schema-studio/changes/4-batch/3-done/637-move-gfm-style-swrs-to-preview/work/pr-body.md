## Summary

The `gfm` requirements scope should hold only how GitHub Flavored Markdown renders. Two of its software requirements describe the Studio's own look: the tints of a table, and the setting that puts code blocks on a Dark+ background. This PR moves them to the `preview` scope and records the owner's approval of seventeen user needs that were reworded earlier.

## Deliverables

| Before | After |
| --- | --- |
| `SwRS-MDOKFSTUDIO-GFM-004` (table tints), scope `gfm` | `SwRS-MDOKFSTUDIO-PREVIEW-076`, scope `preview`; the old one is `superseded` |
| `SwRS-MDOKFSTUDIO-GFM-012` (Dark+ code background setting), scope `gfm` | `SwRS-MDOKFSTUDIO-PREVIEW-077`, scope `preview`; the old one is `superseded` |

The new requirements keep the old title, text, scenarios and `derives_from`. The code and test markers (`@implements_req`, `@tests_req`) and the citations in other requirements name the new ids. The `preview` scope is now described as also holding the Studio's own styling of the content, in the project guideline and on the requirements site.

## Approved requirements changed

The owner approved these seventeen user needs; `approved_at` now carries that approval (`approved_by` and the wording do not change):

- `StRS-MDOKFSTUDIO-MDEXT-001`: `2026-12-16T11:13:18+01:00` to `2026-12-16T17:40:40+01:00` (the time of the owner's "ok" was not recorded; the time the request was first committed stands for it, as the log says)
- `2026-12-17T22:30:00+01:00` for the sixteen others, from their previous stamps: `EDIT-003`, `EDIT-006`, `EDIT-009`, `EDIT-015`, `REVIEW-001`, `REVIEW-002`, `REVIEW-004`, `REVIEW-005`, `GFM-003`, `DIAG-001`, `DIAG-002`, `PREVIEW-001`, `PREVIEW-004`, `PREVIEW-005`, `TABLE-001`, `TRUST-007`

The owner's review is requested on this PR.

## Known gaps

- `SwRS-MDOKFSTUDIO-GFM-001` (typesetting) and `SwRS-MDOKFSTUDIO-GFM-008` (code block box and font scale) also describe the Studio's own look and stay in `gfm` for now, for a later decision.

<details>
<summary>Details</summary>

## Changes

- Two new `preview` requirements created with `okfreq new`, the old ones retired with `okfreq supersede` (their `scenarios:` list removed).
- Marker comment lines moved in `src/` and `test/` (eleven files); no code or test logic changes.
- Authored citations updated in five requirements; the "Open points" of `requirements/id-mapping-2026-12.md` marked resolved.
- `preview` row of the scopes table in `requirements/guidelines/project.guidelines.md` and the `holds` sentence of `preview` in `test/site/requirementsViewer/scopes.ts`.
- Dated entry in `requirements/tiers/log.md`.

## Human decisions

The owner decided on 2026-12-16 that the two requirements move to `preview`, and approved the seventeen user needs.

## Impacts

No visual change: only comment lines change in `test/visual/`, so the visual jobs run and nothing they capture changes.

## Test plan

- [x] New or changed tests: none added; markers moved (comment lines only)
- [x] Local gates at `5c4b989`: `just check` passes except `unit`, which stalled; its four failures were browser tests needing the built bundle and pass after `npm run bundle` and `npm run bundle:web-host` (site tests 306 pass, 0 fail); `just requirements-lint`, `just requirements-update`, `just requirements-ids-check` pass
- [x] Evidence: No screenshot: no visible change
- [x] Review: approved at `5c4b989` (carried from `5c5ff38`)
- [x] Verified at `5c4b989`
- [x] CI green at `5c4b989`

</details>

## Internal references

Change request CR-637, batch 15.
