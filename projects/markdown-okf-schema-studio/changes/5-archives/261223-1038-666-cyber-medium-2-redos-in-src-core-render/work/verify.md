# CR-666 verification (batch-16), repeat pass after the restack: VERIFIED
Head: 171635fc898bc93ad0f36a8fe37198883a602761
Base: 46d72ceb39023ff23106a3392066a02dd9308abd (the CR-662 branch of the stack; the PR is on origin/main)
open: none
CI at the head: every job that runs on a pull request passes.
Claims 1 to 7 are carried from b39fc26; claims 0, 8 and 9 are judged at 171635f.

## 0. The restack keeps the change

Judged at 171635f. `git rev-parse HEAD` = 171635fc898bc93ad0f36a8fe37198883a602761, equal to the remote
branch (`git ls-remote`) and to `gh pr view 783` `headRefOid`; `git status --short` empty.

- `git range-diff b25bc32e..b39fc268 46d72ceb..171635fc`: both commits differ only in the context of
  `CHANGELOG.md` and `requirements/tiers/log.md` (the lines the new base added), and in no added line.
- `git diff --stat b39fc268 171635fc`: only what the new base brought (CR-661, CR-662, es-toolkit).
  It lists no file under `src/core`, `src/host-web`, `test/core`, `test/host-web`, and none of the
  eight SwRS of this change.
- `git diff 46d72ceb 171635fc -- requirements/tiers/log.md`: one added `## 2026-12-23` entry for CR-666
  above the base's `## 2026-12-22`.
- `git grep -n -E "^(<<<<<<<|>>>>>>>|\|\|\|\|\|\|\|)" 171635fc -- CHANGELOG.md requirements`: no match.
- The one dependency change, `es-toolkit` 1.52.0 -> 1.54.0 in `package-lock.json`:
  `git grep -l es-toolkit 171635fc -- src test package.json` finds nothing.

## Setup of the carried claims

Run at b39fc268 (base b25bc32e). Node v24.22.2, Windows. Base and head were each compiled with `tsc`
(exit 0 for both) and probed through their built modules. Probes: `verifier/*.cjs`; outputs and how to
run them: `verifier/evidence/before-after.md`. No probe was run again in this pass.

## 1. Every row of the table of scans is fast at the row's size, with the same result

carried from b39fc26: the scanned sources and their tests are unchanged (claim 0).
`rows.cjs` on base then head (`rows-base.txt`, `rows-head.txt`). The result digest is identical for all
18 rows.

| Row | Size | Base ms | Head ms |
|---|---|---|---|
| 8e8f504f `<div ` | 100000 | 13.9 | 13.7 |
| 68f9e04e dollar spans | 12000 | 5099.7 | 8.3 |
| dd2d5a9d object value | 100000 | 5264.2 | 5.7 |
| 1b462282 data cell | 100000 | 8054.9 | 2.1 |
| 6af508da toctree entry | 100000 | 6141.8 | 0.4 |
| 89ad99ea heading spaces | 60000 | 6236.4 | 0.3 |
| eac5676d heading `[` | 100000 | 4856.8 | 0.1 |
| 97a21950 context tag | 100000 | 5212.7 | 0.3 |
| 0d104bd1 `<a ` | 60000 | 4947.9 | 9.0 |
| 7cd9013e details head / whole | 100000 / 450000 | 7200.4 / 5294.5 | 1.2 / 1.6 |
| 5e9de338 glob stars / class | 30 / 27 | 4829.6 / 4103.7 | 0.7 / 0.1 |
| neighbours: detailsClose, noteWrapped, kbd, span | 20000 | 5508.5, 5169.7, 4973.2, 5053.6 | 7.8, 104.1, 5.7, 5.9 |
| neighbour: div admonition | 40000 | 4445.8 | 0.3 |

## 2. The same through the whole render

carried from b39fc26: the renderer sources are unchanged (claim 0).
`whole.cjs` (`renderPreviewSource` with the Node file system): HTML and diagnostics digests identical on
base and head for every case outside the accepted exception. Base ms -> head ms: object value 5640->8;
toctree entry 6935->16; target heading spaces 6873->6; target heading `[` 5806->4; context tag
5813->2; `<details>` + 100000 spaces 7429->5; + 450000 spaces 134734->16; `<div ` x100000 in one block
22693->46; `<div ` x40000 4200->10; glob `*a` x14 5444->4; glob `[]*(a+)+[b]` 4444->2. Chart data cell
through `inlineChartFiles` 8335->3, same values (`[{"a":1},{"a":0.5},{"a":1000},{"a":"1.x"}]`). 2000
never-closed `<details>`, `<kbd>`, colour span, thread and nested cases: identical. Ordinary globs
identical; `[z-a]` raises the same `SyntaxError` on both.

`extensions.cjs` (syntax check on): digests and diagnostic lines identical. Dollar spans 4000: 598->52,
12000: 6089->116; `<div ` admonition x40000 8221->16; `<a ` x60000 without `>` 5316->26.

## 3. The accepted exception: a glob class that starts with `]`

carried from b39fc26: the glob source and its test are unchanged (claim 0).
From `whole-base.txt` and `whole-head.txt`:

- `[]a]*`: base `THREW SyntaxError: ... /^[]a][^/]*$/u: Lone quantifier brackets`; head renders the page
  ("After." present), links [], missing `["[]a]*"]`, no diagnostics.
- `[]`: base `THREW SyntaxError`; head renders, links [], missing `["[]"]`.
- `[]*x[y]`: links [] on both. `[]*[a]`: base lists `a.md`; head lists nothing and renders the page.

## 4. Pages are unchanged

carried from b39fc26: the renderer sources are unchanged (claim 0); the documents the new base changed
were not compared again.

- `pages.cjs`, output: `documents 1071 {"root":6,"docs":136,"requirements":774,"skills":6,"test":149},
  different 0, threw 0` with the syntax check off (10281109 bytes compared) and on (10303534 bytes);
  2 documents have a toctree.
- `differential.cjs`: 6000 random documents different 0, threw 0; 100000 glob patterns different 0
  (5405 listing something, 14991 throwing on both, 140 exception patterns left out); 4000 thread
  documents different 0; 200000 data cells different 0.
- `tags.cjs`: 20000 nested and crossed tag documents, different 0.

## 5. The new hostile tests fail on the base and pass on the head

carried from b39fc26: the tests and the sources they cover are unchanged (claim 0). They were run then
because the change adds them to the checks
(`node --import ./scripts/register-myst-patches.mjs --test <compiled test>`).

- `linearScans.test.js` of the head on the base build: 18 tests, pass 0, fail 18, each an
  `AssertionError` on time (4.0 to 8.1 s), no `TypeError` (`hostile-base.txt`).
- On the head: `tests 18, pass 18, fail 0` (`hostile-head.txt`).
- Head `disallowedHtml`, `documentGlob`, `htmlTagLines`, `scanEquivalence`, `host-web/webFiles`:
  `tests 49, pass 49, fail 0`, including "a toctree with a glob whose class starts with ] renders its
  page" (`changed-tests-head.txt`).
- Head `disallowedHtml.test` on the base build: `pass 17, fail 0`; the unclosed-tags time test takes
  2046 ms under its 3 s limit, as the specification expects.

## 6. The requirement scenarios are true

carried from b39fc26: the eight SwRS and the renderer sources are unchanged (claim 0).
Eight SwRS gain boundary or refusal scenarios. `claims.cjs` (whole render, head), every shape at n, 2n,
4n is about linear and under 111 ms, for example: dollar 3000/6000/12000: 45/63/111 ms; `<div `
25000/50000/100000: 18/23/40 ms; `<a ` 16/18/39 ms; `<details>`, `<kbd>`, span blocks 500/1000/2000: at
most 34 ms (`scaling-head.txt`). The refusal scenario (MYST-014 S8) is claim 3.

## 7. The "Known issue:" lines are true

carried from b39fc26: the eight SwRS and the renderer sources are unchanged (claim 0).
`claims.cjs` (`known-issues-head.txt`, `known-issues-bare.txt`); base behaves the same.

| Stated | Measured on the head (base) |
|---|---|
| 8000 + 8000 strikethrough lines, about 1 s | 861 ms (853) |
| 2000 colour spans, about 1 to 2 s; 4000 closed, about 6 | 1171 ms closed, 939 never closed (1171, 1001); 4701 ms |
| 2000 `<details open>` or `<kbd class="k">` never closed, about 0.5 s | 359 / 418 ms (418 / 416) |
| 4000 closed `<span>` or `<kbd>`, about 2 s | 1481 / 1173 ms (the line is on the slow side) |
| `<a>` stays fast (time) | 4000 closed 130 ms |
| about 2300 never closed can overflow the stack | details blocks: 2000 renders, 2300 throws "Maximum call stack size exceeded" (2300 too); span paragraph: 2300 renders, 5000 throws |

Note, not a failure: 4000 `<a href="x">` or `<b>` never closed in one paragraph also overflow the stack,
on the base and the head alike. The stack line names only `<details>`, `<kbd>` and `<span>`: true, but
not the whole list.

## 8. CHANGELOG line (the conflict resolved by the restack)

Judged at 171635f. `git diff 46d72ceb 171635fc -- CHANGELOG.md` adds one `fix:` line under
`## Unreleased`, after the base's `perf:` line (CR-661), which is kept: faster "in the scans this change
rewrites", pages unchanged except a toctree glob class starting with `]`, refs CR-666 and PR #783. The
text is the one judged at b39fc26. Claims 1 to 4 bear it out; the known issues above remain.

## 9. Gate and CI at the head (cited, not run here)

Judged at 171635f. `gh pr view 783`: head 171635fc, base `main`, draft, mergeable. Run 51285553567
(`pull_request`, `headSha` 171635fc898bc93ad0f36a8fe37198883a602761, conclusion success). `gh pr checks
783`: `static`, `static-windows`, `security`, `visual-scope`, `viewer-graph`, `embed`, `visual` to
`visual-4`, `report` and `checks` pass; `integration`, `acceptance`, `perf`, `stress`, `gallery` and the
other jobs that do not run on a pull request are skipped. The `npm audit` failure seen at b39fc26 is gone.

`$CHANTIER handoff CR-666`: no long gate passed at the head (none named in `chantier.yaml`); its last gate
log `preflight-3a1fa957.log` ends `PREFLIGHT-EXIT 1`, so no preflight pass is claimed. `log`: "move
2d261f6..171635f (conflict) inspector approved at 171635fc898bc93ad0f36a8fe37198883a602761".

## Not judged

The PR description (a full pass never judges it). No screenshot: no visual change is claimed.
