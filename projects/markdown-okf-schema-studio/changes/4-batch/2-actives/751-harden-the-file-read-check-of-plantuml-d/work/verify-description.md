# CR-751 description of PR 913: NOT VERIFIED

Head: 403fc525b026818ca69683870bf8a91a72ad4a24

Failed: D5, decisions: the owner's known-limit decision is posted as autonomous, and "Every known case is handled by refusing" leaves that case out.

Only the description was judged (`verify.md`, VERIFIED at this head, is not rejudged). No image in the body. Names only, no case form.

## Claims (all judged at 403fc525b)

D1: pass, renders. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/913 -H "Accept: application/vnd.github.full+json"`: ten `h2` sections, 6 checked boxes, one Mermaid block; `mermaid.parse` of that block: `flowchart-v2`, ok. No fold, no image. `gh ... --jq .body` against `work/pr-body.md`: equal but for the final newline.

D2: pass, matches the diff (`git diff --stat c8d52b250 HEAD`: render modules, 3 test files, CHANGELOG, 2 docs pages, requirements).
- New modules under `src/core/render/`; DIAG-048, `docs/security-evidence.md`, `docs/user/plantuml.md` changed; one CHANGELOG line under `## Unreleased`.
- "Moved, not changed": every removed line of `plantUmlIncludes.ts` is in a head module except the `themeFolder` pattern (same matches, `verify.md` C1), the refusal branches (now `judge.refusalOf`, read: same branches) and reworded comment lines.
- "Only adds refusals": the head returns the first reading's refusal, else the second's. Messages: the three templates moved to `plantUmlReadJudge.ts`, no other new one. Bounds: `verify.md` C6.

D3: pass, facts and boxes.
- Tests: `verify.md` C1 (cases accepted before), C6 (time test fails on the previous code), C7.
- Requirements: markers present (`git grep` of `@implements_req`/`@tests_req` for DIAG-016 and -048); `requirements-lint passed` in `work/gates/just-check-r6b.log`; `requirements-update` recorded done in `work/coder/r1.md` to `r5.md`.
- Local gates: that log ends `check: passed`; run at c61606aa5, `git rev-parse` of both `^{tree}`: `ca62a64b` twice.
- Review: log, "move c61606a..403fc525b (same tree onto merged base) inspector approved at 403fc525b".
- CI: `gh pr view 913` at this head, merge state CLEAN: every check that ran succeeded; VS Code jobs skipped.
- Library copy drawn: `evidence/r4-c4-diagrams.log` (5b61255, carried by `verify.md` C4). Long line: C6.

D4: pass, gaps. `verify.md`: `open: none`. The assembled-read limit, the unsettled cases and macOS are listed; see Wording for Linux. No `issue:` line (origin verbal).

D5: FAIL, decisions.
- `02-answers.md`, "Case 30 (2026-12-29, the user's decision)": case 30 of the Driver's private list, the assembled-text read (`work/coder/r4.md`), stays a known limit for 1.19.0 and is filed on its own. The log has "case 30 asked to the owner, default: known limit".
- As posted, this is under "Autonomous decisions", so it is dropped from the owner's decisions and reads as an agent's choice (`pull-request.guidelines.md`: that section is for a decision taken without the user).
- "Human decisions" says "Every known case is handled by refusing what the check cannot follow": this one is known and is not refused.
- Fix: move the bullet to "Human decisions" as "One known case, a read that a diagram assembles from text while it runs, stays a known limit for this release and is handled separately."; change the first bullet to "Every other known case is handled by refusing what the check cannot follow, even if some harmless diagrams are refused."; drop the then empty "Autonomous decisions" section.

## Wording (not counted in the verdict)

Wording: Test plan: "`just check` passes on 403fc525b" -> "`just check` passes on 403fc525b (run at c61606aa5, same tree)"

Wording: Impacts: "No visual change." -> "No visual change: only which diagrams are drawn or refused changes, with the existing messages."

Wording: Changes: "the earlier logic is moved, not changed." -> "the earlier logic is moved; what it accepts and refuses does not change."

Wording: Known gaps: "macOS was not run." -> "macOS was not run; on Linux only the tests in CI ran, not the PlantUML JAR."
