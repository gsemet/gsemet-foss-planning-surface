# Verification of CR-569

Head: 7803b548dd7a016b1ed4ae5e15eebdd61847a39c

Latest judgment: section 7, at the end. Sections 1 to 6 below are the history of the judgments at `44ad9b1`.

PR https://github.com/gsemet/chantier/pull/561 (draft), base the CR-568 branch at `33a8fb0f`. No earlier `verify.md`. Windows, uv 0.13.6, Git Bash and Windows PowerShell 5.1. Every claim below was judged at `44ad9b1`. Logs are in `verifier/evidence/`, home folder and username masked.

Setup: a throwaway clone of the head (`c`), a `git archive` export of it with no `.git` (`x`), a second clone under a path with a space (`s p/c`), and a new `UV_CACHE_DIR` (`uc`) that overrode the user's one in every `uv` and `uvx` call. All under `work/scratch/verifier/`. No `uv sync` in the main checkout, no cache cleaned.

## 1. The build check, as shipped (PASS)

Command: the one `python -P -c` block of the head's `evals/README.md`, extracted by `verifier/run_check.py`, which fills only the two `<this checkout>` placeholders (forward slashes). `verifier/cmp_command.py` on the spec and the README: the shipped command equals the spec's once its two quote pairs are removed (`quoted placeholders in the shipped command: 2`).

| Case | `--from` / argument | bash | PowerShell | Printed |
| --- | --- | --- | --- | --- |
| a | clone / clone | exit 0 | exit 0 | `...\verifier\c\skills\chantier\scripts\cli\src\chantier`, `served code is the checkout source` |
| b | export / clone | exit 0 | exit 0 | `...\verifier\uc\archive-v0\<id>\Lib\site-packages\chantier`, `served copy matches the checkout` |
| c: `cli.py` edited in the clone | export / clone | exit 1 | exit 1 | `['cli.py']` |
| d: c, run from `c/skills/chantier/scripts/cli/src` | export / clone | exit 1 | exit 1 | `['cli.py']` |
| back to equal | export / clone | exit 0 | not run | `served copy matches the checkout` |
| e: one extra file in the installed package in `uc` | export / clone | exit 1 | exit 1 | `['zz_verifier_extra.py']` |
| one file missing there | export / clone | exit 1 | not run | `['rails.py']` |
| path with a space | `s p/c` / `s p/c` | exit 0 | exit 0 | the spaced clone's source |
| path with a space, copy | export / `s p/c` | exit 0 | not run | `served copy matches the checkout` |

Controls, not the shipped command:
- without `-P`, case d's call: `served code is the checkout source`, `exit=0` (a wrong pass), so `-P` is needed;
- without the quotes, on the spaced path, both shells: `error: Failed to resolve `--with` requirement` / `Distribution not found at: .../verifier/s`, `exit=1`.

Logs: `check-a-b.txt`, `check-c-d-e.txt`, `check-space.txt`. The clone's `git status` was clean after the runs.

## 2. The new text pins fail on the base's documents and pass at the head (PASS)

In the throwaway clone: HEAD's tests and `evals/kit/dry_run.py`, first on the head, then with `git checkout 33a8fb0f -- AGENTS.md CONTRIBUTING.md evals/README.md <5 runbooks> skills/chantier/references` (restored after). The worktree was not touched.

- `pytest -q test_card_homes.py test_brief_bytes.py test_launch_modes.py`
  - head: `65 passed`, rc=0 (`pins-head.txt`);
  - base documents: `2 failed, 63 passed`, rc=1: `test_the_main_checkout_step_is_a_duty_after_every_merge`, `test_an_eval_launch_is_a_sync_moment_and_its_build_check_the_one_uvx_exception` (`pins-base-docs.txt`).
- `python evals/kit/dry_run.py --case audit-cost-no-uv`
  - head: `ok audit-cost-no-uv: ... the launch step ...`, `dry run: 1 of 1 cases as expected`, rc=0 (`dryrun-head.txt`);
  - base documents: `FAIL audit-cost-no-uv: evals/README.md ... missing [4 launch texts]`, rc=1; the four runbooks of `DOC_CHECKS` also lack both launch texts there (`dryrun-base-docs.txt`).
  - The dry-run part of `pins-head.txt` and `pins-base-docs.txt` is not the proof: the first run in `pins-head.txt` stopped (rc=4) because the new, empty cache had no `pytest` for the kit's offline `uv lock`. `dryrun-head.txt` is the rerun after fetching it into `uc`.
- `pytest -s test_brief_bytes.py -k chief-of-staff`: `brief-bytes role=chief-of-staff bytes=9489` (cap 9,500; over the old 9,400, so the raise is needed).

## 3. The run 7 report's note (PASS, one wording remark)

Log: `run7-note.txt`.
- `git diff --quiet 882959a 55ae4bba -- skills/chantier/scripts/cli/src`: `exit=0`.
- Run 7's `server.json` names `<uv cache>/archive-v0/jLWl60LX7XcfxHue/Lib/site-packages/chantier` as the `source` of both server and hub. That folder, read only: `package folder made 2026-12-02T15:59+00:00`; `882959a files differing: 0`; `55ae4bba files differing: 0`; `36f7d4b files differing: 25`. So the build's date and origin hold.
- `55ae4bba` is an ancestor of `36f7d4b` (exit 0), `882959a` is not (exit 1).
- The note's claims are those of the spec's section 5, plus "on 2026-12-02", and "the CLI the run's sessions and board ran", which is narrower than "the run's CLI" (the report's own line: `chantier 0.15.1 at 36f7d4b... (setup and audit)`). The board's part is proven above; I did not reread the run's session transcripts.
- Nothing else changed: `git diff --numstat 33a8fb0f 44ad9b1 -- evals/results/` prints `5 0 evals/results/real-foreman-2026-12-03-run7.md`.
- Remark, not a failure: the parenthesis "(the same change before its rebase merge, hence the later commit date)" follows `55ae4bba`, but git shows `882959a` is the commit before the rebase merge (only on the CR-551 PR branch) and `55ae4bba` the merged one (commit date 18:40 against 16:22). The words are the spec's and the recorded precision's own.

## 4. The specification's decisions against the diff (PASS)

`git diff 33a8fb0f 44ad9b1`: 16 files.

| Decision | Judged on |
| --- | --- |
| Q1 no CLI code | `git diff --name-only ... -- <cli src> chantier.py audit.py setup.py hosts/t3code.json`: 0 files |
| Section 1, Q2, Q4, Q7, Q11 | README preparation step 3, before `sandbox.py` (4) and `setup.py` (5): head, sync with `uv sync --locked --check` exit 0, processes, served build (case table above); the four "does not cover" items; no cache cleaning, no other way to run the CLI |
| Section 1, the rest | step 2 reworded; "The steps ... in order", the Preparation row (T3 Code and Desktop), "The yes covers", the staged campaign (anchor `#a-sandbox-campaign` = heading `### A sandbox campaign`) |
| Section 2 | `real-foreman`, `real-direct`, `full`, `claude-planted` hold both launch texts and the link; `ticket-summary` has a pointer; `copilot` unchanged (it refers to the common preparation text) |
| Section 3, Q3 | `chief-of-staff.md` and `topics/main-checkout.md` read as specified; README "A merge" has the operator sentence; `git grep "the main checkout must not move"`: no hit |
| Section 4, Q10 | `sync-checkout.md`, `AGENTS.md` (1 copy), `CONTRIBUTING.md` (2 copies): moment and exception, pinned by the new test |
| Q9 | `sync-checkout.md`: `1 1` numstat, its first paragraph only; the offer rule is unchanged |
| Q5, Q8 | claims 3 and 2 |
| Existing audit commands unchanged | removed diff lines naming `audit.py`: 0 |
| Q6 order | base `33a8fb0f` is the CR-568 branch's head (PR `behindBy: 0`) |

Never stopping a process it did not start, or without a yes (read of the shipped text): `evals/README.md:133` "No process is stopped without the user's yes"; `:134` "stops only its own board, on that yes"; `:138` any other one's command is "for the user to run by hand"; `:150-154` "None is stopped without the user's yes ... stops only its own board and watcher, on that yes ... The yes to launch the run does not cover this stop"; `:96`, `:112`, `real-foreman/RUNBOOK.md:57`, `full/RUNBOOK.md:54` say a stop takes its own yes. No added line has a session stop another's process. A real stop and restart was not exercised (no eval launch; out of scope, in Known gaps).

## 5. The PR description (PASS, judged from its source)

Read with `pull_request_read` at head `44ad9b1`; same body at the start and the end of this pass. Rendering was judged from the markdown source, not on the forge's page. No image.
- Diff: every one of the 16 files is covered by "Changes"; no claimed change is missing.
- "fails unquoted on a path with a space": proven (claim 1, control).
- "waited about 5 hours", cached build, fast-forward stopped: run 7 report, findings 1 and 11, and claim 3.
- "run's own setup and audit tools ran from the checkout": the report's "For maintainers" line.
- "no permission rule that chantier proposes covers it": `hosts/claude-code.md` proposes `uvx --from "<plugin root>" chantier *`, which does not match `... python -P -c`; `git grep "python -P" -- skills/chantier/references`: no hit.
- "watcher-started board runs detached": `AGENTS.md` ("started by a session's watcher, detached"); read, not run.
- "sync instructions give the stop command for one kind of board only": `sync-checkout.md` gives it for a `webui`-started server only.
- Test plan, new tests fail on the previous documents: claim 2.
- Test plan, local gates: carried from the Driver's logs at `44ad9b1`, not rerun: `scratch/driver/just-check-44ad9b1.log` `3596 passed, 39 skipped`; `eval-dry-run-44ad9b1.log` `dry run: 34 of 34 cases as expected`.
- Known gaps lists what is not proven (no real launch, Windows only, host prompt unknown). The Evidence, Verified and CI boxes are still open, rightly at this reading.

## Gates and CI

- Long gate, not rerun: `work/gates/20261203-122213.log` first line `gate CR-569 branch chantier/batch-33/cr-569-an-eval-launch-syncs-the-frozen-checkout head 44ad9b166e349a1fb4912dffb4aff7640bea65d4`, `result: pass at 44ad9b1...`; `handoff CR-569`: `[x] long gate passed`.
- CI at the last read: `just check (ubuntu)`, `just scenario (ubuntu)`, `just eval-dry-run (ubuntu)` success; `just check` on macOS and Windows pending (the Driver reads them).

## Notes for the Driver

- No background task or probe server started by me. Three `env.exe` processes (PIDs 29268, 4944, 35040, started 2026-12-02 17:20 to 17:22) run `shelf` probe servers of an older eval workspace, `chantier-eval/real-foreman-2026-12-02-t3`. They are not mine nor this CR's; left running.
- The throwaway clones, export and caches under `work/scratch/verifier/` were removed after the runs.
- Worktree at `44ad9b1`, clean; main checkout at `0abd626`, clean.

## 6. Description pass on the posted body (PASS), at `44ad9b1`

Section 5 judged the body as it stood at the first pass; this section judges the body posted since. Sections 1 to 4 are carried from `44ad9b1`: same head, nothing rerun.

| Claim | Command | Output |
| --- | --- | --- |
| Judged body, head, draft | `gh pr view 561 --repo gsemet/chantier --json title,body,headRefOid,isDraft` ; `diff` with `scratch/driver/posted-body.md` (CR stripped) | head `44ad9b166e349a1fb4912dffb4aff7640bea65d4`, draft; `SAME` |
| "Changes" covers the diff; "No CLI code changes" | `git diff --stat 33a8fb0f 44ad9b1` | 16 files, each named or covered; under `scripts/cli/` only the two test files, nothing under `src/` |
| Summary: 5 hours, older cached CLI, sandbox never fast-forwarded | `grep` of the run 7 report; `verifier/evidence/run7-note.txt` | findings 1 and 11, "5 commits behind"; 25 files differ from `36f7d4b` |
| "setup and audit tools ran from the checkout" | the report, "For maintainers" and `evals/kit/setup.py:480` | "`36f7d4b…` (setup and audit)"; `uv run --no-sync --project` |
| No permission rule proposed covers the check | `grep -rn 'python -P' skills/chantier/references` | no hit (rc=1) |
| A watcher-started board runs detached | read `hub/feed.py` `serve_argv`, `spawn` (not run) | "Start the board detached, never waited on: it outlives the watcher" |
| Review box `approved at 44ad9b1` | `chantier log CR-569 --batch batch-33` | `r2 approved at 33a8fb0f…, committed as 44ad9b166e349a1fb4912dffb4aff7640bea65d4` |
| Verified box | same log | `verdict result=VERIFIED head=44ad9b166e…` |
| Local gates box | tails of `scratch/driver/just-check-44ad9b1.log`, `eval-dry-run-44ad9b1.log` | `3596 passed, 39 skipped`; `dry run: 34 of 34 cases as expected` |
| Tests box; Evidence box | sections 1 and 2; `coder/r1.md` "The new pins fail on the base" | pins red on `33a8fb0f`, green at the head; shipped check passes on clone and export, fails stale and on an extra file, bash and PowerShell |
| Human and Autonomous decisions | `02-answers.md`, `investigator/investigation.md`, `coder/r1.md`, `r2.md` | match; nothing invented |
| Form | read of the markdown source against `pr-template.md` (rendering not seen on the forge's page) | order and fold right, nothing after `</details>`; no image; no STALE; internal references only in the last section; role names are defined product terms |

Remarks, not failures:
- Known gaps, watcher-started board: "Nothing is stopped then" is true of that board, the subject of the bullet. In preparation step 3 the session's own watcher, which is a background task, would still be stopped and started again.
- `coder/r2.md` left `docs/proofs/claude-code.md`'s quote of the allow-rule row with its old moments, and Known gaps does not list it. The page calls itself a record of trials "copied from the host card", so I do not count it as a gap of the change.

CI box: unchecked, rightly. `gh pr checks 561`, read once: `just check (ubuntu-latest)` pass, `just check (macos-latest)` pass, `just check (windows-latest)` pending, `just eval-dry-run (ubuntu-latest)` pass, `just scenario (ubuntu-latest)` pass.

No background task or probe started in this pass.

VERIFIED

(The `VERIFIED` above closed the judgments at `44ad9b1`.)

## 7. Judgment at `7803b54`, after the move

Head judged: `7803b548dd7a016b1ed4ae5e15eebdd61847a39c`, the PR's head and the remote branch's (`git ls-remote`). Move: `44ad9b1..7803b54`, old base `33a8fb0f`, new base `origin/main` `4e5c55ff`. Windows, uv 0.13.6, Git Bash and Windows PowerShell 5.1. Same method as sections 1 and 2: a throwaway clone and export under `work/scratch/verifier/`, new `UV_CACHE_DIR`s (`uc` for the tests, `uc2` for the build check). Logs: `verifier/evidence/move-*.txt`.

### 7.1 The move (PASS), at `7803b54`

Log: `move-main.txt`.
- `git range-diff 33a8fb0..44ad9b1 4e5c55f..a800006`: `=` (a clean rebase).
- The three commits under the old base against their merged form: `git range-diff 5f9ac1c1~1..33a8fb0f ed517e63~1..e5d9eab8`: three `=`, so CR-568's build behaviour, which the launch step relies on, is the one judged before.
- `git diff --numstat a800006 7803b54`: `4 3 .../tests/test_brief_bytes.py`, nothing else. One commit on the base.
- Paths changed both by `main` since `33a8fb0` and by the CR: `skills/chantier/references/chief-of-staff.md` only.

### 7.2 The brief cap and the card as merged (PASS), at `7803b54`

- `git diff origin/main HEAD -- .../chief-of-staff.md`: one line, the eval sentence. The card holds both `` `--unpriced` `` (from `main`) and the new sentence, once each; neither says anything against the other.
- `pytest -s test_brief_bytes.py -k chief-of-staff`: `brief-bytes role=chief-of-staff bytes=9503` at the head (`move-pins-head.txt`); `bytes=9394` with the documents of `4e5c55f` (`move-pins-base-docs.txt`). So `main`'s card is under its cap of 9,400, the CR's sentence adds 109, the old figure 9,500 is too low (9503) and 9,600 is the next hundred, as the table's rule says.
- `git show <rev>:.../test_brief_bytes.py`: `33a8fb0` 9_400, `4e5c55f` 9_400, `a800006` 9_500, `7803b54` 9_600. The docstring's added words (a card that also asks before `close --unpriced`) match the card.

### 7.3 The text checks fail on the new base's documents and pass at the head (PASS), at `7803b54`

Documents of `4e5c55f`: `git checkout 4e5c55f -- AGENTS.md CONTRIBUTING.md evals/README.md <5 runbooks> skills/chantier/references` in the throwaway clone (12 files differ), restored after.
- `pytest -q test_card_homes.py test_brief_bytes.py test_launch_modes.py`: head `65 passed`, rc=0; base documents `2 failed, 63 passed`, rc=1: `test_the_main_checkout_step_is_a_duty_after_every_merge`, `test_an_eval_launch_is_a_sync_moment_and_its_build_check_the_one_uvx_exception`.
- `python evals/kit/dry_run.py --case audit-cost-no-uv`: base documents `FAIL ... evals/README.md ... missing [4 launch texts]`, `0 of 1`, rc=1; head `ok audit-cost-no-uv: ... the launch step ...`, `dry run: 1 of 1 cases as expected`, rc=0.
- The kit's `DOC_CHECKS` file by file (`verifier/docchecks.py`): base documents, the README lacks its 4 launch texts and each of the 4 runbooks lacks both of its own; head, `missing []` for all five.
- In `move-dryrun-head.txt` the first two dry runs stopped with rc=4: my new cache lacked `pytest`'s index data for the kit's offline `uv lock`. The third, after fetching it, is the proof.

### 7.4 The build check as shipped (PASS), at `7803b54`

Log: `move-build-check.txt`. `verifier/run_check.py` runs the one `python -P -c` block of the head's `evals/README.md`, placeholders filled. `git diff 44ad9b1 7803b54 -- evals/README.md` is empty, and `cmp_command.py` still finds the spec's command once the two quote pairs are removed.

| Case | `--from` / argument | bash | PowerShell | Printed |
| --- | --- | --- | --- | --- |
| a | clone / clone | exit 0 | exit 0 | the clone's source, `served code is the checkout source` |
| b | export / clone | exit 0 | exit 0 | `...\uc2\archive-v0\<id>\Lib\site-packages\chantier`, `served copy matches the checkout` |
| c: `cli.py` edited in the clone | export / clone | exit 1 | exit 1 | `['cli.py']` |
| d: c, run from `.../cli/src` of the clone | export / clone | exit 1 | exit 1 | `['cli.py']` |
| back to equal | export / clone | exit 0 | not run | `served copy matches the checkout` |
| e: one extra file in the installed package | export / clone | exit 1 | exit 1 | `['zz_verifier_extra.py']` |
| extra file removed | export / clone | exit 0 | not run | `served copy matches the checkout` |

Path with a space, and the two controls (without `-P`, without quotes): carried from `44ad9b1`: the command is byte for byte the same.

### 7.5 `main`'s newer commits make no text of the CR false (PASS), at `7803b54`

Log: `move-main.txt`.
- Lines `main` added since `33a8fb0`, outside the CLI's `src/` and `tests/`, that name `uvx`, a sync, an eval or the main checkout: `0`.
- `git grep "the main checkout must not move"`: no hit (rc=1). `git grep "python -P" -- skills/chantier/references`: no hit, so no proposed permission rule covers the check, still.
- The "never run `uvx --from <checkout>`" sentence stands once in `AGENTS.md` and twice in `CONTRIBUTING.md`, each with the exception (pinned by the test of 7.3).
- The CR changes no file of the CLI's `src/`, the launcher, `audit.py`, `setup.py` or `hosts/t3code.json` (0 files).
- Run report note: `git diff --quiet 882959a 55ae4bba -- skills/chantier/scripts/cli/src` exit 0; `git diff --numstat 4e5c55f HEAD -- evals/results/`: `5 0 ...run7.md`.

Carried claims:
- Section 3 (the note's build date and origin): carried from `44ad9b1`: the file is unchanged by the move.
- Section 4 (each decision against the diff, no stop without a yes): carried from `44ad9b1`: range-diff equal, then only the test file amended; the one shared card is judged in 7.2.

### 7.6 `work/pr-body.md` (PASS); the posted body is behind it

- `work/pr-body.md`, the cap sentence (9,400 to 9,600, "together with the words that `main` added to the same card meanwhile"): true, 7.2. "No CLI code changes": true, 7.5. "Changes" still covers the diff: the same 16 files (`git diff --stat origin/main HEAD`). The rest is carried from `44ad9b1` (sections 5 and 6): unchanged text, and 7.5 finds nothing that `main` made false.
- Not judged as a failure, on the Driver's word that they are updated after this verdict: the Test plan's SHA marks and counts (`44ad9b1`, `33a8fb0`, `3596 passed`).
- **The body posted on PR 561 is not `work/pr-body.md` yet** (`gh pr view 561 --json body`, then `diff`): it still says the cap goes "from 9,400 to 9,500 bytes", which is false at this head. Its Review, Verified and CI boxes still name `44ad9b1`. It must be posted again before the PR is called ready, then the description pass run on it.

### Gates and CI, at `7803b54`

- Long gate, not rerun: `work/gates/20261203-131554.log` first line `gate CR-569 branch chantier/batch-33/cr-569-an-eval-launch-syncs-the-frozen-checkout head 7803b548dd7a016b1ed4ae5e15eebdd61847a39c`, `result: pass at 7803b548...`; `handoff CR-569`: `[x] long gate passed`, `head 7803b54`.
- `just check`, not rerun: the Driver's `scratch/driver/just-check-7803b54.log`: `3676 passed, 39 skipped`.
- `just eval-dry-run`: the Driver's run is at `a800006` (`eval-dry-run-a800006.log`: `dry run: 34 of 34 cases as expected`), only a test file of the CLI changed since; CI ran it at the head.
- CI (`pull_request_read` of PR 561, head `7803b548...`): 5 passed, 0 pending, 0 failed: `just check` (ubuntu, macos, windows), `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)`. PR mergeable, `behindBy: 0`, draft.

No background task or probe server started in this pass; no process query hit my scratch folder at the end. No `uv sync` in the main checkout, no cache cleaned; my own throwaway clone, export and caches were removed. Worktree and main checkout clean.

VERIFIED

## 8. Description pass on the posted body (PASS), at `7803b54`

Sections 1 to 7 are carried from their SHAs: same head, no gate or earlier proof rerun. Section 7.6's "the posted body is behind" no longer holds: the body was posted again.

| Claim | Command | Output |
| --- | --- | --- |
| Judged body, head | `gh pr view 561 --repo gsemet/chantier --json body,headRefOid,baseRefName,isDraft,commits` (`verifier/evidence/posted-body-forge.md`) | head `7803b548dd7a016b1ed4ae5e15eebdd61847a39c`, one commit, base `main`, draft |
| Posted body is `work/pr-body.md` | `diff` of the two, CR and trailing blank lines stripped | `SAME` |
| No username or home path | `grep -niE` for the user's names, machine name, `Users` and `/home/` paths on both files | no hit; no image in the body |
| Deliverables, Changes, Blast radius, Autonomous decisions against the diff | read of `git diff origin/main...HEAD` (16 files) | each file named or covered, each claimed change present, nothing under the CLI's `src/` |
| Tests box | section 7.3 | new checks fail on the documents of `4e5c55f` (`2 failed, 63 passed`; dry run case `FAIL`), pass at `7803b54` |
| Local gates box | `work/scratch/driver/just-check-7803b54.log`, `eval-dry-run-a800006.log`; first and last line of `work/gates/20261203-131554.log`; `git diff --numstat a800006 7803b54` (7.1) | `3676 passed, 39 skipped`; `34 of 34 cases as expected` at `a800006`, then only `test_brief_bytes.py` changed, as the box says; gate head `7803b54...`, `result: pass` |
| Evidence box | sections 7.4 and 7.3 | clone and export pass, stale copy and extra file fail, bash and PowerShell, at `7803b54`; base documents lack the launch step |
| Review box `approved at 7803b54` | `chantier log CR-569` | `r3 approved at a800006f..., committed as 7803b548...` |
| Verified box | same log | `verdict result=VERIFIED head=7803b548...` |
| CI box | `gh pr view 561 --json statusCheckRollup` | `just check` ubuntu, macos, windows, `just scenario`, `just eval-dry-run`: all `SUCCESS` |
| Known gaps still true | read of the diff and the log's notes | the "as `sync-checkout.md` says how" sentence and the run 7 parenthesis stand in the diff; no real launch and no non-Windows run of the build check is recorded |
| Form | read of the markdown source (forge page not seen) | sections and fold in order, no `STALE`, no `UNVERIFIED`; role names are defined product terms |

No background task or probe started in this pass.

VERIFIED
