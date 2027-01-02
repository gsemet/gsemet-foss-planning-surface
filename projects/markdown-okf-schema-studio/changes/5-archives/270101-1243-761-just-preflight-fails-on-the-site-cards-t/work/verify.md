# CR-761 verification

Result: VERIFIED (C1 to C5 and the added scope; PR body matches the diff)
Head: ae641793cb221572d9fb3b94bd01998ac605b8c9
UNVERIFIED: C6 (CI green): still running at this pass, left to the Driver by the order.
Wording: 1 (see "PR description").

## Claims (all judged at ae641793cb221572d9fb3b94bd01998ac605b8c9)

C1 PASS: one `just preflight` on Windows exits 0.
`work/gates/preflight.log`: line 1 is the full head SHA; lines 2-5 are the clean step of the same run; line 92 `ci-static: passed`; line 313 `package content check: 373 entries checked, all on the allowlist`; line 437 `ci-security: passed`; line 439 `preflight exit 0`. One run, ci-static then ci-security in the same checkout. Not rerun (order: machine memory).

C2 PASS: the run met the failing condition.
`ls -l` of the worktree: `out/site-cards/area-area.html` and `areas-card.html`, both dated 12:08:53, after the run's `rm -rf out` and before the VSIX (`out/reports/package/markdown-okf-schema-studio.vsix`, 12:35:05). Python `zipfile` listing of that VSIX: 373 entries, none under `extension/out/site-cards/` or `extension/out/requirements-chunks/`; only `bundle` under `extension/out/`.
Counter-proof (`work/verifier/evidence/content-with-cards.log`): `scripts/package_content_check.py` on a copy of that VSIX with the two files added exits 1, `2 of 375 entries on no pattern of package-content-allowlist.txt` (the recorded failure); on the real VSIX it exits 0 (`content-real.log`). The copy was deleted.

C3 PASS: the changed tests fail without each line and pass with both.
`work/verifier/probe.py` (targeted tests, one at a time; the CR changes what they cover). Logs in `work/verifier/evidence/`:
- `contract-with.log`: 2 pass, exit 0; `built-with.log`: 1 pass, exit 0.
- `contract-without-cards.log`: 2 fail, `.vscodeignore must exclude out/site-cards/**`.
- `contract-without-chunks.log`: 2 fail, `.vscodeignore must exclude out/requirements-chunks/**`.
- `contract-without-both.log`: 2 fail, names `out/site-cards/**` (first missing).
- `built-without-both.log`: fails, extra entries `out/requirements-chunks/manifest.json` and `out/site-cards/areas-card.html`.
Both tests read the checkout's `.vscodeignore`. Restored byte for byte (`restored: True`); `git status --porcelain` empty, HEAD unchanged.
No assertion removed or weakened: `git diff origin/main...HEAD` only adds two `LEFTOVERS`, two required patterns and two `assert.throws`.

C4 PASS: the package still keeps all of `out/bundle` but its source maps.
`built-with.log` passes; the test asserts by `deepEqual` that the packaged `out/` files equal the built `out/bundle` files without `.map` (`test/security/builtPackage.test.ts`, lines 128-130).

C5 PASS: `just requirements-lint` passes with the updated DELIV-031.
`work/gates/preflight.log` line 23 `check: requirements-lint passed (427.0 s)`, at the head of line 1. The recipe includes `update-coverage --check` and the log check. S3, S4 (two rows), verification notes and the `log.md` entry are in the diff.

C6 UNVERIFIED: CI green at the final head.
`gh pr view 929 --json headRefOid,statusCheckRollup`: head ae64179; `embed` and `visual-scope` success, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security` and `viewer-graph` in progress, the rest skipped. The Driver reads CI.

Added scope PASS (`out/requirements-chunks/**`): `.vscodeignore`, `LEFTOVERS`, required pattern, removed-line case, S3, S4 and C3 above.

Specification, other points: `scripts/package-content-allowlist.txt` and `scripts/package_content_check.py` are not in the diff (`git diff --stat`: 5 files). Commit title `build:` with no scope.

## PR description (as posted, `gh pr view 929`, draft, head ae64179): PASS

- Same text as `work/pr-body.md`; template sections present; no image; no internal id; no user name.
- "always failed, even on a clean checkout": preflight removes `out/`, the unit test `test/site/requirementsSite/write.test.ts` (line 54) writes the two files, and the content check refuses them (C2 counter-proof).
- "published extension was not affected": `.github/workflows/release.yml`, job `package`, runs `npm ci --ignore-scripts` then `npm run package`, and no test.
- Table and Changes: C3 and the diff. Requirements box: diff, markers (`src/page/modules/plantumlBundle.markers.ts`, both packaging tests), C5; `just requirements-update` from `work/coder/r1.md`, checked by the lint's `--check` steps.
- Local gates box: `work/gates/check.log` (line 1 the head, `check: passed`) and C1, C2.
- Review box: `chantier log CR-761`: inspector approved at e1b5871, committed as ae64179; `work/inspector-r1.json` has no blocking and no minor finding.
- "CI green" unchecked: the C6 gap is shown.

Wording: Summary: "Its unit tests and site tooling leave files under `out/`, and the security scan that runs next packaged them into the VSIX" -> "One of its unit tests leaves two card templates in `out/site-cards/`, and the security scan that runs next packaged them into the VSIX"
(On Windows the run leaves no `out/requirements-chunks/`; only the card templates caused the failure.)
