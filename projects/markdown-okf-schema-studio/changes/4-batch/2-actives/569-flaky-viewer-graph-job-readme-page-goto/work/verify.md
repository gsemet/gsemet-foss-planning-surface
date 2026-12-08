# Verify CR-569, round 1

Head: 377d7db0523ea509d23cf7d34826dbdd54b27145

Base: `afff57673c3414baa92325b3dd8173770f3a6f06` (`origin/main`). PR 645, `headRefOid` equals the head.
Every claim below was judged at `377d7db`. Evidence files are in `work/verifier/evidence/`.

Result in short: the change does what the specification says (claims 1 to 7 pass). One sentence of the
posted PR description has no proof (claim 8), so the verdict is NOT VERIFIED. No code change is needed.

## 1. The diff touches only the site layout test: PASS (377d7db)

`git diff --stat origin/main...HEAD`

```
test/site/siteLayout.browser.test.ts | 6 ++++--
1 file changed, 4 insertions(+), 2 deletions(-)
```

The diff adds one `page.route("**/*", ...)` line before `page.goto` (continue when the origin is the local
server, else abort) and one sentence in the header comment. `git status --short` is empty.

## 2. Outside hosts cannot reach the result: PASS (377d7db, before at afff576)

Probe: `work/verifier/probe.js` (my own, not committed). Chromium resolves every host but 127.0.0.1 to a
local socket that accepts and never answers, below `page.route`. This covers the three badges and any
other outside host. `STUDIO_REQUIRE_CHROMIUM=1`,
`node scripts/node-test.mjs viewer-graph out/test/site/siteLayout.browser.test.js` after `npm run compile`.

Head (`after-hang.log`), exit 0:

```
✔ guard: the README's Cream and Dark picture table wraps and its pictures stay in their column (844.0882ms)
ℹ tests 7   ℹ pass 7   ℹ fail 0
```
Connections to the black hole in `after-hang-requests.log`: 0.

Base (`before-hang.log`), exit 1:

```
✖ guard: the README's Cream and Dark picture table wraps and its pictures stay in their column (30158.5979ms)
  page.goto: Timeout 30000ms exceeded.
ℹ tests 7   ℹ pass 6   ℹ fail 1
```
`before-hang-requests.log`: 3 `HOLE` lines (github.com once, img.shields.io twice).

README test duration: 30.16 s (fails) before, 0.84 s (passes) after. With the network as it is
(`*-plain.log`): 1.62 s before, 0.87 s after, 7 of 7 both ways.

Setup note: my first base run failed all 7 tests with `ENOENT ... out\vb\node_modules\katex\...` because
the detached base had no `node_modules`. With a junction to the head's, the result is the one above.

## 3. The aborted requests are the README badges: PASS (377d7db)

`after-hang-requests.log`, the only requests off 127.0.0.1, all from `/index.html`, all aborted:

```
FAILED  page=/index.html https://github.com/gsemet/markdown-okf-schema-studio/actions/workflows/ci.yml/badge.svg?branch=main net::ERR_FAILED
FAILED  page=/index.html https://img.shields.io/github/v/release/gsemet/markdown-okf-schema-studio?display_name=tag&sort=semver net::ERR_FAILED
FAILED  page=/index.html https://img.shields.io/github/license/gsemet/markdown-okf-schema-studio net::ERR_FAILED
```
`grep -n "shields\|badge" README.md`: line 5 holds these three images. `README.md` is not in the diff and
`site()` still renders it.

## 4. videos.html requests nothing outside: PASS (377d7db)

Same probe, `videoGallery.browser.test.js`, with the black hole (`videos-hang1*`) and without
(`videos-hang0*`). Both: 2 of 2 pass.

```
lines 14; REQUEST 14; REQUEST not on 127.0.0.1 0; HOLE 0
```
`git diff --quiet origin/main HEAD -- test/site/videoGallery.browser.test.ts`: unchanged.
`grep -rn networkidle test/`: only `siteLayout.browser.test.ts:115`, `videoGallery.browser.test.ts:111`
and a comment in `test/visual/capture.py:357`.

## 5. viewer-graph is green: PASS (377d7db)

CI, pull request run 48012182942 (`headSha` 377d7db), job 147292516422,
`gh run view --job 147292516422 --log`:

```
✔ guard: the README's Cream and Dark picture table wraps and its pictures stay in their column (1184.794403ms)
ℹ tests 25   ℹ pass 25   ℹ fail 0   ℹ skipped 0
ci-viewer-graph: passed
```
Heavy run 48012325533 (`headSha` 377d7db): job `viewer-graph` 147292989731 `completed success`. The run was
still `in_progress` when judged (report job pending); its job log was not yet readable.

Local `just ci-viewer-graph` at the head, two runs:
- first (`ci-viewer-graph-local.log`): FAILED, 24 of 25. The one failure is
  `videoGallery.browser.test`, "the Videos page loads no video file until a click...", assertion
  `the picture moves`. That file and its page are not changed by this CR; it passed in claim 4's two runs.
- second (`ci-viewer-graph-local-2.log`): `tests 25, pass 25, fail 0`, `ci-viewer-graph: passed`.

For the Driver: that video gallery failure is a separate random failure seen once on this loaded machine.
It is not caused by this change and may deserve its own inbox item.

## 6. just check and just preflight passed at the head: PASS (377d7db)

Not rerun. `$CHANTIER handoff CR-569` notes `before first push at 377d7db: just check: pass` and
`just preflight: pass`.
- `work/gates/check-377d7db-2.log`, first line `check: format passed (0.4 s)`, last `check: passed`
  (written 08:26, after the commit of 08:10).
- `work/gates/preflight-377d7db.log`, first line `rm -rf out .artifacts`, line 200
  `security-scan: passed for commit 377d7db0523ea509d23cf7d34826dbdd54b27145 (blocking findings 0, failures 0)`,
  last line `preflight exit 0`.
- `check-377d7db.log` is an earlier attempt stopped by `fork: Resource temporarily unavailable`; it is not
  the pass.

## 7. goto options unchanged, no timeout or retry: PASS (377d7db)

`grep -n "networkidle\|timeout"` on the file:

```
head: 115:      await page.goto(`${origin}/${route}`, { waitUntil: "networkidle" });
base: 113:      await page.goto(`${origin}/${route}`, { waitUntil: "networkidle" });
```
`git diff origin/main HEAD | grep -ci "retry\|timeout:"`: 0. `@tests_req` lines: 7 at base, 7 at head. No
assertion line is in the diff.

## 8. The PR description as posted: FAIL (377d7db)

`gh pr view 645 --json title,body,headRefOid`.

Failed sentence, second bullet of "Known gaps", stated as fact:

> In one local run on a machine at full CPU load, another test of the file, whose page is entirely local,
> hit the 30 s page load timeout; it passed on a rerun at lower load.

No log or note records that run. `grep -rIn "CPU\|under load\|lower load"` over the CR folder finds only
`work/pr-body.md:46`, the draft of this same sentence. The files holding `Timeout 30000ms` are the intent,
the specification, the coder's note, the PR draft and the two `before-hang.log` (the README test on the
base, not this event). The gate logs do not hold it either. I did not reproduce it.

To fix (description only, the head does not move): add the log of that run to the evidence, or mark the
bullet `**UNVERIFIED:**`, or narrow or drop it. Then a description pass.

The rest of the description holds:
- Summary and the code sketch match the diff (claims 1, 2).
- Table: the figures are those of `evidence/before-hang.log` (30147 ms), `after-hang.log` (798 ms),
  `before-plain.log` (15944 ms), `after-plain.log` (839 ms); my runs agree on the outcomes (claim 2). The
  plain-network "before" duration varies with the network (1.62 s in my run).
- "3 connections before, none after, all 7 pass", "the three badges", "videoGallery on 127.0.0.1": claims
  2, 3, 4.
- "The timeout, the wait condition and every assertion are unchanged, and no retry": claim 7.
- "No visual change", blast radius 1, "No behaviour change", "No user-facing change": claim 1.
- "just check and just preflight passed at 377d7db": claim 6. "ci-viewer-graph passed (25 tests)": claim 5.
- "Review: approved; committed unchanged as 377d7db": `$CHANTIER log CR-569` has
  `r1 approved at afff57673c3414baa92325b3dd8173770f3a6f06, committed as 377d7db0523ea509d23cf7d34826dbdd54b27145`.
- CI box: `gh pr checks 645`: checks, static, static-windows, security, viewer-graph, visual-scope pass;
  the others skipping.
- No internal id or role name, no `STALE` mark, no image.

## Cleanup

The detached base and its junction are removed (`git worktree remove --force out/vb`, exit 0). No
background task was started. The worktree is clean at the head. Nothing committed or pushed.

NOT VERIFIED
