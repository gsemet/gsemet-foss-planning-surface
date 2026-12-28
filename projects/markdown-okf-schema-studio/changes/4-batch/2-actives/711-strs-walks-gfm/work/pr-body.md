## Summary

The requirements site showed no whole-path test for the three GitHub Flavored Markdown use cases: of their five paths, four had nothing under "Tested by" and none had anything under "Accepted by". Each path now has a walk (a test that goes through the whole path and checks what the reader sees) in both columns. The GFM requirement scenarios that no test marked now have one, and markers that named the wrong scenario are moved.

No file under `src/` changes.

## Deliverables

| Path | Tested by (the Studio's host over files in memory, in Chromium) | Accepted by (real VS Code) |
| --- | --- | --- |
| Read highlighted code | `test/walks/gfm.test.ts` | `code-blocks.acceptance.ts` |
| Review a diff | `test/walks/gfm.test.ts` | `code-blocks.acceptance.ts` |
| Copy a code sample | `test/walks/trust.test.ts` | `trust-security.acceptance.ts` |
| Paste a link and a table | `test/walks/gfm.test.ts` | `gfm.acceptance.ts` |
| Alerts and raw HTML tables | `test/walks/gfm.test.ts` | `gfm.acceptance.ts` |

Both columns read the result through the same assertions (`test/shared/gfmReading.ts`): text, position, size and computed style.

## Changes

- Five walks and their acceptance tests. The two existing trust tests that copy a code block also check the button's place and label, the exact clipboard text and the keyboard way.
- The acceptance matrix of CI gains `code-blocks` and `gfm`, with the same time limits as the other shards.
- Scenarios without a test are marked, completed or written, among them `test/page/gfmLayoutInChromium.test.ts` (run by `test:breakout`) and `test/core/render/rawHtmlTables.test.ts`.
- Markers that named the wrong scenario are moved. The visual GFM gallery no longer counts as a use case test; its assertions carry the scenarios they check.
- The contributor documentation (`docs/how-we-test.md` and the requirement guidelines) lists `code-blocks` and `gfm` among the groups with acceptance tests.
- Requirement rows and notes are corrected where they disagreed with the product or credited a test with something it did not check.

## Impacts

No visual change: tests, CI, requirement files and contributor documentation only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Tests, one CI matrix, requirement files and contributor documentation.

## Autonomous decisions

- The diff panel has a 1 px border and rounded corners with the dark code background (the default), and square corners with no border without it. The product is kept and the requirement rows now say so.
- In forced colours the diff's added lines use the system `Highlight` colours and removed lines `Mark`; the requirement row said the opposite. The product is kept and the row corrected.

## Test plan

- [x] New or changed tests: each of the five walks failed with its path broken in `src/`, at ea03dd8 (breaks not committed).

  | Break | Walk | Assertion that failed |
  | --- | --- | --- |
  | Code lines no longer highlighted | Read highlighted code | the keyword, string, number and comment are not four colours |
  | Added diff lines not classified | Review a diff | a `+` line has no tint |
  | Bare web addresses not linked | Paste a link and a table | the bare address is not a link |
  | `[!NOTE]` no longer recognised | Alerts and raw HTML tables | the panel is not titled Note |
  | Cell spans forced to 1 | Alerts and raw HTML tables | the header cell does not span its two columns |
  | Final newline dropped from the copy | Copy a code sample | clipboard comparison |

- [x] No walk posts a page message, uses a test hook, or calls a controller or a session: `grep -nE "postMessage|__[A-Za-z]|testHook|test-hook|dispatch(Event)?\(|\.handle\(|controller|session|executeCommand|sendRequest|fake"` over the new walk, assertion and acceptance files, and over the lines added to the two trust tests, finds nothing.
- [x] Real VS Code, at ea03dd8 ([heavy run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52214443429)): `code-blocks` (56 s job; walks 2.6 s and 1.6 s), `gfm` (61 s; 2.6 s and 1.7 s) and `trust-security` (99 s; 2.5 s) passed, with the limits the other shards use (5 minutes per job, 3 per test step). The run is red on one other shard, `lifecycle-sync`, which timed out waiting for the text editor to take the keyboard; this change touches nothing that shard loads, and it passed on `main` at the base.
- [x] Walks in CI: 34 pass, none skipped. `visual-3` took 303 s on `main` and 332 s here, under the 540 s threshold. The GFM walks take 0.5 to 2.1 s each, the copy walk 2.6 s.
- [x] Requirements: requirement rows corrected, markers added and moved, `just requirements-update`, dated log entry. No GFM scenario is left without a test marker (25 had none).
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` at ea03dd8: every step passed except `unit`, where one Mermaid theme test failed under load; it passed alone, and `just unit` then passed (8781 pass, 0 fail).
- [x] Review: approved, committed as ea03dd8
- [x] CI green at ea03dd8

## Internal references

<details>
<summary>The 25 scenarios that had no test, and the markers corrected</summary>

| Scenario (GFM-) | Test | Verdict |
| --- | --- | --- |
| 001 S1 | `previewStyles.test.ts`, `gfmLayoutInChromium.test.ts` | written (120 %, table cell) |
| 002 S3 | `gfmLayoutInChromium.test.ts` | written |
| 003 S3 | `html-policy.test.ts` | marked |
| 005 S3 | visual `v20-huge-document-bottom-dark-900` | marked |
| 007 S6 | `renderReq.codeBlocks.requirements.test.ts` | marked |
| 007 S8 | `highlight.test.ts` | written |
| 007 S9 | `highlight.test.ts` | written |
| 008 S1 | `previewStyles.test.ts` | marker moved |
| 008 S2 | `previewStyles.test.ts` | marker moved |
| 009 S2 | `highlight.test.ts` | completed (`diff --git` line) |
| 009 S5 | `previewStyles.test.ts` | completed (system colours) |
| 009 S6 | `previewStyles.test.ts` | completed |
| 010 S4 | `codeCopy.test.ts`, `capture_comment_checks.py` | marked |
| 010 S7 | page `renderReq.codeCopy.requirements.test.ts` | marked |
| 011 S2 | `codeCopy.test.ts` | marked |
| 011 S4 | `codeCopy.test.ts` | marked |
| 013 S5 | `bareUrlAutolink.test.ts` | completed (refused links) |
| 013 S6 | `bareUrlAutolink.test.ts` | completed (`www` line) |
| 016 S2 | `checkboxMarkers.test.ts`, `checkboxRendering.test.ts` | completed (astral character) |
| 016 S4 | `checkboxMarkers.test.ts` | marked |
| 016 S6 | `checkboxRendering.test.ts` | completed |
| 017 S2 | `rawHtmlTables.test.ts` | written |
| 017 S6 | `rawHtmlTables.test.ts` | written |
| 018 S5 | session `renderReq.codeCopy.requirements.test.ts` | marked |
| 018 S6 | same file | marked |

Also written: GFM-015 S2 (`alertTitle.test.ts`, unknown alert type) and GFM-009 S4 (`gfmLayoutInChromium.test.ts`, nested diff). Count after: 103 scenarios, 0 unmarked.

### Markers corrected

- The planned repairs: GFM-001 S5 to S1 (and removed at the quote tint), 008 S3/S4 to S1/S2, 009 S4 to S1/S2, 010 S3 and S6 repairs, 013 S4 to S2 and S3 removed, 015 to S8, S9, S6 and S1 as listed, 016 S1 to S4, 018 S1 removed, 019 S1/S2 swaps removed.
- Beyond them: GFM-018 S4 removed from the codeCopy "raw code only" test; GFM-015 S7 removed from `alertInsideColonContainer`; 015 S2 removed from the context-tag test and S7 to S9 in `alertSourceLines`; GFM-007 S3/S4 removed from `bundleSplit` (2), S4 from `codeBlockStyles` and `contentCaches`; `highlight.test.ts` S4 to S2; S4 added on the inline-code test of `renderReq.codeBlocks`.

</details>
