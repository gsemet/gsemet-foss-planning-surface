# Verification of CR-535: draw.io diagrams drawn natively in the preview (check of the move 43a29b4..5fe4ab7)

Head: 5fe4ab77c2d1de5df785f2edc433d55059b13171

Judged at 5fe4ab7, the pushed head of PR #570 (draft), restacked on CR-536's head 1744f7e8 by a conflict-resolver.
The previous verdict, VERIFIED at 43a29b4dd0af68f0233374d7144d564173917298, is kept below as the base of the carried
claims. Evidence of this round: `work/verifier/evidence/head5fe4ab7/` (logs and four screenshots). Unit and page tests
ran on the compiled `out/` of the worktree after `npm run compile` and `npm run bundle` at this head.

```text
$ git rev-parse HEAD            -> 5fe4ab77c2d1de5df785f2edc433d55059b13171
$ git ls-remote origin refs/heads/chantier/batch-11/cr-535-draw-io-diagrams-drawn-natively-in-the-p
5fe4ab77c2d1de5df785f2edc433d55059b13171
$ gh pr view 570 --json headRefOid,baseRefName,isDraft,state
{"baseRefName":"chantier/batch-11/cr-527-a-common-diagram-renderer-and-excalidraw","headRefOid":"5fe4ab77c2d1de5df785f2edc433d55059b13171","isDraft":true,"state":"OPEN"}
```

## What the move touched (5fe4ab7)

`git range-diff 7140d14f..43a29b4 1744f7e8..5fe4ab7`:

```text
1:  4e0fa11f = 1:  a1d1f87b build: keep the official draw.io viewer as an unedited vendored copy
2:  f8d8cf32 ! 2:  f5e783a8 feat(render): draw draw.io diagrams natively in the preview
3:  43a29b4d = 3:  5fe4ab77 docs: name the draw.io pull request in the changelog line
```

Commits 1 and 3 are patch-identical. In commit 2 the range-diff shows only the conflict files and their context:
CHANGELOG.md, requirements log, SwRS DIAG-128 (THEN line, Verification notes), the writing skill (Diagrams, Images,
limits rows), `test/site/e2eGroups.test.ts` (count 538 to 542), `test/visual/scenarioDefinitions1.ts` (both spreads
kept), `test/visual/scenarioIds.ts` (the four draw.io ids renamed v27-v30 to v31-v34), and `test/visual/drawioScenarios.ts`
(the same rename). No file of `src/` is in the conflict hunks: the CR's own `src/`, `vendor/`, `scripts/drawio-*`,
`docs/user` and tests are blob-identical between 43a29b4 and 5fe4ab7:

```text
$ for f in $(git diff --name-only 7140d14f 43a29b4 -- src vendor scripts/drawio-bundle.mjs scripts/update-drawio-viewer.mjs scripts/drawio-notices.txt test/page test/core test/session test/build test/security docs/user); do compare git rev-parse 43a29b4:$f with 5fe4ab7:$f; done
DIFF test/core/render/writingSkill.test.ts        (the only difference: CR-536 also edits it; the file passes, see AC14)
$ sha256sum vendor/drawio/*.js
c9beaba2221993dcb398802078b7d44222edaa2cfa09b9b1541aa2c846ee948c *vendor/drawio/stencils.min.js
b17e28a0ba1c598698123eadd2cfeecfd961c1f2678a6ade6f5ddff5f055d5f9 *vendor/drawio/viewer-static.min.js
```

Files both CR-536 and CR-535 changed that git merged without conflict: `.vscodeignore`, `CONTRIBUTING.md`,
`esbuild.mjs`, `justfile`, `test/visual/capture.py`. The build, the bundle tests and `just check` below exercise them.

## AC0, AC11: vendored bytes, the bundle (5fe4ab7)

The two sums above equal `vendor/drawio/SOURCE.json` and the upstream sums recorded at 43a29b4 (carried from 43a29b4:
the three upstream files downloaded at tag v32.7.10 gave the same sums; the files are blob-identical now).
`npm run bundle` at the head, then:

```text
9241861 out/bundle/drawioPreview.js ; 15103 out/bundle/drawio/LICENSE ; 3442567 out/bundle/plantumlPreview.js   (equal to 43a29b4)
$ node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/drawioForms.test.js out/test/core/render/diagramKinds.test.js out/test/core/render/diagramFigures.test.js out/test/session/drawioScript.test.js out/test/page/modules/drawioStructure.test.js out/test/build/bundleSplit.test.js out/test/build/drawioBundle.test.js out/test/core/render/writingSkill.test.js out/test/site/e2eGroups.test.js
ℹ tests 74  ℹ pass 74  ℹ fail 0  ℹ skipped 0        (evidence/head5fe4ab7/run-unit-drawio.log)
```

These cover AC1 to AC4 (kind, image link, `:page:`, refusals), AC8 (script loaded only with a draw.io figure), AC11
(bundle split, build stops on a vendor mismatch, build reads from the repository), AC14 (writing skill) and the e2e group
count. The by-hand build failure on one appended byte (`evidence/build-vendor-check.log`) is carried from 43a29b4: the
`drawioBundle` test "a vendored file that differs from SOURCE.json stops the build" passes at this head. PASS.

## AC5, AC6, AC7, AC9, AC10, AC12: page behaviour on top of CR-536 (5fe4ab7)

```text
drawioCsp:     tests 4  pass 4  fail 0   drawio step 0 facts: bundle 9241861 bytes, script load 75 ms, three pages drawn in 97 ms, window names added: 924
               drawio step 0 theme route A facts: auto: dark look 388 light / 6038 dark of 6527; simple: same; none: margin 8.0
drawioPage:    tests 15 pass 15 fail 0   (errors, pages, theme redraw, compressed page, unavailable script)
drawioExport:  tests 2  pass 2  fail 0   (light and dark page)
drawioClick:   tests 4  pass 4  fail 0
excalidrawCsp: tests 2  pass 2  fail 0
chartCsp:      tests 19 pass 19 fail 0   (16 at 43a29b4, CR-536 added 3; the shared chartPage.ts serves Vega, Mermaid, Excalidraw and draw.io)
```

Logs: `evidence/head5fe4ab7/run-<name>.log`. Same figures as at 43a29b4 (pixels 388 / 6038, margin 8, 924 names). The same
NOT SHOWN as before: no real VS Code window scenario for a draw.io click (AC10 is proved on the simulated host).
PASS.

## AC12, AC13, AC16 (static part): `just check` at the head (5fe4ab7)

`(git rev-parse HEAD; just check)` in the worktree, log `evidence/head5fe4ab7/just-check.log`, first line
`5fe4ab77c2d1de5df785f2edc433d55059b13171`, last line `exit=0`:

```text
check-boundaries: passed (436 modules)   check-limits: passed (1475 files, 0 on the size baseline)   check-settings: passed (21 settings)
unit:      ℹ tests 5801  ℹ pass 5794  ℹ fail 0  ℹ skipped 7
contracts: ℹ tests 116   ℹ pass 116   ℹ fail 0
security tests (test:security): ℹ tests 56 pass 56 fail 0;  release tests: 398 passed in 101.97s
requirements-lint: use case diagrams: 97 StRS checked, all parse (Mermaid 12.2.0)
```

The check includes `format`, `compile`, `check-min-vscode`, `check-exports`, `check-markers`, `clip-kit-test`,
`release-notes-check` and `requirements-lint`; none failed. The 7 skipped are the Windows-only skips named at
43a29b4 (the 8th, a requirements-report map test, is not skipped here). PASS for `just check`. I did not run
`just preflight`; the Driver's gate at 43a29b4 is carried only for what the move did not touch, and the move touched
the files above, so the claim stands on `just check` and CI below.

## AC15: visual scenarios, renumbered (5fe4ab7)

The scenarios were renamed, not re-taken by the Coder; I took them. `npm run visual:render` (exit 0), then
`uv run --no-sync --group docs python test/visual/capture.py --scenario <id> ...` (900 px pane):

```text
passed: diagrams/v31-drawio-cream-900       passed: diagrams/v32-drawio-dark-900
passed: diagrams/v33-drawio-broken-cream-900 passed: diagrams/v34-drawio-broken-dark-900
{"status": "passed", "scenario_count": 4, "screenshot_count": 4}
CR-536's own: passed: diagrams/v27-chart-theme-light-900, v28-chart-theme-dark-900, v30-chart-theme-restricted-light-900   (still pass beside the renamed ones)
```

Four images in `evidence/head5fe4ab7/`: `after-v31-drawio-cream-900.png` (five drawn pictures, caption, float right at 40 %),
`after-v32-drawio-dark-900.png` (light strokes on the dark page, the `none` file on a white panel),
`after-v33-drawio-broken-cream-900.png` and `after-v34-drawio-broken-dark-900.png` (two errors with reasons, source panels,
text after stays readable). I opened all four: none shows a username or the home folder. The unique ids: `grep` of
`test/visual/scenarioIds.ts` shows v27-v30 are CR-536's `chart-theme` ids and the four draw.io ids are v31-v34 (no clash;
the `e2eGroups` test above, which checks unique ids and the count 542, passes). The "before" images of 43a29b4's
round (`work/verifier/evidence/before-v27..v30-*.png`, 7140d14f) are still the before of the same scenarios under their
old numbers. The CI `visual` and `visual-2` jobs pass at the head (run 46806631016). PASS.

## AC16: gates, the security scan: FAILED at the head (5fe4ab7)

The spec (`03-change-spec.md` "Security scans", lines 139 to 162, and AC16, line 501) puts `just security-scan` (or
`just ci-security`) passing at the head among the gates, with one exclusion per tool for `vendor/drawio/`, and says: "If
CR-529 is not on main when this CR starts, the Coder adds these entries in a rebase once CR-529 lands". The restack put
CR-529's scan under this CR (`git log 7140d14f..1744f7e8` holds `669d358c ci: scan for secrets and dynamic code on every
pull request`, `b9b50df7 build: pin the security scan tools and write their rules`). The move did not add the entries:
`git diff --name-only 1744f7e8 HEAD -- .semgrepignore .secrets.baseline .plugin-scanner-allowed.json .codexignore`
prints nothing. At 43a29b4 the scan was not on the branch, so this was not a failing check then; now it is.

`gh pr checks 570` at the head (workflow run 46806631016, `headSha 5fe4ab77c2d1de5df785f2edc433d55059b13171`):

```text
security fail 1m37s; checks fail 4s; static pass 7m31s; static-windows pass 10m13s; visual pass 8m1s; visual-2 pass 7m28s;
viewer-graph pass 2m2s; report pass 40s; integration, acceptance, stress, gallery, perf-547, toc-loop, release-check,
pages, release, tag-release: skipping
```

The job log (`evidence/head5fe4ab7/ci-security-46806631016.log`, from `gh api repos/gsemet/markdown-okf-schema-studio/actions/jobs/143206205807/logs`):

```text
security-scan: FAILED for commit 004de5013046fd133e6d4b856369a1f591eb5811 (blocking findings 214, failures 0)
error: recipe `ci-security` failed with exit code 1
BLOCKING by tool and file (grep '^BLOCKING' | sort | uniq -c):
  205 detect-secrets vendor/drawio/stencils.min.js
    3 detect-secrets vendor/drawio/viewer-static.min.js
    4 detect-secrets vendor/drawio/SOURCE.json
    1 plugin-scanner vendor/drawio/viewer-static.min.js (HARDCODED_SECRET, high; line 5020)
    1 detect-secrets test/page/pngPixels.ts:18 (Hex High Entropy String: the PNG signature "89504e470d0a1a0a")
```

Every one of the 214 findings is in a file this CR adds (`vendor/drawio/`, `test/page/pngPixels.ts`); none is on
the base. So the check is red because of the CR, not red on the default branch. The tool summary lines of the same log
(`ci-security-46806631016.log`, lines 565 to 567): `detect-secrets 1.5.0: 224 high (new 213, allowed 11, stale allowances 0)`,
`semgrep 1.187.0: 0 ERROR, 14 WARNING, 0 INFO; 1433 files scanned` (the 14 are in `src/page/` files of the base, none in a
draw.io file, and no semgrep line is BLOCKING), `plugin-scanner 3.61.0: ... (new 1, allowed 4, stale allowances 0)`.
So the missing entries are the detect-secrets ones (213, one is the PNG signature in the CR's own test file) and the
plugin-scanner one (`HARDCODED_SECRET` on `viewer-static.min.js`); semgrep passes. I could not run `just security-scan` locally:

```text
$ just security-scan
security-scan: detect-secrets is missing from .venv/security; run 'just dev'
error: recipe `security-scan` failed with exit code 1      (evidence/head5fe4ab7/just-security-scan.log)
```

I did not run `just dev` (it installs the toolchain); the proof is CI's log at the head. The PR body (Known gaps,
line 143) still says the exclusions are not in the PR because the scans are not on its base: that is no longer true
of the branch, whatever the forge's base ref says. FAILED: AC16 is not met at 5fe4ab7.

## Carried claims

- Carried from 43a29b4: the PR description's numbers (bundle 9,241,861 bytes, 921 to 924 names, pixels 388 / 6038, margin
  8 px) match this round's figures; the description follow-ups 1 to 5 of the previous verify.md (placeholders for
  screenshots and VSIX size, `just preflight` pending, `PR #<n>`, changelog box) are not re-judged: the body was last
  updated `2026-12-02T03:59:50Z`, before this restack's CI; the VSIX size I measured then (about 4.19 MB) is unchanged
  because `drawioPreview.js` and the LICENSE are byte-identical.
- Carried from 43a29b4: AC2/AC3 page side, AC4 label and AC5 route A facts were re-run above, not carried.

## Not shown

- A real VS Code window click scenario for a draw.io drawing (AC10).
- `just preflight` at 5fe4ab7: not run (static stage on Windows; `just check` is what I ran). The heavy CI (`heavy=true`)
  has no run at 5fe4ab7: the last heavy run is 46799080438 at 43a29b4.
- `just security-scan` locally: the tool environments are missing, see AC16.

NOT VERIFIED
