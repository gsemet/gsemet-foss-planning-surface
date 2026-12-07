# CR-561 verification

Head: 2b2fa2a167138882a42a11453e2c9b91c5615d2b

Base: a6209bf6e2146d45b8daed26e8e675bc4f69f1c7 (origin/main, the head's only parent). PR 631, draft, same head.

Result: claims 1 to 11 pass. This second pass judged the posted PR description only (claims 8 to 11).
No code or commit moved: `git rev-parse HEAD` and `git ls-remote origin <branch>` both give
2b2fa2a167138882a42a11453e2c9b91c5615d2b, and `origin/main` is still a6209bf6. No app-window run was
repeated.

`RUN` below is `just compile`, then
`STUDIO_REAL_INPUT_SCENARIO=qa210-replays npm run test:integration -- --trusted-only`, in one detached
worktree (removed), `just dev` first, one app window at a time. Logs and the patch description:
`verifier/evidence/before-after.md`.

## 1. PASS - main's scenario fails when the watcher event lags

Judged at a6209bf6 (base). carried from a6209bf: no commit moved.
`RUN` with `coder/proof.patch` (3 s delay and priming). Log `a-base-delay-priming.log`:

```text
failed: real-input/qa210-replays: Timed out waiting for the table to resolve the related target.
STEP failed: real-input (25283 ms): Timed out waiting for the table to resolve the related target.
Exit code:   1
```

## 2. PASS - the head's scenario passes under the same patch

Judged at 2b2fa2a. carried from 2b2fa2a: no commit moved.
`RUN` with the same delay and priming. Log `b-head-delay-priming.log`:

```text
passed: real-input/qa210-replays (81523 ms)
STEP done: real-input (81869 ms)
Exit code:   0
```

## 3. PASS - the pass comes from the refresh, at most once a second

Judged at 2b2fa2a. carried from 2b2fa2a: no commit moved.
Second `RUN` under the patch with a temporary trace in the wait (detached worktree only).
`b2-refresh-trace.log`, then the run's result:

```text
wait start
refresh #1 at 1027 ms
refresh #2 at 2035 ms
refresh #3 at 3042 ms
resolved after 3384 ms, refreshes=3
passed: real-input/qa210-replays (30478 ms)
Exit code:   0
```

## 4. PASS - the head passes without any patch

Judged at 2b2fa2a. carried from 2b2fa2a: no commit moved.
`git status --short` empty, `RUN`. Log `c-head-no-patch.log`:

```text
passed: real-input/qa210-replays (19128 ms)
STEP done: real-input (19234 ms)
Exit code:   0
```

## 5. PASS - only the test file changes, markers unchanged, no src/ change

Judged at 2b2fa2a. `git diff --name-status origin/main...HEAD`, run again in this pass:

```text
M	test/integration/realInput/qa210Replays.ts
```

carried from 2b2fa2a (markers): `git grep -nE "@(tests|implements)_req" <sha> --
test/integration/realInput/qa210Replays.ts` gave the same 14 markers in the same order at both SHAs.
`#S7` and `#S9` of SwRS-MDOKFSTUDIO-FMEDIT-010 stay above `scenarioLinkHintMatchesTable`.

`git diff origin/main...HEAD`, read again: the `REFRESH_COMMAND_ID` import, a two-line comment above
the write, the new wait description, and the refresh guarded by `Date.now() - refreshedAt >= 1_000`.
The precondition and the steps after the table resolves are not in the diff (spec 2 and 5.1).

## 6. PASS - the PR's two statements about the proof's preparation

Judged at a6209bf6. carried from a6209bf: no commit moved.

- "same preparation without the delay, previous test: passes": `RUN` with the priming only.
  `d-base-priming-no-delay.log`: `passed: real-input/qa210-replays (26397 ms)`, `Exit code:   0`.
- "A simpler priming ... did not make the previous test fail under the delay": `RUN` with the delay and
  open, first render, close. `e-base-delay-simple-priming.log`:
  `passed: real-input/qa210-replays (22354 ms)`, `Exit code:   0`.

## 7. PASS - requirements and local gates

Judged at 2b2fa2a. carried from 2b2fa2a: no commit moved.

- `just requirements-update`: exit 0, `0 indexes updated`, `0 requirement OKF projections updated`,
  `git status --short` empty. `just requirements-lint`: exit 0.
- `just preflight` (not rerun): `gates/preflight-2b2fa2a.log`, first line `rm -rf out .artifacts`, then
  `43 passed in 1.91s`, `plugin manifest check: passed`,
  `security-scan: passed for commit 2b2fa2a167138882a42a11453e2c9b91c5615d2b (blocking findings 0, failures 0)`,
  `exit=0` (read again in this pass).
- `chantier handoff CR-561`: `before first push at 2b2fa2a: just preflight: pass`. Its box
  `long gate passed` is still unchecked (the preflight was not recorded with `chantier gate`; the facts
  name no gate in chantier.yaml). For the Driver.

## 8. PASS - PR description: each Test plan proof names its SHA (failed in the first pass)

Judged at 2b2fa2a. `gh pr view 631 --json body,headRefOid`: head
2b2fa2a167138882a42a11453e2c9b91c5615d2b. `gh pr view 631 --json body --jq .body | diff
--strip-trailing-cr - work/pr-body.md` shows only `64d63` (one trailing blank line). SHAs in the posted
items:

```text
delay patch, previous test at a6209bf          -> claim 1 (a-base-delay-priming.log)
delay patch, new test at 2b2fa2a               -> claim 2 (b-head-delay-priming.log)
no patch, new test at 2b2fa2a                  -> claim 4 (c-head-no-patch.log)
same preparation ... previous test at a6209bf  -> claim 6 (d-base-priming-no-delay.log)
Requirements ... changes no file at 2b2fa2a    -> claim 7
Changelog: no user-facing change at 2b2fa2a    -> claim 10
Local gates ... at 2b2fa2a                     -> claim 7
Review: passed at 2b2fa2a                      -> claim 11
CI green at 2b2fa2a                            -> claim 9
```

The quoted result lines and times match the logs (grep of the five logs in this pass).

## 9. PASS - CI box against the forge's check list at the head

Judged at 2b2fa2a. `gh api repos/gsemet/markdown-okf-schema-studio/commits/2b2fa2a1.../check-runs
--paginate` (all `completed`), and `gh pr checks 631` (run 47764728004):

```text
success: static, static-windows, security, viewer-graph, visual-scope, checks
skipped: visual, visual-2, visual-3, visual-4, integration, acceptance, perf, stress, toc-loop,
         report, gallery, pages, release, release-check, tag-release
```

No check failed or is still running. The six named jobs are the six that passed; the visual and real
VS Code jobs are skipped, as the box says. The commit status API lists no status (`statuses: []`).

## 10. PASS - the description renders and matches the diff

Judged at 2b2fa2a.

- Rendering: `gh api .../pulls/631 -H "Accept: application/vnd.github.full+json" --jq .body_html` gives
  the headings, the lists, six checked task items and a `data-type="mermaid"` block. The diagram source
  parses: `mermaid.parse` (the worktree's `node_modules/mermaid`) returns `{"diagramType":"sequence"}`,
  exit 0. The drawing itself was not looked at in a browser. No image, no fold (the project template has
  none).
- Sections of `.github/PULL_REQUEST_TEMPLATE.md` all present and filled, plus Autonomous decisions and
  Known gaps. Grade 1. Impacts: "No visual change: only a test changes."
- Summary, Deliverables and Changes match the diff of claim 5.
- `git diff --name-only origin/main...HEAD -- CHANGELOG.md src requirements | wc -l`: `0` ("No product
  code changes", "no user-facing change"). Commit type `test`.
- "43 plugin manifest tests passed" and "0 blocking findings": gate log lines in claim 7.
- Autonomous decisions match the three answers of `02-answers.md`.

## 11. PASS - review box, known gaps, wording

Judged at 2b2fa2a.

- `chantier log CR-561`: `r1 approved at a6209bf6e2146d45b8daed26e8e675bc4f69f1c7, committed as
  2b2fa2a167138882a42a11453e2c9b91c5615d2b`, so "Review: passed at 2b2fa2a." has its note.
- No `STALE` or `UNVERIFIED` mark in the body. Known gaps has three bullets and no unlisted failed or
  uncaptured claim: the skipped jobs (claim 9), the simpler priming (claim 6), the spacing counted from
  the start of a refresh (the diff sets `refreshedAt = Date.now()` before awaiting the command).
- No internal reference and no role name as the doer of the work in the title or the body.

## Background tasks

None started in either pass.

VERIFIED
