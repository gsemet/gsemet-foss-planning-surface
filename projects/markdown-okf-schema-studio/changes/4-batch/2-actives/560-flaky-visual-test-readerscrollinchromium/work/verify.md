# CR-560 verification

Head: 309a5e024300dc40853886e3425ac41aa15d688d

Summary: the code, test and requirement claims hold at the head (claims 1 to 6). The pull request
description fails (claim 7). Only the description needs a change.

Paths: `<wt>` is the CR worktree, `verifier/` is `work/verifier/`. Runner: `verifier/runs.mjs`
(sets `STUDIO_REQUIRE_CHROMIUM=1`, runs
`node scripts/node-test.mjs breakout out/test/page/readerScrollInChromium.test.js`).
Windows, Node v24.22.2.

## 1. The browser test passes at the head, none skipped: holds (judged at 309a5e0)

Command: `just compile` in `<wt>` (exit 0), then `node verifier/runs.mjs <wt> <log> 5`, later `20`.

Output (`verifier/head-5-runs.log`, `verifier/evidence/after-head-20-runs.log`): 5 of 5 and 20 of 20
runs exit 0; each `ℹ tests 3`, `ℹ pass 3`, `ℹ fail 0`, `ℹ skipped 0`; no `missed the window` line.

The 20 + 20 loaded runs of `work/coder/r1.md` are the Coder's, not mine: not rerun under load. They
ran on the round 1 working tree, before the round 2 change of the test file (unit case and place of
the diagnostic).

## 2. The unit case accepts the failed CI trace and refuses the missed orders: holds (judged at 309a5e0)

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

Commands: `git worktree add --detach .../verify-560-base 309a5e0`,
`git -C .../verify-560-base checkout 863355ee^ -- src`, `npm ci`, `npm run compile` (exit 2, 39 type
errors, JavaScript emitted; the page bundle is built from `src/` by esbuild at test time), then
`node verifier/runs.mjs <before> <log> 3`, later `10`.

Output (`verifier/evidence/before-old-src-3-runs.log`, `before-old-src-10-runs.log`): 13 of 13 exit 1,
each `the page rests at the browser's position 725, not 164; 0 report(s) after the change: attempt 1/3: ...`;
0 `every attempt missed`, 0 `missed the window`. The other two tests of the file pass. The worktree is
removed (`git worktree list` no longer names it).

## 4. A missed window is repeated and logged; three misses fail with three traces: holds (judged at 309a5e0)

Command: `node verifier/copies.mjs <wt>`. In a copy of the compiled test the key is not sent on the
first N attempts, so the unchanged `hitWindow` judges real browser events.

Output (`verifier/copies.log`):

- N=1: exit 0, one `ℹ missed the window, attempt 1/3: ...` line, test passes.
- N=2: exit 0, lines for attempts 1/3 and 2/3, test passes.
- N=3: exit 1, `every attempt missed the window:` followed by the traces of attempts 1/3, 2/3, 3/3.

Copies removed (`ls out/test/page | grep -c zz-verify` gives 0).

## 5. Requirement notes, markers and log match the spec; no `src/` change; no approved text: holds (judged at 309a5e0)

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

## 6. Gates and CI: holds (judged at 309a5e0)

- `work/preflight.log` (Driver's run; first line `rm -rf out .artifacts`): `check: passed`,
  `ci-static: passed`, `security-scan: passed for commit 309a5e024300dc40853886e3425ac41aa15d688d`,
  `ci-security: passed`. `handoff CR-560` records the note `before first push at 309a5e0: just preflight: pass`;
  no `chantier gate` pass is recorded (the ship line says so).
- `git ls-remote origin`: the branch is at 309a5e0.
- CI at 309a5e0 (`gh pr view 632 --json statusCheckRollup`): static, security, viewer-graph and
  visual 1 to 4 SUCCESS; static-windows and report still running or queued when read.
- `visual` job log (job 146452753694): the three tests of the file pass, no `missed the window` line.

## 7. The pull request description: FAILS (judged at 309a5e0)

Command: `gh pr view 632 --repo gsemet/markdown-okf-schema-studio --json title,body,isDraft,headRefOid`.

Holds: title is a Conventional Commit subject; the project template's sections are filled; internal id
only under "Internal references"; Impacts says "No visual change" with the reason; CI box unchecked;
Review box names 309a5e0, matching the CR note `committed as 309a5e0...`; the Deliverables table and
code sketch match the test; the Known gaps figures match the Coder's logs (158 s and 58 s; 40 runs,
no miss, key after the hold start).

Fails:

- Proofs name no SHA. Test plan lines "New or changed tests", "Requirements" and "Local gates" carry
  none (`gh pr view 632 --json body` lines 42 to 45; the only SHA is on the Review line).
- "10 of 10 runs fail" and "20 of 20 runs ... and 20 of 20 under CPU load" were run on the round 1
  working tree (logs written 06:31 to 07:16; head committed 07:36, after the round 2 change of the
  test file). The body presents them under "Local gates" with no "carried" or earlier-state mention.

What would close it (body only, no code change):

- "New or changed tests": at 309a5e0, 13 of 13 fail with the old sources (claim 3; or name the 10 of 10).
- "Local gates": `just preflight` at 309a5e0; 20 of 20 passes at 309a5e0 (claim 1).
- The 20 loaded runs: say they ran before the last change of the test file (unit case and place of the
  missed-attempt log), at no commit.
- "Requirements": at 309a5e0 (claim 5).

Wording to narrow in the same edit (Changes): "every failure message carries the attempt number and
its trace". The setup checks inside `settledAt` and `keyAfterHeightChange` and an `atRest` timeout
carry neither; the checks on the judged run and "every attempt missed" do (spec point 4 asks only
those).

Not a failure, noted: "Known gaps" comes before "Autonomous decisions"; the default order is the
reverse, the project template is silent.

NOT VERIFIED
