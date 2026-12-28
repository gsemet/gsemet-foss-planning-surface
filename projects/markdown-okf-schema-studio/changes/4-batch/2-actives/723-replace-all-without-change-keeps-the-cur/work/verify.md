# CR-723 verification

Result: VERIFIED. C1 to C5 and the S9 row are met at the pushed head (PR 866), after the stack restack.
Head: 17dedea9bf708332af5d7407394e887f8ad3077e
open: none
Worktree at this head, clean, when the verdict was recorded (see "The move").

## The move (delta pass)

Judged before: head `4a0406b6` on base `68d0e104`. The prompt named `95768cb4` on `2d9cffef`. While this pass
waited for CI, the branch was pushed again: `17dedea9` on `main` `c055fb2f` (`gh pr view 866`, `git ls-remote origin`).

- `git rev-parse 95768cb4^{tree} 17dedea9^{tree}`: both `e68918ade37135ad79fe2a2902960973d4843f19`. The bases
  `2d9cffef` and `c055fb2f` also share one tree (`34a10ff8`). `git range-diff` of the two commits: `=`.
- `git range-diff 68d0e104..4a0406b6 2d9cffef..95768cb4`: only the context around the CHANGELOG line differs.
- Conflict resolution, judged at 17dedea (same tree): `git diff --numstat` from the base gives CHANGELOG.md 1 added,
  0 removed; the CR-723 `fix:` line sits above the CR-720 line under Unreleased and no base line is lost.
  `git grep` for conflict markers in CHANGELOG.md, requirements, src and test: none.
- The base gained frontmatter link focus code (`contentPatch.ts`, `linkTooltip.ts`, `contentMorph.ts`, one selector
  in `runtimeHarness.ts`). It did not touch `findBar.ts` or the two test files of the CR.

## Claims

C1: met. carried from 4a0406b: `findBar.ts` and its tests are unchanged by the move; they run in CI at 17dedea (C5).
At 4a0406b: `node --test` on `findBar.test.js` and `ownScroll.test.js`, 97 of 97 pass, "a Replace all that changes
nothing makes the first match current" fails on the base `findBar.ts` with `'2 of 3'` (`verifier/evidence/`:
`head-tests.txt`, `base-tests.txt`); real flow "1 of 3" for the same text and `$&`, page text unchanged
(`probe-head.txt`, `probe-base.txt`).

C2: met. carried from 4a0406b: same files unchanged. "a Replace all that changes nothing, answered after the reader
moved, keeps their match" passed; real flow "3 of 3" after the answer.

C3: met. carried from 4a0406b: same files unchanged. "goes to the first match without moving the page" and "leaves
the folded section of the first match folded" passed, and both failed with `showCurrent(false)` put in place of the
fix (`mutant-showcurrent.txt`).

C4: met. carried from 4a0406b: the test differs from the base by the same one line, and no assertion was removed
(`git diff --numstat` at the new head: tests 32 and 43 lines added, 0 removed). The base changed the content patch
(frontmatter link focus only); the later-update test runs in the unit job at 17dedea (C5).

C5: met. Judged at 17dedea. `gh pr checks 866` after the watch ended (`wait-end exit=0`,
`work/gates/verifier-ci-17dedea.txt`): every job that ran passes (static, static-unit, static-windows,
static-windows-unit, security, visual 1 to 4, equality 1 to 4, viewer-graph, embed, report, checks).
integration, acceptance, stress, perf, toc-loop, release-check, gallery, release, pages and tag-release are
skipped. CI run 52366016388: `headSha` 17dedea9, conclusion success. static-unit log: `unit passed (294.6 s)`,
`ci-static: passed` (it names no test); `test:unit` in `package.json` takes `out/test/page/**/*.test.js`, so the
two test files of the CR are in it. The run for 95768cb (52365314016) was cancelled by the new push: it is no
proof. `just check` was last noted at 4a0406b and was not run again here.

## S9 row and the specification's behaviour table

S9: met. carried from 4a0406b: the requirement row, its verification note, the log entry and the `@tests_req`
markers are the same lines in the CR's patch; the CHANGELOG line is judged above; static passes at 17dedea.

Behaviour table (typing, option or reopened bar before the answer; changed, refused and same-text Replace):
carried from 4a0406b: `findBar.ts` is unchanged by the move (`probe-row3.txt`).

## Look

Carried from 4a0406b: no new or changed image; none opened again.

## Notes

- Not judged in this pass: the PR's description. The Driver's last `ship` record says it still names 4a0406b.
- Real VS Code was not run (CI skips it on a pull request).
- Background tasks: two CI watches, the first stopped with `TaskStop` when the head moved, the second ended by itself.
