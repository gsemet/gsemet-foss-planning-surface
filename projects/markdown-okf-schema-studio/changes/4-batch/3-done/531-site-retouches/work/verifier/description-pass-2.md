# Description pass 2, PR 563

Head: add0b037d023d832abdfdb4940dc1cac30ce20ef (`gh pr view 563 --json body,headRefOid`: headRefOid equal). Nothing re-run, no screenshot taken.

## Points of the first pass

1. Role words in the Test plan Review box: fixed. The box now reads "Review: the round at fb425d0 and the changelog line at add0b03 are approved; every acceptance criterion is verified at add0b03". No agent role (inspector, coder, driver) and no round number remain in the body text; `CR-531 site, batch 11.` appears only under "Internal references" (last section). Pass.
2. Known gaps: fixed. It lists (a) `just preflight` not run again at add0b03, that commit changing only the changelog line, with CI `static` and `static-windows` green at that head; (b) the heavy jobs (integration, acceptance, stress) not run on a pull request. Checked: `git diff --stat fb425d0a add0b037` is `CHANGELOG.md | 2 +-` alone (one line gains ", PR #563"). verify.md (AC9) records the same: preflight not run by the Verifier, CI static and static-windows green at the head, heavy jobs skipping. Pass.

## The 20 images of Impacts

20 `![alt](https://github.com/user-attachments/assets/...)` links, 20 distinct URLs, in row order S1, S2, S3, S4a, S4b, S5, S6, S7, S8, S9 (before then after). Each fetched with `curl -sL`: HTTP 200, `image/png`, and its sha256 equals the matching file of `work/verifier/evidence/` (20 of 20 True). Pass.

## Test plan and Known gaps against verify.md

- New or changed tests: 7 browser tests, 5 non-guard fail at the base; unit tests do not compile at the base (no `markTables`) and 10 of 33 fail once stubbed: matches AC1/4/5.
- Requirements (CORE-069, CORE-082, CORE-086, markers, `requirements-update` no diff, `requirements-lint` passes): matches AC7.
- Changelog line naming PR #563 under `## Unreleased`: matches AC8.
- `just check` and `just ci-viewer-graph` pass at add0b03: matches AC9. `just preflight` passed at fb425d0: not proven in verify.md (it records the Verifier did not run it), but the body now says so and lists it as a gap; the project's `work/gate-preflight.log` ends `ci-static: passed` and `EXIT 0`, and the facts note the same at fb425d0. Not a claim the body states as verified at the head.
- Review: every acceptance criterion verified at add0b03: matches verify.md (VERIFIED).
- CI green at add0b03 (checks, report, static, static-windows, viewer-graph, visual, visual-2; heavy jobs skipped): matches AC9.

## Notes (not failed)

- The body names requirement ids and scenario ids of the repo's own SwRS (CORE-069 S5, S7; CORE-082 S5; CORE-086 S5) in Changes; kept, as in the first pass: they are the project's requirement scenarios, not planning ids.
- "the round at fb425d0" in the Review box has no number and no role.

Failed: none.

VERIFIED
