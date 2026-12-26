# CR-690 verification

Result: VERIFIED. Delta pass after the restack onto main 8ff00b5e and one removed comment line; C1 to C10 hold.
Head: a5698cc0b864644df446d2b84f63018c63c7f18c
open: none
PR description as posted on 829: holds against the diff and the proofs below; 1 wording fault.

Delta pass, 2026-12-26 18:24-18:28 UTC. `gh api .../commits/main`: 8ff00b5e. PR https://github.com/gsemet/markdown-okf-schema-studio/pull/829: head a5698cc0, base main, draft, open, one commit, MERGEABLE. Worktree clean at the head.
Earlier pass: 789b81ab on 17f10de5. `git range-diff`: besides context lines of `delivery/index.md` (SwRS-050 and 051 from the base), the only change is one comment line no longer added in `test/build/test_workflows.py`; `git diff d48fe345 a5698cc0` is that line alone.
The dry run claim of the body holds: `git rev-parse <sha>:<path>` gives the same blobs at 789b81ab and a5698cc0 for `release.yml` (d58ef477), `.github/release-tools/package.json` (c9248189) and its lock (3ed76cc9). `release.yml` is also the same at both bases (4897b504). The base move does change sources, `package.json`, the lock and `justfile`, so that run's VSIX is not a build of a5698cc0; the body says the run was made before the rebase.
CI at the head: 18 check runs `success`, 10 `skipped`, none failed (`commits/a5698cc0.../check-runs`; merge 1ab89c46 into 8ff00b5e).
Read-only on the forge: nothing dispatched, published or changed; the latest `release.yml` run is still 51950645619. No image to look at. No background task started.

## C1: rights

C1: PASS, carried from 789b81a: `release.yml` is the same blob.

## C2: release tests

C2: PASS, judged at a5698cc.
- Head: CI job `static` (160740392930): `check: release-tests passed (108.6 s)`. Driver's log `work/gates/release-tests-r3.log`: `1016 passed in 147.34s`, `exit 0`, on d48fe34 plus the uncommitted `test_workflows.py`, which are the committed bytes. Not run again here.
- Base: `git archive 8ff00b5e` in a scratch folder, the four changed test files of a5698cc0 copied over it, `pytest -n 0`: `34 failed, 126 passed in 23.39s` (`verifier/evidence/c2-new-tests-on-base-8ff00b5.log`). Run here because the body states it at a5698cc and no run at that head existed.

## C3: workflow lint and security

C3: PASS, carried from 789b81a: actionlint ran on `release.yml`, the same blob at head and at base now. CI job `security` (160740392654) `success` at a5698cc.

## C4: the build job on the branch

C4: PASS, carried from 789b81a: dry run 51950645619; `release.yml` and the publish tools are unchanged, and the owner's order is not to dispatch it again. Environment read again: `custom_branch_policies: true`, branches `main` and tags `v*` only.

## C5: the hand-over on real files

C5: PASS, carried from 789b81a: the replayed `Check the files` script is in the same `release.yml`.

## C6: the dry run published nothing

C6: PASS, carried from 789b81a: the same run, and no `release.yml` run since (`gh run list --workflow release.yml`).

## C7: the publish tools alone

C7: PASS, carried from 789b81a: `.github/release-tools/package.json` and its lock are the same blobs.

## C8: the same published files

C8: PASS, carried from 789b81a: the names of the release files come from `release.yml`, unchanged.

## C9: documents

C9: PASS, carried from 789b81a: the range-diff shows the CR's document hunks unchanged; the base's lines in CONTRIBUTING, `ci.guidelines.md` and `ci.yml` add no release or publication rule.

## C10: what the PR body names

C10: PASS, judged at a5698cc on the body as posted: step 1 **Done** (environment read, C4), step 2 **Not done** (`environments/release/secrets` still lists `COPILOT_GITHUB_TOKEN` and `VSCE_PAT`); the workflows left out, the exception to rule 1, the publish tools run by the job with the token and what only the next release proves are named, in text unchanged since 789b81a.

## PR description

Read with `gh pr view 829` (`updatedAt` 18:24:04Z); same text as `work/pr-body.md` but for a final newline; no username or home path. Since the body judged at 789b81a only Test plan lines changed; the mermaid block, the table and the sections are unchanged (rendering carried). No image, no `STALE`.

| Changed stated fact | Proof |
| --- | --- |
| dry run at 789b81a, before the rebase; files same at a5698cc | blobs above |
| 34 failures on the base, at a5698cc | C2, run here |
| `requirements-lint` passes in CI at a5698cc | job 160740392930: `check: requirements-lint passed (156.7 s)` |
| `release-tests` passes 1016 at a5698cc | `release-tests-r3.log`; CI `release-tests passed` |
| publish tools and actionlint | C7, C3 (run at 789b81a, files unchanged) |
| Review: approved at a5698cc | `log CR-690`: "move d48fe34..a5698cc0 (r3 committed) inspector approved at a5698cc0" |
| CI green at a5698cc | check runs above |

Wording: Test plan: "on the base branch or on this one (at a5698cc)" -> "on the base branch or on this one (run at 789b81a; these files are the same at a5698cc)"

## Noted, not judged

`brief CR-690` still shows the wait w1 (asked 10:35) as open, though the Driver's notes record its answer.
