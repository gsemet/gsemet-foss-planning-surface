# Verify CR-672, description pass

Result: NOT VERIFIED
Head: 2a1908b932e71ab2cf935a71f64a112927e614f7
Failed: claim 3, decisions: the decision taken without the owner on the stale code comment (and on the earlier investigation's record) is not listed
Wording: 3, at the end
Judged: the body posted on PR 788 (updatedAt 2026-12-23T19:57:09Z), copy in `verifier/posted-body.md`, same as `scratch/pr-body.checked-1.md`.
Not posted: `pr-body.md` differs from it in one sentence of "Known gaps".

## 1. Renders, title, internal references, images

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. `gh pr view 788 --json title,body,headRefOid`: head is the judged SHA; sections, table and checkboxes are well formed, no empty section, no image, no home path or username; CR numbers only in "Internal references". No `issue:` line (origin verbal).

## 2. Matches the diff

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. `git diff origin/main...HEAD` (origin/main = ea6babe6, `git ls-remote`): only `requirements/tiers/log.md` and the DIAG-008 file; two known issues added, one extended with the sentence that narrows it, the dated log entry. Summary, Deliverables, Changes, Impacts, Blast radius (one grade, explained) agree.

## 3. Decisions: FAILED

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. "Human decisions" agrees with `02-answers.md`. The same file records a second decision, "Chief of Staff's own decision on the specification's two questions (routine): the record of CR-525 in `6-trash` is not edited; the code comment in `src/page/modules/plantumlDiagram.ts` is left for the next change to that file". The body has no "Autonomous decisions" section.
`.agents/guidelines/pull-request.guidelines.md`: "A decision an agent took without the user is listed in the PR body under "Autonomous decisions"."
The gap is real at the head: `plantumlDiagram.ts` says "Known misses and false alarms: SwRS DIAG-032, "Known issues"", a former number; DIAG-032 is now another requirement, and this PR writes the known issues in DIAG-008. "Known gaps" does not name it either.

Suggested section, after "Blast radius":

## Autonomous decisions

- The code comment in `src/page/modules/plantumlDiagram.ts` still names this requirement by its former number (`DIAG-032`). It is left for the next change to that file, because this change is requirement text only.
- The record of the earlier investigation, kept outside this repository, is not corrected.

## 4. Stated facts

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7 (gate logs in `gates/`, written after the commit, tree clean).

- Facts on the engine (1.2026.9, 84 of 2842, not repeated with 1.2026.10, forms ending in error): `verify.md` claims 1 to 3.
- `just preflight` not passed: `preflight.log`, first line the head SHA, `exit 1`; the 4 failures say `out/embed/host/ is not built`.
- "starts by deleting the built bundles", "on any branch": justfile read at the head, identical to origin/main (the diff does not touch it, the test or the scripts): `preflight: clean format`, `clean` does `rm -rf out`, then `ci-static` -> `check` -> `unit:compile`, with no bundle step. `cfmSpec.browser.test.ts` skips only when no Chromium can start.
- Two `ci-static` runs, 1 failure each, 8308 of 8361: `ci-static-1.log` (20:22, `commentRestyle`, restyling) then `ci-static.log` (20:43, `drawioPage`, page out of range). Alone: `rerun-commentRestyle.log` 6 of 6, `rerun-figure.log` 15 of 15.
- `just ci-security` passed: `preflight.log`, "ci-security: passed" for the head SHA.
- `just audit`, `just sphinx-check`, `just requirements-report`: `ci-static-rest.log` (20:56; 0 vulnerabilities twice, 304 passed, report with 0 errors).
- Every `just check` step but unit: `check.log`, first line the head SHA (includes `check-secrets`).
- `just preflight` gap, unchecked "Local gates" box and both "not looked for / not repeated" gaps are stated.
- CI: `gh pr checks 788`: static, static-windows, security, viewer-graph, embed, visual-scope, checks pass; heavy jobs skipped.
- Review box: `log CR-672`: "r2 inspector approved at ea6babe", "r2 approved, committed as 2a1908b".
- "Verified at `2a1908b`": verdict VERIFIED at the head (18:39Z). This pass's NOT VERIFIED cancels it until a later description pass says VERIFIED.

No gate was run.

## Wording

Wording: Known gaps: "so those 4 tests fail there on any branch" -> "so those 4 tests failed, in files this change does not touch"
Wording: Test plan: "Unit tests with the bundles built: 8308 of 8361 passed, 1 failed in each run and passed alone" -> "Unit tests with the bundles built, in each of 2 runs: 8308 of 8361 passed, 1 failed, and its file passed when run alone"
Wording: Test plan: "- [ ] New or changed tests: no behaviour change, so none" -> "- [x] New or changed tests: no behaviour change, so none"
