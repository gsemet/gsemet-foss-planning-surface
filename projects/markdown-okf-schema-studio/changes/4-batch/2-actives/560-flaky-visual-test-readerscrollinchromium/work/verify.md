# CR-560 verification

Head: 309a5e024300dc40853886e3425ac41aa15d688d

Summary: claims 1 to 6 hold (carried, head unchanged). The edited pull request description holds
(claim 7, judged again). This second pass ran no test, as its order asked.

Paths: `<wt>` is the CR worktree, `verifier/` is `work/verifier/`. Runner: `verifier/runs.mjs`
(sets `STUDIO_REQUIRE_CHROMIUM=1`, runs
`node scripts/node-test.mjs breakout out/test/page/readerScrollInChromium.test.js`).
Windows, Node v24.22.2.

## 1. The browser test passes at the head, none skipped: holds (judged at 309a5e0)

carried from 309a5e0: head and worktree unchanged (`git rev-parse HEAD` 309a5e0, `git status --short` empty).

Command: `just compile` in `<wt>` (exit 0), then `node verifier/runs.mjs <wt> <log> 5`, later `20`.

Output (`verifier/head-5-runs.log`, `verifier/evidence/after-head-20-runs.log`): 5 of 5 and 20 of 20
runs exit 0; each `ℹ tests 3`, `ℹ pass 3`, `ℹ fail 0`, `ℹ skipped 0`; no `missed the window` line.

The loaded runs of `work/coder/r1.md` are the Coder's: not rerun under load. They ran on the round 1
working tree, before the round 2 change of the test file (unit case and place of the diagnostic).

## 2. The unit case accepts the failed CI trace and refuses the missed orders: holds (judged at 309a5e0)

carried from 309a5e0: head unchanged.

Trace source: `gh run view 46893033237 --repo gsemet/markdown-okf-schema-studio --attempt 1 --log-failed`:
`the key reached the page after the hold started: settle-run@0(0ms) scroll@200(144ms) layout@200+1pending(379ms) key@200+1pending(382ms) scroll@725+1pending(394ms) settle-run@725(395ms) hold-start@725(398ms) hold-end@725(798ms)`

Command: `node verifier/copies.mjs <wt>` (that exact text parsed and given to the compiled `hitWindow`
in a copy of the compiled test, removed after). Output (`verifier/copies.log`):

- `CI trace of run 46893033237: HIT at scroll@725`
- `missed` for each of: pass before the key's scroll; second pass pending, first ran before the
  scroll; scroll with no pass pending; layout with no pass pending; no key; key before the layout; no
  scroll after the key; no pass after the scroll.
- The unit case itself passes (claim 1 runs). Mutants of `hitWindow`: without the order check the
  unit case fails (`a pass ran before the key's scroll`); without either pending check it still
  passes, as the PR's Known gaps says.

## 3. With the old `src/`, the test fails on rule (a), on an attempt that hit the window: holds (judged at 309a5e0)

carried from 309a5e0: head unchanged.

Commands: `git worktree add --detach .../verify-560-base 309a5e0`,
`git -C .../verify-560-base checkout 863355ee^ -- src`, `npm ci`, `npm run compile` (exit 2, 39 type
errors, JavaScript emitted; the page bundle is built from `src/` by esbuild at test time), then
`node verifier/runs.mjs <before> <log> 3`, later `10`.

Output (`verifier/evidence/before-old-src-3-runs.log`, `before-old-src-10-runs.log`): 13 of 13 exit 1,
each `the page rests at the browser's position 725, not 164; 0 report(s) after the change: attempt 1/3: ...`;
0 `every attempt missed`, 0 `missed the window`. The other two tests of the file pass. The worktree is
removed (`git worktree list` no longer names it).

## 4. A missed window is repeated and logged; three misses fail with three traces: holds (judged at 309a5e0)

carried from 309a5e0: head unchanged.

Command: `node verifier/copies.mjs <wt>`. In a copy of the compiled test the key is not sent on the
first N attempts, so the unchanged `hitWindow` judges real browser events.

Output (`verifier/copies.log`):

- N=1: exit 0, one `ℹ missed the window, attempt 1/3: ...` line, test passes.
- N=2: exit 0, lines for attempts 1/3 and 2/3, test passes.
- N=3: exit 1, `every attempt missed the window:` followed by the traces of attempts 1/3, 2/3, 3/3.

Copies removed (`ls out/test/page | grep -c zz-verify` gives 0).

## 5. Requirement notes, markers and log match the spec; no `src/` change; no approved text: holds (judged at 309a5e0)

carried from 309a5e0: head unchanged (`git diff --stat origin/main...HEAD` read again: the same 4 files).

- `git diff --stat origin/main...HEAD`: 4 files (`requirements/tiers/log.md`, SwRS LIFE-108, SwRS
  LIFE-119, `test/page/readerScrollInChromium.test.ts`).
- `git diff --name-only origin/main...HEAD -- src | wc -l`: 0 (same for `package.json`, `.github`,
  `justfile`).
- `git diff origin/main...HEAD`: LIFE-108 changes one "Verification notes" Method line; LIFE-119 one
  Method line and one added sentence in a "Known issues" line; no front matter, normative behaviour
  or scenario line changes. The texts say what spec "Requirements" asks. Log entry dated 2026-12-07
  with change, cause (run 46893033237), figures and "No approved requirement changes".
- `grep -n "@tests_req" test/page/readerScrollInChromium.test.ts`: LIFE-119#S4 and LIFE-108#S1 on the
  key test (lines 258, 259), LIFE-119#S4 on the clamp test (line 313).
- Generated fields up to date: `requirements-lint passed` in the preflight log (claim 6).
- Spec points 1 to 4 of "What changes" and decisions 1 to 4 of `02-answers.md`: read in the test file
  (`ATTEMPTS = 3`, new tab per attempt, behaviour assertions once after the loop, `t.diagnostic`, no
  change to the hold's place).

Noted, not a failure: `requirements/tiers/log.md` says "20 of 20 passes on the head". Those runs
(`work/evidence2-head-20-runs.log`) were on the round 1 working tree, not on 309a5e0. 20 of 20 at
309a5e0 is proved separately by claim 1, so the figure holds at the head; the loaded 20 do not.

## 6. Gates and CI: holds (local gate judged at 309a5e0; CI list read again at 309a5e0)

- `work/preflight.log` (Driver's run; first line `rm -rf out .artifacts`): `check: passed`,
  `requirements-lint passed`, `ci-static: passed`,
  `security-scan: passed for commit 309a5e024300dc40853886e3425ac41aa15d688d`, `ci-security: passed`.
  `handoff CR-560` records the note `before first push at 309a5e0: just preflight: pass`; no
  `chantier gate` pass is recorded (none is defined in `chantier.yaml`).
- `git ls-remote origin <branch>`: `309a5e024300dc40853886e3425ac41aa15d688d`.
- `gh pr checks 632`: `checks`, `report`, `security`, `static`, `static-windows`, `viewer-graph`,
  `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope` all `pass`; `acceptance`, `gallery`,
  `integration`, `pages`, `perf`, `release`, `release-check`, `stress`, `tag-release`, `toc-loop`
  `skipping`.
- `visual` job log (job 146452753694), carried: the three tests of the file pass, no
  `missed the window` line.

## 7. The pull request description: holds (judged at 309a5e0, edited body)

Commands: `gh pr view 632 --json title,body,headRefOid,isDraft` (head 309a5e0, draft);
`gh api repos/gsemet/markdown-okf-schema-studio/pulls/632 -H "Accept: application/vnd.github.html+json" --jq .body_html`.

Rendering: sections, table, code block and task list render; no image; no `STALE` or `UNVERIFIED` mark.

What the earlier judgment failed, now closed:

- SHA on the proofs: "New or changed tests", "Requirements", "Local gates", "Review" and "CI green"
  each name 309a5e0.
- "13 of 13 runs fail on the first attempt": counted again in the two `before-old-src` logs: 3 and 10
  runs `exit 1`, `fail 1`, each with "the page rests at the browser's position" (claim 3).
- "25 of 25 runs pass": `head-5-runs.log` 5 `exit 0`, `after-head-20-runs.log` 20 `exit 0`, all
  `pass 3`, `skipped 0` (claim 1).
- The loaded runs: now said to be on an uncommitted state before the last change of the test file.
  `evidence3-load-batch1.log` runs 1 to 10 and `evidence3-load-batch2.log` runs 1 to 10: `pass`,
  `missed attempts 0` (written 06:53 and 07:01; `work/coder/r2.md` changed only the test file after,
  `hitWindow` unchanged).
- "Changes" wording narrowed to "the failure messages of the checks on the run that counts": the
  diff shows `${where}` on each of those assertions.

Other claims:

- "`just preflight` passes (static and security stages)", "generated content up to date": claim 6.
- "markers unchanged": no `@tests_req` line is added or removed in `git diff origin/main...HEAD`.
- "CI green" line: matches `gh pr checks 632` (claim 6).
- Summary "failed once on `main` ... passed on a rerun": `gh run view 46893033237` gives `push` on
  `main`, attempt 1 `failure` (jobs `visual`, `checks`), attempt 2 `success`.
- Deliverables, code sketch, "three missed orders", Autonomous decisions: match the diff and
  claims 2 to 4.
- Known gaps: the pending checks (claim 2 mutants); 40 runs, all `key after hold-start`
  (`evidence2` 20, load batches 10 and 10); 158 s is batch 1 run 11 (`157831 ms`, one attempt), the
  next slowest 58 s (run 8, `57587 ms`). `before-after.md` lists no pair left uncaptured.
- Diff and description agree: 4 files, each covered by "Changes".
- Review box: `log CR-560` holds `r2 approved at a6209bf6..., committed as 309a5e02...`.
- Internal id only under "Internal references"; no role name as doer.

VERIFIED
