# CR-715 verification (delta of a stack move)

Result: VERIFIED. C1 to C16 hold at the new head on base 980b9446 (CR-731); the strict requirements lint passes there.
Head: a006c7077b2d9db637727128ce61da7e117031d2
open: none

## Delta

`git range-diff 191779a8..992655bb 980b9446..a006c707`: one commit on each side; the only difference is in `requirements/tiers/log.md` (the entry now sits under the `## 2026-12-29` heading that CR-731 added).
`git diff 980b9446 a006c707 -- requirements/tiers/log.md`: one entry and one blank line, rendered as its own section; `git diff --check`: exit 0.
The script, its test, `justfile`, `requirements/config.yml` and `frame.ts` have the same blob id at 992655bb and a006c707.

CI at the head (`gh pr checks 882`, run 52455398246): 18 pass, 10 skipping, none pending. The run checked out "Merge a006c707 into 191779a8"; 191779a8 is an ancestor of a006c707 (`merge-base --is-ancestor`, exit 0), so the tree tested is the head's.
Logs: `scratch/verifier/delta/`. The previous pass, with the full proofs carried below: `verifier/verify-992655b.md`.
No test suite, `just check`, lint or gate was run here.

## Specification

C1: PASS, at a006c707. CI `static` artifact, `check/requirements-lint.log`: "755 requirements, 0 errors, 44 warnings", "0 files would change", "scenario coverage: 108 use cases, 184 paths tested and accepted, 0 waived; 3374 scenarios tested", "use case diagrams: 108 StRS checked, all parse"; job log "requirements-lint passed (148.5 s)". `config.yml` unchanged. The PR body still quotes the line of 992655b (3366 scenarios), see "For the closing".
C2: PASS, at a006c707. Same log: 0 errors; warning codes are W2 and W12 only, no W3 and no W4.
C3: PASS, at a006c707. `okfreq trace requirements --json` then `verifier/count.py` (own count): 108 live use cases, 184 paths, 184 tested, 184 accepted, 0 waived, 3374 non-exempt scenarios, none without a test (`verifier/evidence/c3-count-a006c70.txt`). Equal to the line of C1; 8 more scenarios than at 992655b, from the new base.
C4: PASS, carried from 992655b: the script, `justfile` and `config.yml` are the same blobs; the three removals were refused there and accepted on the old base.
C5: PASS, at a006c707. Test file and recipe unchanged; CI `check/release-tests.log`: "1066 passed in 97.07s".
C6: PASS, carried from 992655b: same patch (range-diff), and C3 finds no path without its two markers.
C7: PASS, carried from 992655b: site code unchanged by the move; CI `viewer-graph` passes at a006c707.
C8: PASS, carried from 992655b: `frame.ts` is the same blob; CI `static-unit` passes at a006c707.
C9: PASS, carried from 992655b: same patch; CI `viewer-graph` passes at a006c707.
C10: PASS, carried from 992655b: the home figures and the screenshot are those of 992655b (the PR says so); paths are still 184/184 and 184/184 by C3.
C11: PASS, carried from 992655b: the patch on the use case files is identical (range-diff), and "0 files would change" at a006c707 shows their generated fields current on this base.
C12: PASS, carried from 992655b: same patch; CI `static-unit` passes at a006c707.
C13: PASS, at a006c707. CI `check/check-limits.log`: "passed (2212 files, 0 on the size baseline)"; C3 finds every non-exempt scenario marked.
C14: PASS, at a006c707. CI green at the head (`static` 4 min 36 s, `requirements-lint` 148.5 s); the before and after durations in the PR are those of 992655b.
C15: PASS, at a006c707. `git diff --name-only 980b9446 a006c707 -- src .github uv.lock pyproject.toml package.json package-lock.json`: 0 files. `git grep "^acceptance_exemption: true" a006c707 -- requirements/tiers`: exit 1, none.
C16: PASS, carried from 992655b: no gap to fill on its base, and C3 finds none on this one.

## For the closing (not part of the verdict: the description was not given to this pass)

The earlier fault of the body (PR-BODY) was closed at 992655b (`verify-description.md`). Read in the posted body today, not judged:
- the quoted lint line says 3366 scenarios; at a006c707 it is 3374;
- the Checks and images lines name 992655b;
- the last line says the branch is stacked on the CR-709 branch; its base is now the CR-731 branch.

The `log.md` entry also states the figures measured before the move ("The check counts 3366 tested scenarios"); the check prints 3374 at a006c707. It is a dated record and fails no claim.
