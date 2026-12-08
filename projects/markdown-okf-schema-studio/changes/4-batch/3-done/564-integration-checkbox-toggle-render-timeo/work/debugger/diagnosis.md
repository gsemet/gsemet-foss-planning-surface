# CR-564: viewer-graph red on PR 638

**Verdict: (b). The change neither causes nor worsens it.** The failing test loads three live
badges from outside hosts and waits for `networkidle`, so a slow badge fails it on any head.
No round 3 is needed for CR-564, and the head stays 46d93401.

## Reproduction (head 46d93401, Windows)

- `just ci-viewer-graph`: red with the CI's message, 24 pass, 1 fail (README picture table,
  31885 ms, `page.goto: Timeout 30000ms exceeded`). Log: `local-ci-viewer-graph.log`.
- Same build, `siteLayout.browser.test.js` alone, three more times: green three times (1.6 s,
  2.6 s, 1.7 s). Log: `local-siteLayout-rerun.log`. Same head and machine, red and then green.
- `node --import file:///<worktree>/scripts/register-myst-patches.mjs probe-network.js <worktree> <mode> <rounds>`

| mode | result | log |
|---|---|---|
| plain | idle after 8951, 1079, 891 ms. Round 1: the shields.io release badge alone took 8272 ms | `probe-plain.log` |
| hang-external (3 outside requests never answered) | `page.goto: Timeout 30000ms exceeded`, 31 requests done, 3 open | `probe-hang-external.log` |
| abort-external | idle after 811, 675, 705 ms | `probe-abort-external.log` |
| no-video | idle after 962, 921, 922 ms | `probe-no-video.log` |

## Cause

`test/site/siteLayout.browser.test.ts:113` opens every page with `waitUntil: "networkidle"` and
the 30 s default. `index.html` is `README.md`, whose line 5 loads:

- `https://github.com/<repo>/actions/workflows/ci.yml/badge.svg?branch=main`
- `https://img.shields.io/github/v/release/<repo>?display_name=tag&sort=semver`
- `https://img.shields.io/github/license/<repo>`

No other page of that test failed, and the README test is the only one that opens `index.html`.

Limit of the proof: CI logs no requests, so which badge stalled in the CI runs is not recorded.
That a badge stalled there is inferred from the probe and from the timings below. The one slow
request observed live was the release badge. The video tags of the page were not seen to matter.

## The same job elsewhere (all on main 0577cef, image ubuntu-26.04 20261129.15.1)

Duration of the README test, from each job's log (`../scratch/artifacts-<run>/viewer-graph-<job>.log`):

| start (UTC) | PR | event | run, attempt | README test |
|---|---|---|---|---|
| 12-07 07:23 | main | push | 47771371770 a1 | pass 1.4 s |
| 12-08 00:17 | 637 | pull_request | 47952402727 a1 | **FAIL 30.2 s** |
| 00:17 | 637 | dispatch | 47952430995 a1 | **FAIL 30.2 s** |
| 00:22 | 638 | pull_request | 47952805254 a1 | **FAIL 30.2 s** |
| 00:22 | 633 | pull_request | 47953068411 a1 | pass 8.5 s |
| 00:24 | 638 | dispatch | 47952824844 a1 | pass 1.9 s |
| 00:25 | 633 | dispatch | 47953100897 a1 | pass 1.8 s |
| 00:31 | 637 | pull_request | 47952402727 a2 | pass 16.0 s |
| 00:31 | 633 | dispatch | 47953114833 a1 | pass 2.5 s |
| 00:37 | 639 | pull_request | 47955378548 a1 | pass 9.4 s |
| 00:38 | 639 | dispatch | 47955457989 a1 | pass 9.2 s |
| 00:41 | 638 | pull_request | 47952805254 a2 | **FAIL 30.2 s** |
| 00:44 | 637 | dispatch | 47952430995 a2 | pass 2.1 s |
| 00:45 | 638 | pull_request | 47952805254 a3 | **FAIL 30.2 s** |

- The premise "none red on the other PRs" is false: **PR 637 was red with the identical error in
  both of its first attempts** (pull_request and dispatch). It passed on attempt 2. PR 637 changes
  no file under `requirements/`.
- 5 red of these 14 jobs. The passes spread from 1.4 s to 16 s, while the other pages of the same
  test file load in about 0.7 to 0.9 s (the first one, with the browser start, about 4 s).
- 633 and 639 passing is a pass on a slow-and-variable load, not proof of a different input.
- 638's 3 of 3 is bad luck on a frequent failure; nothing below can make it depend on the head.

## Why the diff cannot reach it

- `git diff 0577cefc 46d93401 -- README.md docs images src test/site test/page test/reportPaths.ts
  package.json package-lock.json justfile .github` is empty.
- Diff files: `requirements/tiers/log.md`, `SwRS-MDOKFSTUDIO-BLOCK-058.md`,
  `test/build/checkboxToggleRenderWait.test.ts`, `test/integration/checkboxToggle.test.ts`,
  `test/shared/stressPlan.ts`.
- `just ci-viewer-graph` (justfile:520) is compile, `requirements-report-json`, `test:viewer-graph`.
  The report made from `requirements/` is read by the viewer tests, which pass. `siteLayout` builds
  its viewer from `fixtureReport()` and `fixtureTrace()`, and `index.html` from `README.md` alone.
  Its server serves repository files only on request; the README embeds nothing from `requirements/`.
- PR 633 also changes `requirements/tiers/log.md` and an SwRS, and passed.
- pull_request against dispatch: the pull_request run checks out merge commit 390be58b, whose tree
  `a892def3b13e1deab6d82d4bd5e8db35747ef3ae` is the tree of 46d93401. Both events build the same
  files. 637 shows a dispatch run failing the same way.

## Place to fix (a separate item, not CR-564)

`test/site/siteLayout.browser.test.ts`, `withSite` / `open` (lines 110-116): abort every request
whose origin is not the local server (`page.route`), before `goto`. The probe's abort-external mode
reaches idle in under 1 s, and the README test's assertions read only local pictures of the Cream
table. `videoGallery.browser.test.ts:111` also waits for `networkidle`; check whether its page
loads outside resources (not checked here). Raising the timeout would only hide it.

## Not done

No CI job re-run, no push, no commit; `git status` of the worktree is clean (build output under
`out/` only). `just check` and `just preflight` were not run by me.
