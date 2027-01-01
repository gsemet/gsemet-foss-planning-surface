# CR-716 verification: NOT VERIFIED

Head: 063eba6b8657c9a4322757a4776171fb65ab9400
- FAILED (C7): three self-check questions of the release notes are answered no
- FAILED (C8): one figure is attributed to the wrong case; the code-line limit line drops the other limits
- FAILED (A1): one line of "Release notes to add" (CR-752, labels) is missing from the notes
- FAILED (C11): local preflight failed, also in its security stage (not only the plugin check); CI `static` and `checks` red
- UNVERIFIED (C11): Copilot plugin promotion (not dispatched) and preflight's plugin check; `audit`, `requirements-report`, `requirements-lint` at this head
- UNVERIFIED (C12, C13, C14, C15, C16): publication has not happened
- UNVERIFIED (N1): whether known issues recorded in merged pull requests, beyond the three in the notes, still hold
Do not promote at this head: fixing the notes changes the head, and acceptance must follow it.

## Claims

All at 063eba6b8657c9a4322757a4776171fb65ab9400 unless a claim names another SHA. Paths are relative to the worktree, `verifier/` to the work folder. No test, gate or check was run by this pass.

C1 VERIFIED (the stack, per the amendment). `gh pr view <n> --json state,headRefOid,statusCheckRollup` and `chantier log`: #914 merged at e82ba90, `checks` SUCCESS, verdict VERIFIED at e82ba90; #913 at 403fc525b, same, VERIFIED at 403fc525b; #922 at 16c5344, `checks` SUCCESS, VERIFIED carried from 9f0ce51 (`carry` event). `git log --merges v1.18.0..HEAD`: none. Remark, outside C1 as amended: #837 merged at 1fc3ecc, its last recorded verdict is at 9160101.

C2 VERIFIED. `git log v1.18.0..e75de2396^` holds #837, #914, #913, #922; no Dependabot commit after #914 (`git log 370fe8d91..e75de2396^ --author=dependabot`: empty). The owner's later decision puts every batch-16 CR in 1.19.0. No mention of draw.io or Excalidraw element comments in the notes (`grep -iE "excalidraw|draw\.io|drawio"` on the two files: empty).

C3 VERIFIED (e5a8b1106). `gh run view 53029106976`: push on `main`, headSha e5a8b1106238beda33164b51673f48d7c02c48f4, equal to `git rev-parse e75de2396^`; attempt 1; `integration (1..3)`, every `acceptance` shard, `stress (1)`, `stress (2)`, `perf`, `checks`: success.

C4 VERIFIED. `git diff origin/main..HEAD`: package.json, package-lock.json, plugin.json, .claude-plugin/plugin.json, .codex-plugin/plugin.json and the three catalogs carry 1.19.0 (the pin commit 063eba6b8 sets `copilot-plugin-v1.19.0`). `## Unreleased` is empty above `## 1.19.0 - 2026-12-31`. No `Signed-off-by` in `e5a8b1106..HEAD`.

C5 VERIFIED. CHANGELOG.md line of CR-651 ends `(commit e2099325d, CR-651 edge-grip-flicker, PR #760)`.

C6 VERIFIED. `verifier/match-refs.py`: every 1.19.0 line has a commit in `v1.18.0..e75de2396^` and a pull request. `verifier/pr-map.py`: every `feat`, `fix` and `perf` commit of the range belongs to a pull request a line names (none left). `verifier/line-commit.py`: every named commit is in its line's pull request. Remark: the eight CR-709 lines name da0de58a7, the docs commit that added them, not the fix commits.

C7 FAILED. `just release-notes-check` itself passes: job `static-windows` of run 53033655490, `check: release-notes-check passed`. The procedure's "Self-check", read on `docs/releases-notes/2026-12-31-v1.19.0/`:
- Q1, Q2, Q3, Q5, Q7, Q8, Q10, Q11: yes (bullets: 20 words and one sentence at most, `verifier/count.py`: no offender).
- Q4 NO: the three smaller changes "Find and replace", "Comments", "Undo" are fixes (CHANGELOG `fix:` of CR-679, CR-671, CR-705) and do not start with "Fixed:".
- Q6 NO: two behaviour changes have no `Changed:` line and are nowhere in the notes: "A copied local image now pastes as its alternative text" (CR-719 line) and an external link clicked in edit mode now only edits its block (CR-708 line). `grep -ciE "alternative text|pastes as|external link"`: 0.
- Q9 NO: `hidden-comments.png` shows the floating toolbar in both halves; "Images" says no toolbar.

C8 FAILED.
- Wrong: "Long runs of `[` or `[^` render in 0.2 s, were 5 to 25 s (Node)". The CR-701 line gives 5.0 s (`[^`) and 10.8 s (`[`); 24.5 s is a long citation key, another case.
- Incomplete: "Changed: code lines over 3,000 characters now show as plain text." The spec asks for "the other limits of CR-678": 1,000 in Markdown, Haml and blocks with a Ruby HAML heredoc. `grep -ciE "haml|1,000 in"`: 0.
- The other three required lines are in the visible part (export again, toctree `]` class, long-lines known issue).
- The five table rows match the CR-685, CR-730, CR-728, CR-668 and CR-687 lines with their conditions; the other figures of "Details" match their lines.
- Remarks: "source over 50,000 characters as an error, with line and column" joins two separate statements of the CR-717 line; "19 ms to 11 ms" drops that keystroke-to-preview time does not measurably change; "7.9 s to 7 ms" drops "step timed alone"; "Details" names no runs, load or measured version.

C9 VERIFIED. Each of the five images opened: mermaid highlights (group, box, arrow), PlantUML component with the Comment button, label field open, before/after comment chips, performance bars equal to the table. No user name or home folder. PNG, 900 to 1100 px wide, at most 570 high. Folder holds no clip and no docs diagram. Remarks: the PlantUML alt text says the button is "beside" the component, it lies over it and hides its name; the toolbar is counted in C7.

C10 VERIFIED (content only; the description is not judged in this pass). `verifier/body-compare.py` on the posted body of #926: notes equal; thread equal once the added sentence "A draft that the owner posts." is removed. Image links point at e75de2396, same images. A change of the notes needs a new body.

C11 FAILED, and UNVERIFIED in part.
- Local preflight (`work/preflight.log`, sourceCandidate 063eba6b8): `preflight` failed. `ci-static` stopped at `copilot-plugin-release-check`, "has not been accepted" (expected before promotion). `ci-security` also failed: `BLOCKING semgrep: test/integration/acceptanceRunner.ts: semgrep.js-shell-command`; `security-scan: FAILED for commit 063eba6b8…`. This is not the plugin check, and the status note of 20:50 does not report it.
- The same head passes that stage on Linux: job `security` of run 53033655490, `security-scan: passed for commit 063eba6b8…`, `ci-security: passed`. The file is unchanged by this release (`git diff origin/main HEAD -- test/integration`: empty). So promotion alone will not make the local preflight pass on this Windows machine. Not run on `main` by itself; no earlier record of the finding in the planning folder.
- CI dispatch run 53033655490 at 063eba6b8: `static` (same plugin acceptance error) and `checks` failed; `static-unit`, `static-windows`, `static-windows-unit`, `security`, `visual` 1-4, `equality` 1-4, `viewer-graph`, `embed`, `report`: success. Pull-request run 53033663126: `action_required`, not approved. #926 is a draft with no check in its rollup.
- UNVERIFIED: promotion (not dispatched); tag `copilot-plugin-v1.19.0` exists (`git ls-remote`), not promoted or accepted. `static` stopped before `check`, `audit`, `requirements-report`; `check` steps and the Sphinx tests passed in `static-windows`, which leaves `requirements-lint` out. `requirements-lint` passed locally before the pin commit (`work/check.log`), not at this head.

C12 UNVERIFIED: no version push, no tag `v1.19.0` (`git ls-remote`).
C13 UNVERIFIED: no Release VSIX run.
C14 UNVERIFIED: nothing published.
C15 UNVERIFIED: Pages not deployed from the tag.
C16 UNVERIFIED: no `04-report.md` or `retro.md` yet. No agent posted the thread is not checkable.

A1 (amendment, content of the notes) FAILED. `02-answers.md`, "Release notes to add": CR-752 "inserting a sample no longer takes the label of a block written directly under a list, a quote, a table or a footnote". The notes only say where the sample lands; `grep -ciE "label of a block|takes the label|\(label\)"`: 0. The CR-736, CR-753, CR-751 and CR-734 lines are there. The "Embedding API" section matches `git diff v1.18.0 HEAD -- docs/embed/api.d.ts` (two additions). Each CHANGELOG line has its mention in the notes (read through).

N1 (amendment, known issues of merged pull requests) UNVERIFIED in part. The notes carry three. #787 "Known gaps" records that Save is refused when a `% text` line follows the passage's block with no blank line; not in the notes. Whether it still holds at this head was not checked, nor were all 70 bodies judged one by one.
