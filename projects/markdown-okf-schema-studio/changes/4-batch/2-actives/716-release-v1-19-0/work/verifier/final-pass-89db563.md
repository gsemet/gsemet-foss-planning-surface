# CR-716 verification: VERIFIED (before merge and publication)

Head: 89db563276becc0bd3aa6603a9f1e4be43f070e8
- DEVIATION (C11): `just preflight` did not run as one command; its Windows stages passed one by one, `out/site-cards` removed by hand before `ci-security`
- DEVIATION (C12 wording): the tag will land on the last commit of the push, not on the version commit; accepted by the Surface CoS; C12 is judged after publication
- UNVERIFIED (C12, C13, C14, C15, C16): nothing is published
- open: none

## Claims (last pass, after the promotion)

Head and base are those of the C7/C10 pass: `git rev-parse HEAD` 89db563, `git status --short` empty, `git ls-remote`: branch 89db563, `main` e5a8b1106, no `v1.19.0`. Every claim is at 89db563 unless `carried from`.

C1 VERIFIED, carried from 063eba6: history below the version commit unchanged. Spot check: `git log --merges v1.18.0..89db563` prints 0 commits.

C2 VERIFIED, carried from 063eba6: same range on `main`. Spot check: `excalidraw|draw.io|drawio` in the notes and the thread at 89db563: 0 lines.

C3 VERIFIED. `git rev-parse fc4ec69fe^` = e5a8b1106; `gh run view 53029106976`: `headSha` e5a8b1106, `success`, 41 jobs succeeded, 4 skipped.

C4 VERIFIED. `package.json`, `package-lock.json`, `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`: 1.19.0; `CHANGELOG.md` has an empty `## Unreleased` above `## 1.19.0 - 2026-12-31`; `Signed-off-by` in e5a8b1106..89db563: 0.

C5 VERIFIED. The edge-grip line ends `(commit e2099325d, CR-651 edge-grip-flicker, PR #760)`.

C6 VERIFIED, carried from 063eba6: `CHANGELOG.md` unchanged since.

C7 VERIFIED. `check: release-notes-check passed` in the local preflight log and in the re-run `static` job; self-check answers carried from the C7/C10 pass (same head).

C8 VERIFIED, carried from bf714a1: no figure or visible line changed.

C9 VERIFIED, carried from bf714a1: no image changed.

C10 VERIFIED. `gh pr view 926 --json body`, then `verifier/body-compare.py` (with the body's one added line removed): `release-notes.md equal`, `tweet.md equal`, image links at 89db563.

C11 VERIFIED, with one DEVIATION (below).
- Promotion: run 53066250876 (`workflow_dispatch`, success, `headSha` 89db563): audit `action: promote`, guards passed, "Promoted copilot-plugin-v1.19.0 (001893bbc) to copilot-plugin by fast-forward".
- Tag and acceptance: `git ls-remote`: `copilot-plugin-v1.19.0` = 001893bbc = head of `copilot-plugin`; `copilot-plugin-v1.19.0-accepted-89db563...` = 89db563. `.github/plugin/marketplace.json` at the head pins `"ref": "copilot-plugin-v1.19.0"`.
- CI, dispatched run 53066372872 (89db563): `success`, `static` and `checks` included.
- CI, pull request run 53046927966, attempt 2 (89db563): `completed`, `success`; `static` (job 164331068260) ended 01:28:45Z, then `checks` passed. `gh pr checks 926`: 18 pass, 10 skipping, none failing; `mergeStateStatus` CLEAN, still a draft.
- Heavy jobs (`integration`, `acceptance`, `stress`, `perf`) are skipped in both runs.
- The re-run `static` job also closes the four checks left unrun at this head: both `npm audit` 0 vulnerabilities and `audit of what ships: passed`, 304 Sphinx tests on ubuntu, `requirements-lint` passed, requirements report with 0 errors, `ci-static: passed` (`verifier/static-job-89db563-attempt2-lines.txt`). Its catalog guards include "acceptance matches current release PR head".
- Local gates, `work/scratch/preflight-89db563.log` (first line `HEAD 89db563...`): `EXIT clean-format 0`, `EXIT ci-static 0`, `EXIT ci-security 0`, last line `DONE HEAD 89db563...`. It holds `audit of what ships: passed`, `304 passed`, `security-scan: passed for commit 89db563... (blocking findings 0, failures 0)`.
- DEVIATION: these are the Windows stages of the `preflight` recipe (`justfile:969`), run one by one, with `out/site-cards` removed by hand before `ci-security` (Driver's note, 01:23:32Z). The one command did not pass. By reading the code, not run: `test/site/requirementsSite/write.test.ts:54` leaves HTML in `out/site-cards/`, `.vscodeignore` excludes `out/site/**` but not that folder, and the package content check allows only listed paths, so a single `just preflight` would likely stop at `ci-security` after the unit tests. The removed folder is untracked test output; CI's `security` job, on a clean checkout, passed. I judge C11 met in substance; the Site Manager or the owner may refuse this reading.

C12 UNVERIFIED, carried from bf714a1: no version push, no tag `v1.19.0`.
- DEVIATION from the wording, accepted by the Surface CoS (per the Foreman's briefing of this pass): the tag goes on the last commit of the push (`scripts/version.py:129` tags `HEAD`; today the `test:` commit 89db563), not on the version commit fc4ec69fe. This is not a pass of C12 as written.

C13 UNVERIFIED, carried from bf714a1: no Release VSIX run.
C14 UNVERIFIED, carried from bf714a1: nothing published; `gh release view v1.19.0` exits 1.
C15 UNVERIFIED, carried from bf714a1: Pages not deployed from the tag.
C16 UNVERIFIED, carried from bf714a1: no `04-report.md` or `retro.md` yet.

A1 VERIFIED, carried from bf714a1: line unchanged.

N1 VERIFIED, carried from bf714a1: `Known issue:` lines unchanged.

## Remarks (no claim fails on them)

- The changed `test/integration/acceptanceRunner.ts` has had no real VS Code run in CI: no heavy run since 063eba6.
- `out/site-cards` is a tooling fault worth a backlog item.
- Local `plugin-scanner` summary: 3 findings counted as new, 0 critical, scan passed with 0 blocking. Not opened.
- Run 53033663126 (`action_required`, old head 063eba6) left as it is.

## PR description (not judged in the verdict)

Wording: Test plan: "- [ ] Copilot plugin candidate prepared and promoted (static check is red until then)" -> "- [x] Copilot plugin candidate prepared and promoted (run 53066250876, at 89db563)"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at 89db563 (runs 53046927966 and 53066372872; heavy jobs skipped)"
Wording: Test plan: "then `just preflight` on the final head (on Windows: static and security stages)" -> "then, at 89db563, the Windows stages of `just preflight` passed one by one (`out/site-cards` removed before `ci-security`), not as one command"
