# CR-675 description pass, PR 792

Result: NOT VERIFIED
Head: 6cb2f6251e48afe9460bb1ae00270937e1431b5f
Failed: "Its unit step failed on 2 tests" / "The two test files pass alone" (see "Claim 1"): 3 tests in 3 files failed.
Failed: "Earlier `just check` runs failed the same way, on a different timing or highlighting test each time" (see "Claim 2").
open: the two above; the replacement text is under "Replacement"

Judged: title and body as posted (`gh pr view 792 --json title,body,headRefOid,isDraft`), head 6cb2f6251e48afe9460bb1ae00270937e1431b5f,
draft; the same text as `work/pr-body.md`. SHA of every claim below: 6cb2f625. Logs are under `work/`.

## Claim 1: number of failed tests and files (FAILED)

Command: `sed -n '8460,8580p' gates/preflight-6cb2f62.log` (first line of the log: the full head SHA).

`tests 8252, pass 8182, fail 3, todo 1`. The three failures:

- `out\test\core\render\highlight.test.js`: `colours tokens for a registered grammar`
- `out\test\host-memory\browserRenderWorker.test.js`: `the browser worker renders as the in-process render does, with web globals only`
- `out\test\host-web\webStudio.test.js`: `setText with a new text replaces the document silently, ...`

The `⚠` cost test is the one `todo`, not one of the 3. The body says 2 tests and two files.

The fact that they pass alone holds for all three:
`node scripts/node-test.mjs unit out/test/host-memory/browserRenderWorker.test.js out/test/host-web/webStudio.test.js out/test/core/render/highlight.test.js`
exit 0, tests 39, pass 39, fail 0, skipped 0 (`verifier/evidence/failed-files-alone-6cb2f62.log`).

## Claim 2: earlier `just check` runs (FAILED)

Command: grep of the failures in `gates/just-check-run1.log`, `-run2`, `-run3`, `driver-check-952bf378.log`, `driver-check2-fa84c0c3.log`, `driver-check-r3.log`.

- Unit step only, one timing or highlighting test: run2, run3, `driver-check2-fa84c0c3`, `driver-check-r3`.
- Not so: run1 failed `check-markers` (two markers without `#S2`, `r1.md`) and `release-tests`; `driver-check-952bf378` failed
  `requirements-lint` and `release-tests` (log heading blank line). These were faults of the branch or other load faults, not one timing test.

## Claims that hold

- Preflight failed; security scan because the secret scanner was not found for the packaged extension: preflight log,
  `gitleaks_scan: gitleaks is missing in .../.venv/gitleaks/bin` after `out/security/vsix`; `FAILURE gitleaks (unpacked VSIX)`.
- `just security-scan` alone passes: `gates/security-scan-6cb2f62.log`, `security-scan: passed for commit 6cb2f625... (blocking findings 0, failures 0)`.
- Static and security CI stages pass at head: `gh pr checks 792`: `static`, `static-windows`, `security` pass.
- "CI green": `gh pr checks 792` all pass or skipping; heavy run 51454953759 `completed success`, headSha 6cb2f625, visual-2,
  integration 1 to 3, acceptance, perf, stress 1 and 2 success.
- Review approved at `6cb2f62`: `chantier log CR-675`, 2026-12-23T22:12:53Z.
- Summary, Deliverables, Changes, Impacts, Not covered, the other test plan boxes: the head is the one of the full pass, so the diff
  is unchanged; proofs in `verify.md` claims 1 to 8. No image. The unchecked Local gates box and `UNVERIFIED` gap state that
  preflight never passed in one run.

## Replacement

In the Test plan, Local gates box:

"- [ ] Local gates at `6cb2f62`: `just preflight` failed on this Windows machine. Its unit step failed on 3 tests, and its security
scan because the secret scanner was not found for the packaged extension. The three test files pass alone, and `just security-scan`
run alone passes with 0 blocking findings. Earlier local `just check` runs also failed, on other timing or load tests or on faults
since fixed. **UNVERIFIED:** `just preflight` has not passed in a single run on this machine."
