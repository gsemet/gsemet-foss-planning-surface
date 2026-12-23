# CR-663 verification: NOT VERIFIED

Head: a26241bb7efb32da07c52f29932ff047675f47b5
Failed: "C7 The PR body says no launch had a render fallback" (false for the thread journey)
Failed: "C8 Specification part 4 is not reported"
Pass: cost, equality and existing tests, real flow, campaign must-hold lines, PR and CHANGELOG figures
Pending: PR jobs visual-2, visual-3, visual-4; heavy run not finished
To report: heavy run jobs integration (1) and acceptance (trust-security) failed, not explained (C11)
Wording: 3, at the end

Paths below are relative to `work/`. `$WT` is the worktree at the head, `$BASE` is `b25bc32e`.
No image in the PR or in my files; nothing visible changes, so there is no before/after screenshot.
No long gate is configured (`handoff CR-663`: "none in chantier.yaml"), so I ran none.

## C1 Scope of the pushed head (a26241bb): pass

- `git diff --name-only b25bc32e..HEAD`: 13 files; in `src/` only `core/mapping/rawCopyTree.ts`, `page/modules/commentPlanMemory.ts`, `page/modules/commentCompose.ts` (comment). No `.agents/changes/` path.
- `git diff --stat 50b826b5..HEAD`: CHANGELOG.md, requirements/tiers/log.md, SwRS REVIEW-014, test/page/modules/commentCompose.test.ts. No file of `src/`.
- `git status --short`: empty. `git rev-parse HEAD`: a26241bb7efb32da07c52f29932ff047675f47b5.

## C2 Cost tests fail on the base source and pass at the head (a26241bb): pass

I ran only the four added or changed test files, under the card's exception (the CR adds these checks).

`node --import ./scripts/register-myst-patches.mjs --test out/test/core/mapping/rawCopyTreeCost.test.js out/test/core/mapping/rawCopyTreeEquality.test.js out/test/page/modules/commentPlanMemory.test.js out/test/page/modules/commentCompose.test.js`

- Head (`verifier/tests-head.log`): tests 47, pass 47, fail 0.
- Same tests over the three base sources (`verifier/make-base-out.js`, `verifier/tests-base.log`): tests 47, pass 42, fail 5:
  three "nodes read for a selection ... do not grow" (actual 3001, expected 31), "a selection in a paragraph is read although a % comment line ..." (TypeError `toLowerCase`), "a Save in the middle of the page compares positions ..." (10096 comparisons at 100 threads, 160396 at 400).

## C3 Equality tests and existing tests (a26241bb): pass

- Equality tests pass in both runs of C2 (head and base).
- Existing assertions are unchanged except the one `coder/r1.md` states (`git diff b25bc32e..HEAD -- test`): rawCopyTreeCost "the probe calls that a level costs do not grow with the number of texts", which still asserts a non-zero count. commentCompose.test.ts only adds a test and an import.
- Chromium tests: `check-r2.log` "unit passed", "check: passed exit 0"; `$WT/out/reports/check/unit.log`: tests 8259, fail 0; threadChangeInChromium 7/7, threadCreateInChromium 7/7, commentInContainerInChromium 22/22; those three files are not in the diff. Run before the commit a26241bb on the same content; CI at a26241bb also shows "check: unit passed (402.6 s)" (static job 158122870735).

## C4 Real flow (a26241bb): pass

- `verifier/flow-selection.js b25bc32e`, real mouse selections on the built page, head bundle against base bundle: "13 of 13 cases post the same selection; differ: none" (lines, text, offsets; inside formatting, across blocks, list, table, admonition, inline code and math, both ends, code block, double and triple clicks).
- `flow-selection.js b25bc32e --comment-line`, a `% a comment line` in the source (`verifier/flow-selection-comment-line.log`): the base opens no box in 11 of 13 cases ("no box: Cannot read properties of undefined (reading 'toLowerCase')"), the head posts the selections.
- `debugger/save-split.js . --saves 2`, 2 MB with 400 threads (`verifier/save-flow-head.log`): box 19 and 17 ms, "box closed: true, result ok", marks 400 -> 401 -> 402, `previewThreadChangeApplied`, same lines and offsets as on base (312: 204/223; 587: 202/221).
- `scratch/comment-cases.js $WT` (`verifier/comment-cases-head.log`): "page ends with it" NO BOX; "end of a tight item" and "in a definition" NO BOX on the triple click only; a box in the other cases that show a Comment button. This matches the PR's Known gaps line on comment lines.

## C5 Campaign "Must hold" lines (after run at 50b826b): pass

carried from 50b826b: no file of `src/` changes up to a26241bb (C1). Campaign not run again.
Read from `debugger/before/` (b25bc32e) and `after/` (50b826b), both clean, failures 0, and the raw launch reports (`verifier/campaign-check.js`, `verifier/launch-renders.js`).

| Line | Result |
| --- | --- |
| Every launch of both journeys measured | 12 of 12 launches exit 0 |
| `comment`: 0 full page assignments, 0 threadChangeFallbacks | 0 and 0 in all 6 launches after |
| Compose box, 2 MB median more than 10 % lower | 213 -> 20.9 ms, -90.2 % |
| Save, 2 MB median more than 10 % lower | 1730.2 -> 936.4 ms, -45.9 % |
| No other median more than 10 % higher | every median of both journeys is lower |

Load at launch start: before 3, 2, 17, 20, 22, 12 %; after 3, 2, 2, 7, 3, 3 %. The one launch above 20 % (before, 500k-2) is named in the PR.

## C6 Figures of the PR body and the CHANGELOG line (a26241bb): pass

- `verifier/campaign-check.js` recomputes median and p95: every cell of both PR tables, the load table and the CHANGELOG figures (21/213, 936/1730, 8/57, 263/322 ms) match within rounding.
- Split table against `debugger/diagnosis.md` and `save-split.log`: host 864 (median of 1900, 840, 878, 834, 864), marks 688 (median of 219, 458, 688, 936, 1219), 77+46+12 = 135, rest 15; box 182, selection read 157. Match.
- "Three thread actions stay over 500 ms" (2727, 625, 1459): match.

## C7 The PR body says no launch had a render fallback (a26241bb): FAIL

Posted, Test plan: "All launches were measured, with no full page reload and no render fallback."

`node verifier/launch-renders.js`, in all 12 launches of both runs:
`comment: reloads 0 patches 0 threadChangeFallbacks 0  |  thread: reloads 0 patches 4 threadChangeFallbacks 2`

The thread journey fell back to a render twice in every launch. It does so on base too, so it is not a regression and no "Must hold" line is broken (they ask 0 for `comment` only). The sentence is false. `summary.md` lists fallbacks for `comment` only (`FALLBACK_JOURNEYS`).

Proposed: "All launches were measured, with no full page reload. Comment creation had no render fallback; the thread actions had two per launch, before and after alike."

## C8 Specification part 4 is not reported (a26241bb): FAIL

Specification, part 4: the thread profile "says how much of each action is work shared with Save. What is shared is fixed by part 3. A cause that is not shared is reported in the PR body with a proposed change".

- PR body: Known gaps only lists the durations of the first action, Reply and Delete. No shared part, no cause, no proposed change, and no statement that this was not analysed.
- `debugger/diagnosis.md`, "Part 4": "They share `applyThreadChange` and the plan memory, so Fix 1 applies to them. Their gain was not measured."

Way out: analyse the thread journey of `debugger/before-profile/` and report it, or say in Known gaps that the shared part and the remaining causes were not analysed (a departure from the specification, to be accepted as such). The two fallbacks of C7 are worth looking at there; I have not established which actions cause them.

## C9 Other statements and boxes of the PR body (a26241bb): pass

- Changes, Impacts, Autonomous decisions and Known gaps agree with the diff and `debugger/diagnosis.md` (about 250 ms removable parse; one scan of the source per thread; spans of removed nodes compared one by one).
- "New or changed tests": C2. "Requirements": diff (Known issue in REVIEW-014, markers, log entry); CI at a26241bb "check: requirements-lint passed". "Changelog": one `perf:` line in the diff.
- "Local gates": notes "before first push at 50b826b: just check: pass" and "r2 done: just check pass"; `check-r2.log`.
- "Review: approved at a26241b": Driver note "r2 approved at 50b826b, committed as a26241b".
- Evidence, Verified, CI green: unchecked, the Driver's.

## C10 Specification parts 1 and 5 (a26241bb): pass

The Save split in three parts is in the PR body (hottest functions: see Wording). The CHANGELOG `perf:` line gives the medians of the box and Save at 2 MB and 500 kB. A dated entry is in `requirements/tiers/log.md`. No requirement statement changes; REVIEW-014 gains a "Known issues" line.

## C11 CI at a26241bb: read, not all finished

PR run 51194847274 (`gh pr checks 781`):
- success: static-windows, security, embed, viewer-graph, visual-scope, visual.
- pending: visual-2, visual-3, visual-4.
- failure: static. Its log (job 158122870735): every `check` step passed, unit included; then `recipe audit failed`, "es-toolkit >=1.26.0 <1.53.1", GHSA-mc5p-3gj7-h877. The diff touches no package or lock file; PR #779 (the bump) is open. Not counted against the CR. `sphinx-check` and `requirements-report`, which follow `audit`, did not run.

Heavy run 51194854993 (head a26241bb), in progress:
- success: perf (the Driver's check), stress (1), stress (2), integration (3).
- failure: static (same audit cause).
- failure: integration (1), step checkbox-toggle, "Timed out waiting for the page to show the checkboxes of the current document version" (`webviewReady: false`).
- failure: acceptance (trust-security), step trust-004-s1-local-image, "Timed out waiting for the rendered Studio webview".
- The last two passed on main at b25bc32e (run 51125599389). Neither step is about comments or selection, and the specification asks only the perf job of this run, so they are not failed claims. Their cause is UNVERIFIED: the Driver should re-run them before merging.

## Wording

Wording: Known gaps: "make a Save on 2 MB take about 4.6 to 6.1 s" -> "make the host part of a Save on 2 MB take about 4.6 to 6.1 s"
Wording: Deliverables: "two full parses of the document, placement check" -> "two full parses of the document (`mystParse`), placement check"
Wording: Deliverables: "Page, highlight planning and marks" -> "Page, highlight planning and marks (mostly `compareDocumentPosition`, from the plan memory's overlap test)"
