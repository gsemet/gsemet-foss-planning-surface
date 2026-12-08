# Verify CR-569, second pass (after a rebase and a description fix)

Head: 5d5689d8c0b9df24195a775edc14f1d684d40c67

Base: `25536a1cf9304e8f781606c7b24205ac0b1c3a1d` (`origin/main`, `git ls-remote origin refs/heads/main`). PR 645,
`headRefOid` and the remote branch both equal the head. Previous judgment: NOT VERIFIED at `377d7db` (one
unproved "Known gaps" bullet; claims 1 to 7 passed). Evidence files are in `work/verifier/evidence/`.

## 0. The move changes nothing of the patch: PASS (5d5689d)

`git range-diff afff576..377d7db 25536a1..5d5689d`

```
1:  377d7db0 = 1:  5d5689d8 test: keep the site layout test from waiting on outside hosts
```
`git diff <base> <head> | git patch-id --verbatim` gives `bb37835fa54d09669be072eccba013db5b874054` for both
pairs.

`git diff --name-only afff576 25536a1 -- test/site README.md src package.json package-lock.json
scripts/node-test.mjs images tsconfig.json`: empty. The base move (4 commits) does change `justfile`,
`scripts/` (gitleaks), `test/build/`, `.github/workflows/ci.yml`, so the claims on the gates and on
viewer-graph (5, 6) were judged again; the others are carried.

## 1. The diff touches only the site layout test: PASS (5d5689d)

`git diff --stat origin/main...HEAD`

```
test/site/siteLayout.browser.test.ts | 6 ++++--
1 file changed, 4 insertions(+), 2 deletions(-)
```
`git diff origin/main HEAD`: one `page.route("**/*", ...)` line before `page.goto` (continue when the origin
is the local server, else abort) and the header comment sentence.

## 2. Outside hosts cannot reach the result: PASS (carried from 377d7db: same patch, and no input of the probe changed in the base move, claim 0)

Probe `work/verifier/probe.js`: every host but 127.0.0.1 resolves to a socket that never answers.
`node scripts/node-test.mjs viewer-graph out/test/site/siteLayout.browser.test.js`.

Head (`after-hang.log`), exit 0: `tests 7, pass 7, fail 0`; README test 844 ms; 0 connections to the socket.
Base afff576 (`before-hang.log`), exit 1: `tests 7, pass 6, fail 1`,
`page.goto: Timeout 30000ms exceeded` (30158 ms); 3 connections (github.com once, img.shields.io twice).

## 3. The aborted requests are the README badges: PASS (carried from 377d7db: same reason)

`after-hang-requests.log`, the only requests off 127.0.0.1, all aborted:

```
FAILED  page=/index.html https://github.com/gsemet/markdown-okf-schema-studio/actions/workflows/ci.yml/badge.svg?branch=main net::ERR_FAILED
FAILED  page=/index.html https://img.shields.io/github/v/release/gsemet/markdown-okf-schema-studio?display_name=tag&sort=semver net::ERR_FAILED
FAILED  page=/index.html https://img.shields.io/github/license/gsemet/markdown-okf-schema-studio net::ERR_FAILED
```

## 4. videos.html requests nothing outside: PASS (carried from 377d7db: `test/site` unchanged by the move)

Same probe on `videoGallery.browser.test.js`, with and without the socket: 2 of 2 pass both ways;
`REQUEST 14; REQUEST not on 127.0.0.1 0; HOLE 0` (`videos-hang0*`, `videos-hang1*`).

## 5. viewer-graph is green: PASS (5d5689d)

`just ci-viewer-graph` run here at the head (`ci-viewer-graph-5d5689d.log`, first line the full SHA):

```
✔ guard: the README's Cream and Dark picture table wraps and its pictures stay in their column (22964.8008ms)
ℹ tests 25   ℹ pass 25   ℹ fail 0   ℹ skipped 0
ci-viewer-graph: passed
ci-viewer-graph exit 0
```
This run was slow throughout (the browser tests of the log took 14 s or more, the fully local video tests
included, at 24 s), so the 23 s points to the machine, not to a wait of this test alone.

CI job 147313277466 (run 48018463649, `headSha` 5d5689d), `gh run view --job ... --log`: README test 971 ms,
`tests 25, pass 25, fail 0, skipped 0`, `ci-viewer-graph: passed`.

## 6. just check and just preflight pass at the head: PASS (5d5689d)

Judged again by running them: the base move added gitleaks steps that the pass at `377d7db` never ran.
`just _gitleaks` (installs the pinned 8.30.1 in the worktree's `.venv`), then `just preflight`
(`preflight-5d5689d.log`, first line the full SHA):

```
check: passed
ci-static: passed
gitleaks: 11 findings in committed files, 11 allowed
gitleaks: 1 findings in unpacked VSIX, 1 allowed
security-scan: passed for commit 5d5689d8c0b9df24195a775edc14f1d684d40c67 (blocking findings 0, failures 0)
ci-security: passed
preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them
preflight exit 0
```
`git status --short` after the run: empty.

## 7. goto options unchanged, no timeout or retry: PASS (5d5689d)

`grep -n "networkidle\|timeout" test/site/siteLayout.browser.test.ts`:

```
115:      await page.goto(`${origin}/${route}`, { waitUntil: "networkidle" });
```
The same single line as at the base (claim 1's diff adds no timeout, retry or assertion change).

## 8. The PR description as posted: PASS (5d5689d)

`gh pr view 645 --json title,body,headRefOid,updatedAt` (updated 2026-12-08T08:27:52Z). It equals
`work/pr-body.md` but for a final blank line (`diff`).

- The failed bullet ("full CPU load") is gone. "Known gaps" holds one bullet, the absence of a committed
  assertion on the aborted requests: true by claim 1's diff. No `UNVERIFIED` claim, no failed claim accepted.
- Summary, code sketch, Changes: match claim 1's diff. "unchanged ... no retry": claim 7.
- Table and the unreachable-host paragraph (`afff576`, the change on top of it): `work/coder/r1.md` and the
  CR folder's `evidence/` logs; outcomes agree with claims 2 to 4 (carried).
- "`just check` and `just preflight` passed at `5d5689d` (carried from `377d7db`)": true at the head by my
  own run, claim 6. "`just ci-viewer-graph` passed on the same change before it was committed (25 tests,
  25 pass)": `work/coder/r1.md`, "Gates"; also claim 5.
- "Review: approved; ... rebased onto `main` unchanged": `$CHANTIER log CR-569` has
  `r1 approved at afff576..., committed as 377d7db...`; unchanged by claim 0.
- "CI green at `5d5689d`": `gh pr checks 645`: checks, security, static, static-windows, viewer-graph,
  visual-scope pass; every other job skipping.
- The run before the rebase: `gh run view 48012325533 --json headSha,event,conclusion,jobs`:
  `377d7db... workflow_dispatch completed success`; integration (1 to 3), acceptance, perf, stress (1, 2),
  the four visual jobs, static, security, viewer-graph: success; release-check, toc-loop, pages, release,
  tag-release: skipped.
- No role name, no `STALE` mark, no image.

## Not done, and cleanup

No app-window test was run. The probe of claims 2 to 4 was not run again (carried). Every background
command I started had ended before the verdict (preflight, the ci-viewer-graph run and the waits on them).
No detached worktree was made. Nothing committed or pushed; the worktree is clean at the head. The home
path was replaced by `<worktree>` or `<home>` in my two new logs.

VERIFIED
