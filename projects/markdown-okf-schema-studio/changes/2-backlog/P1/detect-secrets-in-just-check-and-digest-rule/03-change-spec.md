# Run detect-secrets in just check and document pinned digests

## Sources

- `intake/request.md` (batch-15 retro, kept point).
- The batch-15 retro line in `changes/5-archives/batches/batch-15.md` of the planning surface: "add
  the step to `just check` and name digests next to the canaries in 'Fake secrets in tests' of
  CONTRIBUTING.md, so a Driver never proposes the forbidden baseline allowance".
- This CR has no `01-intent.md` and no `02-answers.md`: the decisions below are those of the two
  sources above; every point they leave open is a question at the end, not a decision.

## Goal

A test that pins a hex digest (the SHA-256 of a generated document or stylesheet) turned the
`security` job red after the push in four CRs of batch-15 (CR-614, CR-638, CR-629, CR-642), each
time costing a coder round. `just check` runs no detect-secrets, so the finding showed only in CI,
and "Fake secrets in tests" in CONTRIBUTING.md names only canaries, so two of the four fixes added
or moved a `.secrets.baseline` allowance (commits `918cf0fd`, `6d04b434`) where the other two built
the digest at run time (`3ccd87fc`, `8cbd4286`).

After this change:

1. `just check` fails, before any commit or push, on a detect-secrets finding that
   `.secrets.baseline` does not allow, with the same `BLOCKING detect-secrets: <file>:<line>: <type>
   (not allowed)` line that the `security` job prints.
2. "Fake secrets in tests" of CONTRIBUTING.md names pinned digests and gives the one accepted way
   to write them: built at run time from pieces, never a `.secrets.baseline` entry.

## Decisions

- D1 (request, retro): `just check` gets a detect-secrets step, so the finding shows locally before
  the push.
- D2 (request, retro): "Fake secrets in tests" names pinned digests next to the canaries, with the
  accepted way to write them.
- D3 (retro: "the forbidden baseline allowance"): for a pinned digest, the accepted way is the
  run-time form; adding or moving a `.secrets.baseline` entry for it is not accepted, as for a canary.

## What changes

### 1. A detect-secrets step in `just check` (`justfile`)

- A new target, `check-secrets` (name open to the coder if a better one fits the `check-*`
  family), runs detect-secrets from the `.venv/security` environment (the one `just security-scan`
  uses; `just dev` fills it through `_security-envs`) on the files of the working tree, with the
  plugins and filters of the committed `.secrets.baseline`, and judges the result against that
  baseline exactly as `just security-scan` does.
- The committed `.secrets.baseline` is never rewritten: `detect-secrets scan --baseline <file>`
  rewrites the file it is given, so the step copies `.secrets.baseline` under
  `out/reports/check/` (for example `out/reports/check/detect-secrets-allowed.json` and
  `out/reports/check/detect-secrets.json`) and scans with the copy. `git status` is clean after the
  step.
- The step leaves `.secrets.baseline` itself out of the scan (`--exclude-files` on its path).
  Measured while writing this specification: a scan from the repository root with a copy of the
  baseline elsewhere reports 36 findings in `.secrets.baseline` (its own hashed secrets, `Hex High
  Entropy String` and `Secret Keyword`); in the export of `security-scan` the file is the
  `--baseline` argument and is skipped.
- Like `security-scan`, it sets `PYTHONUTF8=1` and passes `--no-verify`.
- When `.venv/security` has no detect-secrets, the step fails with a line in the form of
  `security-scan`'s: `check-secrets: detect-secrets is missing from .venv/security; run 'just dev'`.
- The judgment is the one of `scripts/security_scan_summary.py`, not a copy: a new mode of that
  script (beside `--vsix-only`, for example `--detect-secrets-only` with the report folder as an
  option) runs `detect_secrets()` on the step's two reports and prints the same summary line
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
  them (`slashes()`); the step must give the same verdict on Windows and Linux.

### 2. `scripts/security_scan_summary.py` and its tests

- The new mode above; the module docstring names it as it names `--vsix-only`. `security-scan`'s
  own call is unchanged.
- `test/build/test_security_scan_summary.py` gets the cases of the new mode on written reports:
  no finding (passed), a finding not in the baseline (BLOCKING, exit 1), a finding allowed with
  `"is_secret": false` (passed), an allowance no finding uses (reported, exit 0), a missing report
  and a non-zero detect-secrets status (FAILURE). Any fake value in these tests follows "Fake
  secrets in tests" (built at run time).

### 3. `test/build/test_check_runner.py`

- `STEPS_OF_CHECK` gets the new step, so the test that reads the `check` recipe holds it.

### 4. The CI static jobs

- `just ci-static` and `just ci-static windows` run `just check`; their machines are set up by
  `just dev-ci`, which does not fill `.venv/security` (only `just dev-ci security` does). How the
  static jobs treat the new step is question Q1; the specification does not decide it. Whatever the
  answer, `.github/workflows/ci.yml` keeps its two targets per job (ci.guidelines.md, rules 1 and 4)
  and `just preflight` runs the step through `just check`.

### 5. CONTRIBUTING.md

- "Fake secrets in tests" names pinned digests next to the canaries: a test that pins a hex digest
  (the SHA-256 of a generated document, a stylesheet, a reference file) holds a literal that
  detect-secrets flags as `Hex High Entropy String`. The accepted way: build it at run time from
  pieces of at most 8 characters joined (`[...].join("")` in TypeScript, `"".join([...])` in Python),
  with a one-line comment saying why, as `test/core/preview/commentStyles.test.ts` does (cite it as
  the example; the text gives the form in words or with a value that is not a real digest, never a
  64-character hex literal, since documentation is scanned too). No `.secrets.baseline` entry is
  added or moved for a digest, and no `pragma: allowlist secret` comment; when a pinned digest
  changes, its pieces change.
- The paragraph "To prove it" says that `just check` (its new step) shows a detect-secrets finding
  in the working tree before the commit, and that `just security-scan` stays the proof on the
  committed tree (detect-secrets, semgrep, plugin-scanner, gitleaks).
- "Checks" (the paragraph on what `just check` runs) names the new step.

### 6. Other documents that list what `just check` runs

- `AGENTS.md`, "Main targets", the `just check` line: add the detect-secrets step.
- `docs/how-we-test.md`, the security level: today it says "`just check` runs `just security` but
  neither `just audit` nor the scan"; it says that `just check` runs detect-secrets on the working
  tree, and that the full scan stays `just security-scan`.

### 7. Requirements (okfreq)

- The step is a new behaviour of the repository check. Per `requirements/guidelines/project.guidelines.md`
  ("During a change"), it gets an SwRS in the `delivery` scope, derived from
  `StRS-MDOKFSTUDIO-TRUST-006` like `SwRS-MDOKFSTUDIO-DELIV-032/033/034` (a new SwRS, since no SwRS
  covers detect-secrets today), with a nominal scenario (no finding: passes), a refusal (a finding
  the baseline does not allow: the BLOCKING line, `just check` fails) and the allowed and stale
  cases; `@implements_req` at the recipe or the new mode of the summary script,
  `@tests_req` at each test of section 2; `just requirements-update` and a dated entry in
  `requirements/tiers/log.md`; `just requirements-ids-check` passes.

## Out of scope

- The `security` job and `just security-scan` (their scan, their export of the committed tree,
  their verdict): unchanged.
- semgrep, plugin-scanner and gitleaks in `just check`.
- A pre-commit or pre-push hook.
- The digest allowances already in `.secrets.baseline` (`test/build/perf547ThreadIndex.test.ts`,
  `perfCampaign.test.ts`, `perfComplexDocument.test.ts`, `test/site/poGallery.test.ts`,
  `test/site/reviewIndexText.test.ts`, the stale one of `test/core/preview/commentStyles.test.ts`):
  unless Q3 brings them in.
- High-entropy literals other than digests (the Base64 path strings of CR-642): unless Q4 brings
  them in.

## Evidence

All at the head under test, in the CR's worktree, after `just dev`.

1. `just check` passes on Windows (the owner's machine) with the new step listed as `check:
   check-secrets passed (<s> s)`; the summary shows its time. Measured while writing: a scan of the
   tracked files with the baseline's settings takes about 29 s on Windows, under `release-tests`,
   so the total time of `check` should not grow; give the before and after totals.
2. `git status --short` is empty after the run, and `.secrets.baseline` is byte-identical to the
   committed one.
3. Red case, never committed: in the worktree, change the pinned digest of
   `test/core/preview/commentStyles.test.ts` to one 64-character hex literal (tracked file, edit
   not staged). `just check-secrets` and `just check` fail with
   `BLOCKING detect-secrets: test/core/preview/commentStyles.test.ts:<line>: Hex High Entropy String (not allowed)`
   (forward slashes on Windows), `check: FAILED (check-secrets)` and exit status 1. Restore the
   file with `git restore`; the step passes again. Paste both outputs in the evidence.
4. Same verdict as the `security` job: on the same commit with a clean tree, the detect-secrets
   summary line of `just check-secrets` and of `just security-scan` give the same counts (new,
   allowed, stale allowances). Today's tree has one stale allowance
   (`test/core/preview/commentStyles.test.ts`), which both report without failing.
5. The step on Linux: either in CI (the `static` job, if Q1 keeps it there) or a local Linux run;
   the same red case of item 3 gives the same BLOCKING line. Only CI's first run proves the static
   jobs' machine setup (Q1).
6. `test/build/test_security_scan_summary.py` and `test/build/test_check_runner.py` pass in
   `just release-tests`.
7. The CONTRIBUTING.md text, read at the head under test: names pinned digests, gives the run-time
   form, cites `test/core/preview/commentStyles.test.ts`, forbids the baseline entry; `just
   check-secrets` and `just security-scan` pass on it (the document holds no flagged literal).
8. `just requirements-lint`, `just requirements-update` (no diff after it), `just preflight`, and
   the PR's CI green (`security` included).

Host matrix (the verdict depends on the system only through the path separator and the text
encoding):

| Host | Run | Expected |
| --- | --- | --- |
| Windows, `just dev` | `just check`, red case | BLOCKING line with `/`, step fails |
| Linux, `just dev` or CI | `just check`, red case | same line, step fails |
| CI `static`, `static-windows` | `just ci-static [windows]` | per Q1 |

## Questions for the Chief of Staff

- Q1. The static CI jobs: `just dev-ci` does not fill `.venv/security`, so the step as written would
  fail there. Either (a) `just ci-static` and `just ci-static windows` leave it out with
  `STUDIO_STEPS_SKIP="check-secrets"` (as the Windows scope leaves `requirements-lint` out), since
  the `security` job already runs detect-secrets on every pull request; or (b) `just dev-ci` also
  fills `.venv/security` and both static jobs run the step (a second detect-secrets run per PR, and
  a setup change, ci.guidelines.md rule 4). (a) keeps CI as it is; which one?
- Q2. Which files: `detect-secrets scan` with no path reads `git ls-files`, so the step sees edits
  to tracked files and new files once staged (`git add`), but not a new untracked test file. Keep
  that (and say "stage a new file first" in CONTRIBUTING.md), or also scan untracked, not-ignored
  files (`git ls-files --others --exclude-standard`)?
- Q3. The digest allowances already in `.secrets.baseline` (10 entries in five test files, plus the
  stale one of `commentStyles.test.ts`; the entries of `guidelines.lock.json` and
  `scripts/copilot-plugin-publish.mjs` are not test digests): rewrite them to the run-time form and
  remove the entries in this CR, or leave them (out of scope, a follow-up CR)?
- Q4. CR-642's finding was not a digest but `Base64 High Entropy String` on path strings in
  `test/site/siteLayout.browser.test.ts`, fixed by building them with `[...].join("/")`. Should
  "Fake secrets in tests" name that case too, or digests only as the request says?
