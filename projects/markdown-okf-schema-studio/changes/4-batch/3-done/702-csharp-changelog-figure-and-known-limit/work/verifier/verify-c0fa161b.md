# CR-702 verification: NOT VERIFIED

Head: c0fa161bb07e75a39cdef831813ba94ba8df42ca

C1 to C6 hold. The one fault is in the PR description.

Failed:
- PR (see "PR description"): the decision to accept the slow line, taken without the owner, is not listed under "Autonomous decisions".
- C7 (see "C7"): UNVERIFIED, left to the Driver; CI was still running.

## Conditions

Worktree clean at the head, before and after my one command (`git status --short` empty). `git ls-remote origin`: branch at c0fa161b, `main` at 98d52a9f, the head's parent.
Run by me: `just requirements-update` (C5) and read-only `git` and `gh` commands. No test, no gate, no new measurement. No image, none in the PR: text-only change.
All claims are judged at c0fa161bb07e75a39cdef831813ba94ba8df42ca. "CR-684" below is its folder under `changes/4-batch/3-done/`.

## C1

C1 holds. `git diff --numstat origin/main...HEAD`: `CHANGELOG.md` 1+ 1-, `requirements/tiers/log.md` 1+ 1-, `SwRS-MDOKFSTUDIO-GFM-007.md` 1+ 0-, `src/core/render/highlight.ts` 2+ 1-.
`diff` of the `+`/`-` lines of `git diff origin/main...HEAD` and of `git show e07a25de`: identical; `git patch-id --stable` gives b60936389c3a30b6257b1b58add2e6539c18e440 for both.

## C2

C2 holds. `git diff origin/main...HEAD`, `highlight.ts`: one hunk, ` * machine.` becomes ` * machine, except C# with a very long name in a non-Latin script: 4.1 to 7.2 s, as with the` and ` * published grammar.`, inside the comment of `MAX_COLOURED_LINE_LENGTH`.

## C3

C3 holds. `git grep -n -i -E "second and a half|the known issue on C# is removed" HEAD -- CHANGELOG.md requirements src`: no output, exit 1.
A wider search (`and a half|known issue on C#`) finds only the new "is narrowed" bullet and three "one and a half" lines of other requirements.

## C4

C4 holds. `git grep` of `4.1 to 7.2 s` and `non-Latin` at the head: `CHANGELOG.md:5`, `log.md:9`, `SwRS-MDOKFSTUDIO-GFM-007.md:175`, `highlight.ts:80`, all naming a very long name in a non-Latin script and that figure.
CR-684 `work/verify.md`, "C2": `struct S { catch (` + `ж` repeated, 5.6 to 7.2 s at the head (published 5.5 to 7.1 s), then 4.8, 4.1, 4.1 s through `renderMyst`.
The other CHANGELOG figures have a source too: "took over 15 seconds" in CR-684 `work/scratch/r4/published-times.log` (`delegate twice`, `int twice`, `three runs`: still running at 15 s); the same runs, rewritten, 22 to 138 ms in `work/measures.md`, "Several runs of spaces".

## C5

C5 holds. `just requirements-update` at the head: `requirements-log: unchanged`, `0 files updated`, `0 indexes updated`, `0 requirement OKF projections updated`; `git status --short` empty afterwards. Its warnings do not name GFM-007.
`requirements-lint` not rerun: `check: requirements-lint passed (475.0 s)` in `work/gates/just-check-c0fa161b.log`.

## C6

C6 holds. `work/gates/just-check-c0fa161b.log`: first line c0fa161bb07e75a39cdef831813ba94ba8df42ca, `unit`, `release-tests` and `requirements-lint` passed, `check: passed`, `EXIT 0`.
Before the push: `chantier log CR-702` has `before first push at c0fa161b: just check: pass` at 08:22:26Z and `push ... head=c0fa161b` at 08:22:34Z. Rebased head: parent is `origin/main`.

## C7

C7: UNVERIFIED (not mine: the Driver reads it from the forge). `gh pr checks 824` at my last read: `visual-scope` pass; `static*`, `security`, `embed`, `viewer-graph`, `visual` 1 to 4 and `equality` 1 to 4 pending; the real-window and release jobs skipped.

## PR description

Posted body (`gh pr view 824`, head c0fa161b, draft, base main) equals `work/pr-body.md` but for a final blank line.

Claims, all hold:
- Old changelog figure: the `-` line of the diff; `git blame origin/main` gives it 98d52a9f, the merge commit of #819 (`gh pr view 819`).
- 4.1 to 7.2 s, same as the published grammar: see C4. "extension behaves as before", "no code", "no visual change": C2. "No line is added": C1 numstat.
- Requirement statement and scenarios unchanged: the only hunk in GFM-007 is one bullet of "Verification notes".
- Release step: header of `scripts/changelog_refs.py` (blame gives a reworded line the later commit); `release-process.guidelines.md` step 5 asks for the check by hand.
- "`just requirements-update` leaves nothing more": C5. "`just check` passes": C6. "New or changed tests: none": no test file in the numstat.
- "Review: approved, committed as c0fa161": log note `r1 inspector approved at 98d52a9f` (uncommitted tree), move `head=c0fa161b`; the `+`/`-` lines of `work/scratch/inspector-diff-1.patch` equal those of the head's diff. "CI green" unchecked: right.

Fault: **a decision is dropped.** The specification ("Where the decisions come from") and CR-684 `02-answers.md`, "Round 5", record that the Chief of Staff, not the owner, accepted very long non-Latin names as a limit, outside the earlier 3 s evidence, with no further speed work. The posted body states the time but not that it is accepted and left as is, nor that an agent decided it: it has no "Autonomous decisions" section. `.agents/guidelines/pull-request.guidelines.md`: "A decision an agent took without the user is listed in the PR body under "Autonomous decisions"." The body of #819 lists the time under "Known gaps" as not verified, not this decision (round 5 came after its merge).
Way out (body only, no commit): add before "Blast radius" or after it

```markdown
## Autonomous decisions

- A C# line with a very long name in a non-Latin script is accepted as a limit, with no further speed work: the published grammar of Shiki takes the same time, so it is not a regression.
```

## Wording

Wording: Summary: "such a line takes 4.1 to 7.2 s on a loaded Windows 11 machine" -> "such a line can take several seconds (4.1 to 7.2 s measured on a loaded Windows 11 machine)"
Wording: Summary: "the published grammar of Shiki" -> "the published C# grammar of Shiki, the library that colours code blocks"
Wording: Changes: "the known issue of `SwRS-MDOKFSTUDIO-GFM-007`" -> "the known issue of the code highlighting requirement (`SwRS-MDOKFSTUDIO-GFM-007`)"
