# CR-703 description pass: VERIFIED

Head: 89d5c90c056e687cc13608592151a4d805ad8aef

open: none (wording suggestions at the end; none changes the verdict)

Posted body of PR 844 only, read with `gh pr view 844`. All lines below are judged at 89d5c90c056e687cc13608592151a4d805ad8aef. `D` = `work/scratch/description`.

## Checks

Posted text: `gh pr view 844 --json body` against `work/pr-body.md` differs by one trailing blank line; `headRefOid` 89d5c90, the head did not move; `git status --short` empty.

Rendering: headings, tables, the mermaid block and the five folds are well formed. The one image URL (commit 563bb5a) resolves with `curl -f`; `cmp D/posted.png evidence/work-007-settings.png`: same file. Look at the image: VS Code settings editor with the Studio groups and 21 settings; no user name, no home folder. `git diff --stat 75e4e6b 89d5c90 -- package.json`: empty, so "the settings are unchanged since" holds.

Diff: every item of Changes and Deliverables is in `git diff origin/main...HEAD` (visual scope list, ci.yml matrix, CHANGELOG line, `activation.ts`, `scrollSync.ts`, unit test, two WORK-020 rows, stock command check moved). No claimed change is missing. Documentation files are not listed (wording below).

CI: `gh pr checks 844`: all pass, heavy jobs skipped on the PR. `gh run view 52150144559`: success, attempt 2; attempt 1 had `static-windows-unit` cancelled at 913 s. Matches the checked CI box.

Test plan boxes: walks fail when broken (verify.md C4). `just requirements-update` at the head: "0 indexes updated", "0 requirement OKF projections updated", `git status --short` empty. CHANGELOG line in the diff. `just check`: log note "before push at 89d5c90c ... pass". Review: log "move 75e4e6b..89d5c90 (fix commit) inspector approved at 89d5c90c056e687cc13608592151a4d805ad8aef".

Break table: rows match verify.md C4. The one break C4 had not run, `shiftLineForEdits` returning the line unshifted (005 S2): `node D/c4b.js <worktree> "005 S2"`: exit 1, "Timed out after 30000 ms waiting for paragraph 40 to stay in place."; `git status --short` empty afterwards.

Scenario table: `python -I D/table.py work/pr-body.md .`: 63 rows, 63 distinct, every named file holds the marker. `count.py`: 62 SwRS, 273 scenarios, unmarked 0, no marker naming no scenario.

Times: at 89d5c90, `visual-3` 5m25s, `static` 3m12s, `static-windows` 4m19s (PR check list); heavy run: acceptance 86, 106, 115 s, integration 587, 520, 263 s. "Before": `gh run view` 52094090274 and 52094088039 (head 788afd9, same tree fe3be35 as `main` at b2d72fc): `visual-3` 280 and 272 s, `static` 242 s, `static-windows` 298 s. Walk times: the 20 figures match the `visual-3` log of run 52134617689 (75e4e6b).

Known gaps: sticky scroll limit, `initialAnchorLine` and `editorStillShows` in `scrollSync.ts` (direction: wording below). Markdown-only setting: `vscodeHost.ts` reads `getConfiguration("editor", uri)` with no language id. Acceptance shard trigger: the `if:` of the job in ci.yml. Stock-coexistence flake: `out/base-6.log` (unchanged test, "closed its original liveview tab") and `evidence/debugger-ci-compare.txt` (earlier runs). Zoom flake: not reproduced by me and I found no log of it; its only source is the observation in `work/coder/r1.md` and `r4.md` (2 of 8 runs). It discloses a risk and claims nothing delivered.

Gaps and decisions: verify.md has no `UNVERIFIED` and no failed claim; no `before-after.md`; no `issue:` line. Human decisions match `02-answers.md` (walks-workspace-Q1, Q2, the 2026-12-27 rule on product bugs); none of the owner's decisions that changes the product or the marker rule is missing. No `STALE` mark.

## Wording

Wording: Known gaps: "After a reload, an editor moved past the saved line by no more than its sticky scroll lines, without the preview following, is taken as unmoved." -> "After a reload, an editor whose first visible line is above the saved line by no more than its sticky scroll lines is taken as unmoved, even if it was moved there without the preview following."
Wording: Autonomous decisions: "The window in memory no longer moves a text editor's lines when text is added above: real VS Code did not do it." -> "The window in memory keeps a text editor's visible line numbers when text is added above, as real VS Code does."
Wording: Changes: "" -> "- Documentation: the window in memory and its rules (requirements guidelines, `docs/how-we-test.md`, glossary) and the restored reading line (`docs/scroll-anchoring.md`)."
Wording: Evidence tables, Times: "| CI job | on `main` before | at 89d5c90 |" -> "| CI job | before (runs 52094090274 and 52094088039, same tree as `main` at b2d72fc) | at 89d5c90 (pull request run) |"
Wording: Evidence tables, Times: "Walk times below are from the run at 75e4e6b." -> "Walk times below are carried from the run at 75e4e6b, not re-read at 89d5c90."
