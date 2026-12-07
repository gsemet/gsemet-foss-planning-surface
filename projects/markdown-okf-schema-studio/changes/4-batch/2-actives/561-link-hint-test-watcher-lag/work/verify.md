# CR-561 verification

Head: 2b2fa2a167138882a42a11453e2c9b91c5615d2b

Base: a6209bf6e2146d45b8daed26e8e675bc4f69f1c7 (origin/main, the head's only parent). PR 631, draft, same head.

Result: the change does what the specification says (claims 1 to 7 pass). The PR description fails
one rule (claim 8): a body edit fixes it, with no code change and no new commit.

Runs: one detached worktree (removed), `just dev` first, one app window at a time. `RUN` below is
`just compile`, then `STUDIO_REAL_INPUT_SCENARIO=qa210-replays npm run test:integration -- --trusted-only`.
Logs and the patch description: `verifier/evidence/before-after.md`.

## 1. PASS - main's scenario fails when the watcher event lags

Judged at a6209bf6 (base). `RUN` with `coder/proof.patch` (3 s delay and priming). Log `a-base-delay-priming.log`:

```text
failed: real-input/qa210-replays: Timed out waiting for the table to resolve the related target.
STEP failed: real-input (25283 ms): Timed out waiting for the table to resolve the related target.
Exit code:   1
```

## 2. PASS - the head's scenario passes under the same patch

Judged at 2b2fa2a. `RUN` with the same delay and priming. Log `b-head-delay-priming.log`:

```text
passed: real-input/qa210-replays (81523 ms)
STEP done: real-input (81869 ms)
Exit code:   0
```

## 3. PASS - the pass comes from the refresh, at most once a second

Judged at 2b2fa2a. Second `RUN` under the patch with a temporary trace in the wait (detached worktree
only). `b2-refresh-trace.log`, then the run's result:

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

Judged at 2b2fa2a. `git status --short` empty, `RUN`. Log `c-head-no-patch.log`:

```text
passed: real-input/qa210-replays (19128 ms)
STEP done: real-input (19234 ms)
Exit code:   0
```

## 5. PASS - only the test file changes, markers unchanged, no src/ change

Judged at 2b2fa2a. `git diff --name-status a6209bf6 2b2fa2a`:

```text
M	test/integration/realInput/qa210Replays.ts
```

`git grep -nE "@(tests|implements)_req" <sha> -- test/integration/realInput/qa210Replays.ts`: the same 14
markers in the same order at both SHAs (lines shift only). `#S7` and `#S9` of
SwRS-MDOKFSTUDIO-FMEDIT-010 stay above `scenarioLinkHintMatchesTable` (head lines 290, 291, 297).

`git diff origin/main...HEAD`: the `REFRESH_COMMAND_ID` import, a two-line comment above the write, the
new wait description, and the refresh guarded by `Date.now() - refreshedAt >= 1_000`. The precondition
and the steps after the table resolves are not in the diff (spec 2 and 5.1).

## 6. PASS - the PR's two statements about the proof's preparation

- "same preparation without the delay, previous test: passes". Judged at a6209bf6, `RUN` with the
  priming only. `d-base-priming-no-delay.log`: `passed: real-input/qa210-replays (26397 ms)`, `Exit code:   0`.
- "A simpler priming ... did not make the previous test fail under the delay". Judged at a6209bf6,
  `RUN` with the delay and open, first render, close. `e-base-delay-simple-priming.log`:
  `passed: real-input/qa210-replays (22354 ms)`, `Exit code:   0`.

## 7. PASS - requirements and local gates

Judged at 2b2fa2a.

- `just requirements-update`: exit 0, `0 indexes updated`, `0 requirement OKF projections updated`,
  `git status --short` empty. `just requirements-lint`: exit 0.
- `just preflight` (not rerun): `gates/preflight-2b2fa2a.log`, first line `rm -rf out .artifacts`, then
  `43 passed in 1.91s`, `plugin manifest check: passed`,
  `security-scan: passed for commit 2b2fa2a167138882a42a11453e2c9b91c5615d2b (blocking findings 0, failures 0)`,
  `exit=0`.
- `chantier handoff CR-561`: `before first push at 2b2fa2a: just preflight: pass`. Its box
  `long gate passed` is still unchecked (the preflight was not recorded with `chantier gate`; the facts
  name no gate in chantier.yaml). For the Driver.
- Review box: `chantier log CR-561` has `r1 approved at a6209bf6..., committed as 2b2fa2a1...`.
- CI: not waited for, not judged. The CI box is unchecked in the body.

## 8. FAIL - PR description: the Test plan proofs name no SHA

Judged at 2b2fa2a. `gh pr view 631 --json body` equals `pr-body.md` (but one trailing blank line).
Rule (`chantier help verifier-description`): NOT VERIFIED when "a proof names no SHA". The project
template is silent on this, so `references/pr-template.md` applies: "Each proof names its SHA (seven
characters)". Checked items with no SHA:

```text
- [x] New or changed tests (they fail on the previous code). Proof with a temporary, uncommitted patch ...
- [x] Requirements: no behaviour change; `just requirements-update` changes no file.
- [x] Local gates: `just preflight` passes on Windows (...)
```

Only `Review: passed at 2b2fa2a.` names one.

To fix (body only): add "at 2b2fa2a" to the Requirements and Local gates items, and to the first item
"previous test at a6209bf, new test at 2b2fa2a". Claims 1, 2, 4, 6 and 7 above support those SHAs.

The rest of the description matches the diff and the evidence: Summary, Deliverables (diagram source
read, rendering on the forge not looked at), Changes, "No visual change", grade 1, Autonomous decisions
(match `02-answers.md`), Known gaps, no internal reference, no image, no STALE mark.

## Background tasks

None started. No process from the detached worktree was left running.

NOT VERIFIED
