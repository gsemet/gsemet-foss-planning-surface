# CR-125 description pass: VERIFIED

Head: 10f314113f0677e591540a6b0be225ee848d0c22
open: none
Posted body of PR 105 equals work/pr-body.md (apart from the final newline). Wording: 3, at the end; the first one (dependency on #107) matters before any merge.

## Checks (all at 10f3141)

Judged: what changed since `scratch/pr-body.checked-1.md` (`git diff --no-index`), and what the move to base `main` and round 3 make the text owe.

- Posted text and head: `gh pr view 105 --json body,headRefOid,baseRefName`; `headRefOid` 10f3141..., base `main`, draft; `diff` with `work/pr-body.md` shows the final newline only; no `STALE` mark.
- Renders: `bodyHTML` (GraphQL) has the sections, the table, the code block and the task lists; no image, so no image look. No login name or home folder in the body.
- Matches the diff: judged on the CR's own diff, `git diff --stat 661a085..10f3141` (21 files; 661a085 is the CR's base, head of #107). Command, `marker_counts`, docs, skills, SwRS-021, showcase are there; scaffold (`src/okf_schema/data`), `DEFAULT_CONFIG`, `README.md` and both `okf-rec` pages are not.
- Against `main` the forge also shows the three commits of #107 (`gh pr view 105 --json commits`; #107 `OPEN`, head 661a085, base `main`). That text belongs to #107's description; not judged a missing change here (see Wording 1).
- "Nothing is lost or gained", "trace it again with this version": verify.md C3, C4 and C6 (the exact error message).
- Checked boxes "preflight", "no new warnings", "Local gate": `work/gates/20261227-010927.log`, first line names 10f3141, `2596 passed, 16 skipped`, docs `build succeeded.`, `result: pass at 10f3141...`; 0 lines matching `warnings summary`, `N warnings in`, `WARNING:` or `Warning:`.
- "Review: approved at 10f3141": Driver's note `move cedae78..10f3141 (changelog line) inspector approved at 10f3141` (`log CR-125`).
- "Verified at 10f3141 ... shells available on Windows": verify.md C4, C7, C9, all made again at this head.
- "CI at 10f3141": `gh pr checks 105`: `preflight (3.12)`, `preflight (3.13)`, `macos`, `cross-platform (windows-latest)` pass; `publish-requirements-site`, `tag-release` skipping.
- "Linux and macOS are covered by CI alone": `.github/workflows/ci.yml` runs `preflight` on `ubuntu-latest` and `macos` on `macos-latest`; the gate and verify.md ran on Windows.
- "several 0.22.0 entries" in `marker_scan` (`git blame` on the docstring in `core.py`, `git merge-base --is-ancestor <sha> origin/main`): af531b5 (this change, not in main), 626c83f (#107, not in main), 201412a (junction refusal, already in main). Holds, but see Wording 2.
- Gaps and decisions: no `UNVERIFIED` claim, no uncaptured pair beyond the shells the body names, no accepted failed claim; round 3 changed a test assertion only. No `issue:` line in the specification, so no ticket to name.

## Wording

Wording: Description: "" -> "Depends on #107: merge it first. Until it merges, the diff of this pull request against `main` also shows its changes; this description covers only the changes added on top of it."
Wording: Known gaps: "one from this change and the others from changes lower in the stack." -> "one from this change and the others from earlier changes."
Wording: Known gaps: "The long gate ran on Windows only" -> "The local `just preflight` ran on Windows only"
