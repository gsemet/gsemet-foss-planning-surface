# CR-686 verification

Result: VERIFIED (C1 to C9)
Head: f819ef29adb74fafc00730682534fe40af31327d
open: none

## Method

Judged SHA for every claim: f819ef29adb74fafc00730682534fe40af31327d. Base: 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0 (the PR's base branch).
Both were rebuilt from `git archive` into ignored folders `out/verify-base` and `out/verify-head` of the worktree (`tsc -p`, both exit 0), removed afterwards. They are under `out/`, not `work/scratch`, so that `node_modules` resolves.
Running the two new test files is the card's way out: this CR adds these checks. No suite, lint or gate was run.
Logs are in `verifier/evidence/`. No image: no visible change.

## C1, C2

C1 PASS f819ef2: the cost test of the label ids is red on the base build and green at the head.
C2 PASS f819ef2: the cost test of the tags of a line is red on the base build and green at the head.

Command: `node --import ./scripts/register-myst-patches.mjs --test out/verify-{base,head}/out/test/core/render/scanCost.test.js` (the head's test file compiled against each build).

| Build | Exit | Labels, characters read per character (100, 200) | Tags (200, 400) |
| --- | --- | --- | --- |
| base 0a076aa | 1, 2 tests fail | 101.01, 201.00 | 108.67, 208.67 |
| head f819ef2 | 0, 2 tests pass | 2.01, 2.00 | 8.01, 8.00 |

On the base, both failures are the cost assertion ("the cost per character grows with the size"), which comes after the result assertion. Logs: `scanCost-base.log`, `scanCost-head.log`.

## C3

C3 PASS f819ef2: neither cost test reads a clock or sets a time limit.
`test/core/render/scanCost.test.ts` read whole in the diff: it counts characters only. `grep -nE "performance|Date\.|hrtime|setTimeout|timeout|duration|cpuUsage"` on it: no match (exit 1). Both helpers restore what they replace in `finally`.

## C4

C4 PASS f819ef2: both comparisons are green.
Command: `--test-name-pattern="an anchor icon gets the id|a document is cut where it was"` on the built `scanEquivalence.test.js`, exit 0, 2 pass:
- labels: 20,000 texts, 15,336 changed, 5,574 with a placeholder removed;
- tags: 600 documents, 362 cut into chunks, 262 of them cut elsewhere than without their tags.

The same test file on the base build also passes with the same counts (`scanEquivalence-base.log`), so the references kept in the test reproduce the earlier code on these inputs. No existing assertion changes: `git diff --numstat 0a076aa HEAD -- test` gives 126/0 and 102/0.

## C5

C5 PASS f819ef2: base and head give identical results.
Command: `verifier/c5-compare.mjs` (my own script; compares whole HTML, every chunk and the diagnostics), exit 0, log `c5-compare.log`:
- tracked Markdown: 1,141 documents (docs/ 142, test/ and tests/ 149, other 850), 0 failed to render;
- generated: 645 documents (labels, many with an icon whose id is dropped; long tag lines, 49 of 300 in chunks; 30 label documents, all in chunks);
- compared 1,786; different: 0;
- `splitIntoRenderChunks` alone: 30,000 random documents, 11,905 cut, different: 0.

Reading of the code, same conclusion: `labels` only receives names that pass `LABEL_NAME` (`mystInlineTransforms.ts`, `normalizeAnchors`), the same characters as the new id expression; every match of `HTML_OPEN_OR_CLOSE` ends with `>`.

## C6

C6 PASS f819ef2: the posted PR body (`gh pr view 815`; equal to `work/pr-body.md` but for a final newline) gives before and after for 2,000, 4,000, 8,000 labels and 50, 100, 200 KB, names one machine, and says each step was timed alone, median of 3.
Re-timed with the Coder's `c6-timings.mjs`, pointed at my two builds (`c6-timings.log`), same machine model: before 537 / 2,027 / 7,983 ms and 433 / 1,632 / 6,499 ms; after 2.2 / 4.5 / 10 ms and 0.3 / 0.6 / 0.9 ms. Same order as the PR's figures; they are a report.

## C7

C7 PASS f819ef2: the posted body, under "Known gaps", names the citation and role scans of `markdown-it-myst`, the footnote tail and the stack overflow as not done, and tables the four neighbouring scans (`FOOTNOTE_SYNTAX`, `DIRECTIVE_NAME_OR_LABEL`, `BRACKET_TEXT`, `normalizeAnchors`). The three expressions are still in `incrementalRender.ts` at lines 103, 108, 112.

## C8

C8 PASS f819ef2: SwRS-MDOKFSTUDIO-MYST-010 has S5 and SwRS-MDOKFSTUDIO-WORK-015 has S18 (next free numbers after S4 and S17), each with a verification note and `tested_in_files`; `@tests_req ...#S5` at `scanCost.test.ts:86` and `scanEquivalence.test.ts:374`, `#S18` at `:109` and `:432`; `@implements_req` added on `resolveAnchorIds`, present on `splitIntoRenderChunks`; dated entry in `requirements/tiers/log.md`.
`just requirements-lint`: not run by me; `work/gates/just-check.log` line `check: requirements-lint passed (301.1 s)`, and CI `static` success at f819ef2.
S5 says "an icon does not repeat an id that a heading or figure already carries", narrower than the specification's "no id is duplicated", recorded as a Known issue. Checked: a label written twice gives 2 `id="x"` on base and on head (`repeated-label.log`).

## C9

C9 PASS f819ef2: `just check` passed before the push and the PR's CI is green at the head.
Gate: `work/gates/just-check.log`, first line `check: format passed (0.4 s)`, last line `check: passed`, written 03:56 after the head's commit (03:44). The log names no SHA; the SHA is from the note in `chantier handoff CR-686`: `before first push at f819ef2: just check: pass`. `git merge-base --is-ancestor origin/main HEAD`: exit 0 (local refs, not fetched).
CI: `gh pr view 815 --json headRefOid,statusCheckRollup`: head f819ef29adb74fafc00730682534fe40af31327d; static, static-unit, static-windows, static-windows-unit, security, visual 1-4, equality 1-4, visual-scope, viewer-graph, embed, report, checks: SUCCESS; skipped: integration, acceptance, stress, perf, gallery, toc-loop, release jobs (none failed).
