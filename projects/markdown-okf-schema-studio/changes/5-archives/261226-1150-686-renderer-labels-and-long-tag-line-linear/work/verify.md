# CR-686 verification

Result: VERIFIED (C1 to C9), delta pass after a second restack
Head: dd299b5424db5cdc8c97d2cf4f7f206252c91039
open: none

## Method

Delta pass. Previous judgment: head 5d285785f5c73432efd659745e62b7ec5e3ca7c2, base f6405220325c1e2e89a7bc7972507c7194d55352. Now: head dd299b54, base 83f57f8fe298db765050e7d49d326e81dbb22570, on origin/main 98d52a9f (`git merge-base --is-ancestor`, exit 0; head's only parent is the base).
The brief's interdiff line has an empty old range (old base given as the old head); run here as `git range-diff f640522..5d28578 83f57f8..dd299b5`: the two CR commits differ only in the context of `CHANGELOG.md` and `requirements/tiers/log.md`.
What the base moved (`git diff --stat f640522 83f57f8`, 6 files): `csharpGrammar.ts` (new), `highlight.ts`, their test, GFM-007, `CHANGELOG.md`, the requirements log. It touches neither file the CR changes in `src/core`.
`git diff --numstat 83f57f8 dd299b5`: CHANGELOG.md 1/0, log.md 8/0, MYST-010 14/0, WORK-015 11/0, incrementalRender.ts 3/1, mystInlineTransforms.ts 5/1, scanCost.test.ts 126/0, scanEquivalence.test.ts 102/0.
No test, suite, lint or gate run in this pass. No image: no visible change. Logs named below, but the CI one, are from the first pass, in `verifier/evidence/`.

## C1, C2

C1 PASS carried from f819ef2: sources and tests of the label ids are unchanged, and the base moved nothing they use.
C2 PASS carried from f819ef2: same for the tags of a line.

Command (at f819ef2): `node --import ./scripts/register-myst-patches.mjs --test out/verify-{base,head}/out/test/core/render/scanCost.test.js` (the head's test file compiled against each build).

| Build | Exit | Labels, characters read per character (100, 200) | Tags (200, 400) |
| --- | --- | --- | --- |
| base 0a076aa | 1, 2 tests fail | 101.01, 201.00 | 108.67, 208.67 |
| head f819ef2 | 0, 2 tests pass | 2.01, 2.00 | 8.01, 8.00 |

On the base, both failures are the cost assertion ("the cost per character grows with the size"), which comes after the result assertion. Logs: `scanCost-base.log`, `scanCost-head.log`.
At dd299b5 the same tests run in CI `static-unit`: pass.

## C3

C3 PASS carried from f819ef2: `scanCost.test.ts` is unchanged.
It counts characters only. `grep -nE "performance|Date\.|hrtime|setTimeout|timeout|duration|cpuUsage"` on it: no match (exit 1). Both helpers restore what they replace in `finally`.

## C4

C4 PASS carried from f819ef2: the comparison tests and the two functions are unchanged.
Command (at f819ef2): `--test-name-pattern="an anchor icon gets the id|a document is cut where it was"` on the built `scanEquivalence.test.js`, exit 0, 2 pass:
- labels: 20,000 texts, 15,336 changed, 5,574 with a placeholder removed;
- tags: 600 documents, 362 cut into chunks, 262 of them cut elsewhere than without their tags.

The same test file on the base build also passes with the same counts (`scanEquivalence-base.log`). No existing assertion changes (`git diff --numstat 83f57f8 dd299b5 -- test`: 126/0 and 102/0).
CI `static-unit` at dd299b5: pass.

## C5

C5 PASS carried from f819ef2: the CR's two source files have the same patch; the base changed only C# colouring under `src/core`, which neither compared function does.
Command (at f819ef2): `verifier/c5-compare.mjs` (my own script; compares whole HTML, every chunk and the diagnostics), exit 0, log `c5-compare.log`:
- tracked Markdown: 1,141 documents (docs/ 142, test/ and tests/ 149, other 850), 0 failed to render;
- generated: 645 documents (labels, many with an icon whose id is dropped; long tag lines, 49 of 300 in chunks; 30 label documents, all in chunks);
- compared 1,786; different: 0;
- `splitIntoRenderChunks` alone: 30,000 random documents, 11,905 cut, different: 0.

Reading of the code, same conclusion: `labels` only receives names that pass `LABEL_NAME` (`mystInlineTransforms.ts`, `normalizeAnchors`), the same characters as the new id expression; every match of `HTML_OPEN_OR_CLOSE` ends with `>`.

## C6

C6 PASS carried from f819ef2: the timed functions are unchanged; the posted body gave the figures when last read (at 5d28578).
It gives before and after for 2,000, 4,000, 8,000 labels and 50, 100, 200 KB, names one machine, and says each step was timed alone, median of 3.
Re-timed at f819ef2 with the Coder's `c6-timings.mjs` on my two builds (`c6-timings.log`): before 537 / 2,027 / 7,983 ms and 433 / 1,632 / 6,499 ms; after 2.2 / 4.5 / 10 ms and 0.3 / 0.6 / 0.9 ms. Same order as the PR's figures; they are a report.

## C7

C7 PASS carried from f819ef2: `incrementalRender.ts` changes are the same; the posted body, last read at 5d28578, had the "Known gaps" points.
It names the citation and role scans of `markdown-it-myst`, the footnote tail and the stack overflow as not done, and tables the four neighbouring scans (`FOOTNOTE_SYNTAX`, `DIRECTIVE_NAME_OR_LABEL`, `BRACKET_TEXT`, `normalizeAnchors`).

## C8

C8 PASS dd299b5: the log entry survived the union merge, the two scenarios do not collide with the base's, and the lint job is green.
`git diff 83f57f8 dd299b5 -- requirements/tiers/log.md`: 8 lines added, none removed: the CR-686 entry (MYST-010 S5, WORK-015 S18), after the CR-685 entry under `## 2026-12-26`, a blank line before `## 2026-12-25`.
`git grep -nE "^(<<<<<<<|=======|>>>>>>>)|^## 2026-12-2[56]|^### ..." dd299b5 -- requirements/tiers/log.md CHANGELOG.md src test`: no conflict marker; each date and entry heading once.
The base adds only GFM-007 S13, so S5 and S18 do not collide.
Carried from f819ef2 (SwRS and test patches unchanged): MYST-010 S5 and WORK-015 S18 each have a verification note and `tested_in_files`; `@tests_req` at `scanCost.test.ts:86`, `:109` and `scanEquivalence.test.ts:374`, `:432`; `@implements_req` on `resolveAnchorIds` and `splitIntoRenderChunks`. S5 is narrower than the specification's "no id is duplicated", recorded as a Known issue (`repeated-label.log`: 2 `id="x"` on base and head).
`just requirements-lint`: not run by me; CI `static` pass at dd299b5.

## C9

C9 PASS dd299b5: the PR's CI is green at the pushed head; `just check` passed before the first push.
CI: `gh pr checks 815` (run 51918512842), saved in `verifier/evidence/ci-watch-dd299b5.log`; `gh pr view 815 --json headRefOid,baseRefOid` gives dd299b5424db5cdc8c97d2cf4f7f206252c91039 and 83f57f8fe298db765050e7d49d326e81dbb22570. static, static-unit, static-windows, static-windows-unit, security, visual 1-4, equality 1-4, visual-scope, viewer-graph, embed, report, checks: pass; skipped: integration, acceptance, stress, perf, gallery, toc-loop, release-check, tag-release, release, pages (none failed).
Gate (carried from f819ef2: the run before the first push): `work/gates/just-check.log`, first line `check: format passed (0.4 s)`, last line `check: passed`; `chantier handoff CR-686`: `before first push at f819ef2: just check: pass`. No `just check` run at dd299b5 is recorded; the CI above is the proof at this head.

## Not judged

The PR description is outside a full pass. Boxes that named f819ef2 at the last pass may still do so.

## CHANGELOG

`git diff 83f57f8 dd299b5 -- CHANGELOG.md`: one line added (CR-686), no line removed; the CR-685 and CR-684 lines stay below it.
