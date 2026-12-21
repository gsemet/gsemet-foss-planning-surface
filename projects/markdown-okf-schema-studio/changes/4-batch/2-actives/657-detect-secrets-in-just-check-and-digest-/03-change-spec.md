# Run detect-secrets in just check and document pinned digests

## Sources

- `intake/request.md` (batch-15 retro, kept point).
- The batch-15 retro line in `changes/5-archives/batches/batch-15.md` of the planning surface: "add
  the step to `just check` and name digests next to the canaries in 'Fake secrets in tests' of
  CONTRIBUTING.md, so a Driver never proposes the forbidden baseline allowance".
- `02-answers.md` (Chief of Staff, 2026-12-21): the answers to the four questions of the first
  draft (static CI jobs, untracked files, existing allowances, path strings).
- The spec-critic's three points, decided by the Chief of Staff (2026-12-21): the vendor exclusion
  of the baseline, the Base64 picture entry that stays, the Linux verdict (D8 to D10).

## Goal

A test that pins a hex digest (the SHA-256 of a generated document or stylesheet) turned the
`security` job red after the push in four CRs of batch-15 (CR-614, CR-638, CR-629, CR-642), each
time costing a coder round. `just check` runs no detect-secrets, so the finding showed only in CI,
and "Fake secrets in tests" in CONTRIBUTING.md names only canaries, so two of the four fixes added
or moved a `.secrets.baseline` allowance (commits `918cf0fd`, `6d04b434`) where the other two built
the value at run time (`3ccd87fc`, `8cbd4286`).

After this change:

1. `just check` fails, before any commit or push, on a detect-secrets finding that
   `.secrets.baseline` does not allow, in a tracked file or in a new file not yet committed, with the
   same `BLOCKING detect-secrets: <file>:<line>: <type> (not allowed)` line that the `security` job
   prints.
2. "Fake secrets in tests" of CONTRIBUTING.md names pinned digests and long path strings, and gives
   the one accepted way to write them: built at run time from pieces, never a `.secrets.baseline`
   entry.
3. `.secrets.baseline` holds no allowance for a pinned digest or a path string of a test: the
   pinned values it allowed are written in the run-time form.

## Decisions

- D1 (request, retro): `just check` gets a detect-secrets step, so the finding shows locally before
  the push.
- D2 (request, retro): "Fake secrets in tests" names pinned digests next to the canaries, with the
  accepted way to write them.
- D3 (retro: "the forbidden baseline allowance"): for a pinned digest, the accepted way is the
  run-time form; adding or moving a `.secrets.baseline` entry for it is not accepted, as for a canary.
- D4 (answer Q1): the static CI jobs skip the new step with `STUDIO_STEPS_SKIP`. The `security` job
  already runs detect-secrets on every PR, and CI stays as it is (no change to `just dev-ci` or
  `.github/workflows/ci.yml`).
- D5 (answer Q2): the step also scans the untracked files that git does not ignore
  (`git ls-files --others --exclude-standard`): a new test file is caught before its first commit.
- D6 (answer Q3): in this CR, the 10 pinned-value entries of the five test files are rewritten to
  the run-time form, and they and the stale `test/core/preview/commentStyles.test.ts` entry are
  removed from `.secrets.baseline`.
- D7 (answer Q4): "Fake secrets in tests" also covers the Base64 path-string case of CR-642
  (`test/site/siteLayout.browser.test.ts`), with the same run-time building.
- D8 (critic point 1): the step keeps the baseline's vendor exclusion
  (`^vendor[/\\](?:drawio|gitleaks)[/\\]`) while it leaves `.secrets.baseline` out of the scan.
- D9 (critic point 2): the Base64 PNG `PICTURE` entry of
  `test/page/commentInContainerInChromium.test.ts` stays in the baseline (it is not one of the five
  files of D6). "Fake secrets in tests" says that the remaining entries are audited ones and that
  none is added.
- D10 (critic point 3): this CR proves the step's verdict on Windows only. Its Linux verdict is not
  proved by a run in this CR: it is covered by the `security` CI job on Linux, which runs
  detect-secrets through the same `security_scan_summary.py` judgment.

## What changes

### 1. A detect-secrets step in `just check` (`justfile`)

- A new target, `check-secrets` (name open to the coder if a better one fits the `check-*`
  family), runs detect-secrets from the `.venv/security` environment (the one `just security-scan`
  uses; `just dev` fills it through `_security-envs`) with the plugins and filters of the committed
  `.secrets.baseline`, and judges the result against that baseline exactly as `just security-scan`
  does.
- Files scanned (D5): the tracked files as they are in the working tree (uncommitted edits
  included), plus the untracked files that git does not ignore
  (`git ls-files --others --exclude-standard`). Two traps, read in
  `.venv/security/Lib/site-packages/detect_secrets/core/scan.py` (`get_files_to_scan`):
  - `detect-secrets scan` with a directory argument (or none, which means `.`) keeps only the files
    of `git ls-files`, and that filter then applies to every argument: a file path given next to
    `.` is dropped when git does not track it. The untracked files are therefore scanned by a
    separate run that gets only file paths (no directory), and the step judges the union of the two
    results.
  - The tracked files cannot be passed one by one: their list is 3546 paths, about 167,000
    characters, over the Windows command-line limit (32,767). The tracked scan keeps the directory
    form; the untracked list, usually short, is passed as paths (in several runs if it is long).
  - With no untracked file, the second run is skipped and the step still passes or fails on the
    tracked scan.
- The committed `.secrets.baseline` is never rewritten: `detect-secrets scan --baseline <file>`
  rewrites the file it is given, so the step copies `.secrets.baseline` under
  `out/reports/check/` (for example `out/reports/check/detect-secrets-allowed.json` and
  `out/reports/check/detect-secrets.json`) and scans with the copy. `git status` is clean after the
  step.
- Exclusions (D8): the step leaves `.secrets.baseline` itself out of the scan and keeps the
  baseline's own exclusion of `vendor/drawio/` and `vendor/gitleaks/`. `--exclude-files` on the
  command line replaces the baseline's `should_exclude_file` pattern; it does not add to it.
  Measured while writing this specification (working tree at `e4516b2a`, a copy of the baseline):
  - no flag: `.secrets.baseline` is scanned (36 findings in it, its own hashed secrets) and
    `vendor/` is excluded;
  - `--exclude-files '^\.secrets\.baseline$'`: the copy's pattern becomes that one alone, and the
    scan reports 255 findings, 238 of them under `vendor/` (the critic's count, 255, reproduced);
  - one combined pattern, `--exclude-files '^(?:vendor[/\\](?:drawio|gitleaks)[/\\]|\.secrets\.baseline$)'`:
    17 findings in 9 files, none under `vendor/` and none in `.secrets.baseline`, all of them
    allowed by the committed baseline.
  The step uses one combined pattern. Either it is written in the recipe next to a comment naming
  the baseline's pattern, or it is built from the pattern read in `filters_used` of the committed
  baseline (so the two cannot drift); the coder picks one and a test holds it (the step's pattern
  covers the baseline's). In the export of `security-scan` the baseline file is the `--baseline`
  argument and is skipped, so `security-scan` needs no such flag. Files under `out/` are ignored by
  git and are never in the untracked list.
- Like `security-scan`, it sets `PYTHONUTF8=1` and passes `--no-verify`.
- When `.venv/security` has no detect-secrets, the step fails with a line in the form of
  `security-scan`'s: `check-secrets: detect-secrets is missing from .venv/security; run 'just dev'`.
- The judgment is the one of `scripts/security_scan_summary.py`, not a copy: a new mode of that
  script (beside `--vsix-only`, for example `--detect-secrets-only` with the report paths as
  options) runs `detect_secrets()` on the step's reports and prints the same summary line
  (`detect-secrets <version>: <n> high (new <n>, allowed <n>, stale allowances <n>)`), the same
  `stale allowance (reported): ...` and `BLOCKING detect-secrets: ...` lines, and a last line with
  the verdict (for example `check-secrets: passed` / `check-secrets: FAILED (blocking findings <n>,
  failures <n>)`). A stale allowance is reported, never blocking, as in `security-scan`. A
  detect-secrets exit status other than 0, or a missing or unreadable report, is a failure, as in
  `judged()`.
- `check` lists the step after `format` (`check-secrets:format`) in its `scripts/run-steps.sh`
  call; it reads the sources and writes only its own files under `out/reports/check/`, so it runs
  in parallel with the others. Its log is `out/reports/check/check-secrets.log` like every step.
- The `check:` recipe comment (the line that lists its steps) names the new step.
- Paths in detect-secrets' results are written with `\` on Windows: the judgment already normalises
  them (`slashes()`).

### 2. `scripts/security_scan_summary.py` and its tests

- The new mode above; the module docstring names it as it names `--vsix-only`. `security-scan`'s
  own call is unchanged.
- `test/build/test_security_scan_summary.py` gets the cases of the new mode on written reports:
  no finding (passed), a finding not in the baseline (BLOCKING, exit 1), a finding allowed with
  `"is_secret": false` (passed), an allowance no finding uses (reported, exit 0), a finding found
  only in the untracked-files report (BLOCKING), a missing report and a non-zero detect-secrets
  status (FAILURE). Any fake value in these tests follows "Fake secrets in tests" (built at run
  time).

### 3. The static CI jobs (D4)

- `ci-static` (`justfile`): the Linux scope runs `STUDIO_STEPS_SKIP="check-secrets" just check`;
  the `windows` scope runs `STUDIO_STEPS_SKIP="requirements-lint check-secrets" just check`. The
  recipe comment says why: `just dev-ci` does not fill `.venv/security`, and the `security` job runs
  detect-secrets on every PR.
- `.github/workflows/ci.yml` and `just dev-ci` are unchanged.
- `just preflight` runs `ci-static` and `ci-security` in sequence, so the local full gate still runs
  detect-secrets once, through `just security-scan`.
- `test/build/test_check_runner.py`: `STEPS_OF_CHECK` gets the new step, and
  `test_ci_static_scopes_run_the_steps_of_check_and_leave_the_os_independent_ones_to_linux` expects
  `check-secrets` left out of both scopes (its name and comment say so), `requirements-lint` still
  left out of `windows` only.

### 4. The existing allowances (D6, D9)

- Rewrite in the run-time form (pieces of at most 8 characters joined, with a one-line comment
  saying why) the 10 pinned values that `.secrets.baseline` allows today in five test files:
  - `test/build/perf547ThreadIndex.test.ts`: 3 SHA-256 digests (the `fingerprint(...)` and
    `sha256(JSON.stringify(files))` assertions);
  - `test/build/perfComplexDocument.test.ts`: 4 `sha256` values of `EXPECTED`;
  - `test/build/perfCampaign.test.ts`: the stub commit `sha`;
  - `test/site/poGallery.test.ts`: the stub `revision`;
  - `test/site/reviewIndexText.test.ts`: the stub `revision`.
  The values themselves do not change: each test passes with the same expected value.
- Remove those 10 entries and the stale `test/core/preview/commentStyles.test.ts` entry from
  `.secrets.baseline`. These entries stay, audited (`"is_secret": false`): `guidelines.lock.json`,
  `scripts/copilot-plugin-publish.mjs`, `.agents/skills/markdown-studio-exploratory-qa-claude/SKILL.md`
  and the Base64 PNG `PICTURE` of `test/page/commentInContainerInChromium.test.ts` (D9). That last
  entry says line 239; the picture is now at line 270. When the baseline is rewritten by
  detect-secrets in this CR (for example by a scan that updates line numbers), its `line_number`
  becomes 270 with it; the judgment keys on path, type and hashed secret, not on the line, so no
  hand edit is needed for the verdict. The file stays a valid detect-secrets 1.5.0 baseline (its
  plugins and filters untouched).

### 5. CONTRIBUTING.md

- "Fake secrets in tests" names, next to the canaries:
  - pinned digests: a test that pins a hex value (the SHA-256 of a generated document, a
    stylesheet, a reference file; a stub commit hash or revision) holds a literal that
    detect-secrets flags as `Hex High Entropy String`;
  - long path strings (D7): a path literal such as a requirement page path can be flagged as
    `Base64 High Entropy String`.
  The accepted way for both: build the value at run time from pieces (at most 8 characters each for
  a hex value, `[...].join("")` in TypeScript, `"".join([...])` in Python; the path segments joined
  with `[...].join("/")`), with a one-line comment saying why. Cite
  `test/core/preview/commentStyles.test.ts` for the digest and `test/site/siteLayout.browser.test.ts`
  for the path; the text gives the form in words or with values that are not flagged, never a whole
  64-character hex literal or a flagged path, since documentation is scanned too. No
  `.secrets.baseline` entry is added or moved for either, and no `pragma: allowlist secret` comment;
  when a pinned value changes, its pieces change.
- It says that the entries left in `.secrets.baseline` are audited ones (`"is_secret": false`,
  from before this rule) and that none is added (D9).
- The paragraph "To prove it" says that `just check` (its new step) shows a detect-secrets finding
  in the working tree before the commit, new untracked files included, and that `just
  security-scan` stays the proof on the committed tree (detect-secrets, semgrep, plugin-scanner,
  gitleaks).
- "Checks" (the paragraph on what `just check` runs) names the new step, and that `ci-static`
  leaves it to the `security` job.

### 6. Other documents that list what `just check` runs

- `AGENTS.md`, "Main targets", the `just check` line: add the detect-secrets step.
- `docs/how-we-test.md`, the security level: today it says "`just check` runs `just security` but
  neither `just audit` nor the scan"; it says that `just check` runs detect-secrets on the working
  tree (not in the static jobs), and that the full scan stays `just security-scan`.

### 7. Requirements (okfreq)

- The step is a new behaviour of the repository check. Per `requirements/guidelines/project.guidelines.md`
  ("During a change"), it gets an SwRS in the `delivery` scope, derived from
  `StRS-MDOKFSTUDIO-TRUST-006` like `SwRS-MDOKFSTUDIO-DELIV-032/033/034` (a new SwRS, since no SwRS
  covers detect-secrets today), with a nominal scenario (no finding: passes), a refusal (a finding
  the baseline does not allow, in a tracked or an untracked file: the BLOCKING line, `just check`
  fails) and the allowed and stale cases; `@implements_req` at the recipe or the new mode of the
  summary script, `@tests_req` at each test of section 2; `just requirements-update` and a dated
  entry in `requirements/tiers/log.md`; `just requirements-ids-check` passes.

## Out of scope

- The `security` job and `just security-scan` (their scan, their export of the committed tree,
  their verdict): unchanged.
- semgrep, plugin-scanner and gitleaks in `just check`.
- A pre-commit or pre-push hook.
- The CI workflow and `just dev-ci`.
- The audited `.secrets.baseline` entries outside the five test files of D6 (listed in section 4).
- A run of `check-secrets` on Linux (D10).

## Evidence

All at the head under test, in the CR's worktree, after `just dev`, on Windows (the owner's
machine).

1. `just check` passes with the new step listed as `check: check-secrets passed (<s> s)`; the
   summary shows its time. Measured while writing, on Windows with the combined pattern: 33 to 34 s
   on an idle machine (90 s once under load); with `vendor/` wrongly included, 97 s under load (the
   critic measured 57.6 s). The step runs in parallel with `release-tests`, so the total time of
   `check` should not grow; give the before and after totals and the step's own time.
2. `git status --short` is empty after the run, and `.secrets.baseline` is byte-identical to the
   one committed by the CR.
3. Red case in a tracked file, never committed: change the pinned digest of
   `test/core/preview/commentStyles.test.ts` to one 64-character hex literal (edit not staged).
   `just check-secrets` and `just check` fail with
   `BLOCKING detect-secrets: test/core/preview/commentStyles.test.ts:<line>: Hex High Entropy String (not allowed)`
   (forward slashes on Windows), `check: FAILED (check-secrets)` and exit status 1. Restore the
   file with `git restore`; the step passes again. Paste both outputs.
4. Red case in an untracked file, never committed: write a new file under `test/` (not `git add`-ed)
   holding one 64-character hex literal built for the occasion; `just check-secrets` fails with the
   BLOCKING line naming that file. Delete it; the step passes again. Paste both outputs.
5. On a clean tree: 0 new findings, none under `vendor/` and none in `.secrets.baseline` (paste
   the step's summary line and the list of files in `out/reports/check/detect-secrets.json`). Same
   verdict as the `security` job: on the same commit, the detect-secrets summary line of
   `just check-secrets` and of `just security-scan` give the same counts (new 0, allowed, stale
   allowances 0: the stale `commentStyles.test.ts` entry is gone).
6. Section 4: `.secrets.baseline` holds no entry for the five test files nor for
   `commentStyles.test.ts` (paste the list of files it still names: the four audited ones); the
   five test files pass unchanged in their suites (`just unit`, `just release-tests` or the suite
   that runs them), and `just security-scan` passes on the committed tree.
7. Linux (D10): not proved by a run in this CR. The `security` CI job, on Linux, runs detect-secrets
   through the same `security_scan_summary.py` judgment; its green run on the PR is the Linux
   evidence for the shared judgment, not for the `check-secrets` recipe.
8. `test/build/test_security_scan_summary.py` and `test/build/test_check_runner.py` pass in
   `just release-tests`; the CI jobs `static` and `static-windows` pass and their logs show no
   `check-secrets` step (only CI's run proves that their setup still holds without
   `.venv/security`).
9. The CONTRIBUTING.md text, read at the head under test: names pinned digests and path strings,
   gives the run-time forms, cites both example files, forbids the baseline entry, says the
   remaining entries are audited and none is added; `just check-secrets` and `just security-scan`
   pass on it (the document holds no flagged literal).
10. `just requirements-lint`, `just requirements-update` (no diff after it), `just preflight`, and
    the PR's CI green (`security` included).

Host matrix (the verdict depends on the system through the path separator, the text encoding and
the command-line limit):

| Host | Run | Expected |
| --- | --- | --- |
| Windows, `just dev` | `just check`, red cases (tracked, untracked) | BLOCKING line with `/`, step fails |
| Linux, `just dev` | `just check-secrets` | not run in this CR (D10) |
| CI `static`, `static-windows` | `just ci-static [windows]` | `check-secrets` skipped, job green |
| CI `security` (Linux) | `just ci-security` | detect-secrets passes, no stale allowance |

## Questions for the Chief of Staff

None: the four questions of the first draft are answered in `02-answers.md` (D4 to D7), and the
critic's three points are decided (D8 to D10).
