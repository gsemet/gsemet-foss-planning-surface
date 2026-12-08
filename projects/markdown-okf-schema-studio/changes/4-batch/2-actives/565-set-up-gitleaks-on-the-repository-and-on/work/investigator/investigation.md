# CR-565 investigation

Read at `0577cefc` (= origin/main, the worktree's HEAD, clean). Answers of `02-answers.md` taken as
settled (Q1 (a) with the amendment, Q2 to Q6 as recommended). Paths are relative to the worktree.

## 1. Files and entry points

| File | What changes |
| --- | --- |
| `vendor/gitleaks/SOURCE.json` | `binaries` object: per system archive name, size, sha256 (spec 3.5; I did not re-read the values online) |
| `scripts/install_gitleaks.py` (new) | stdlib download, check, extract one member to `.venv/gitleaks/bin/` |
| `.gitleaks.toml` (new) | `[extend] useDefault`, the two token rules (a test compares them with `scripts/package-secret-rules.toml`), `[[allowlists]]` |
| `justfile` | `dev` (l.42), `dev-ci security` (l.53-67), `update` (l.125), `security-scan` (l.280-332), `ci-security` comment, `release-check` recipe (l.834), `release-tests` file list (l.270) |
| `scripts/security_scan_summary.py` | gitleaks check, allowances, stale, `main()` status options |
| `test/build/test_security_scan_summary.py`, new `test/build/test_gitleaks_pin.py` | tests of spec 6.2 to 6.4 |
| `test/build/test_workflows.py` | `test_the_security_job_runs_the_scan_alone_and_gates_the_checks` (l.515: uses list, `"with" not in steps[0]`, `timeout-minutes == 15`); `test_the_scan_groups_never_enter_the_main_environment` pins exactly 5 `uv run` in `security-scan` (l.486), each with a scan-environment prefix |
| `.github/workflows/ci.yml` job `security` (l.136-160) | LFS checkout + `git lfs pull`/`fsck`, `setup-node`, comment, timeout; same shape as job `static` (l.64-87) |
| `.vscodeignore` | add `.gitleaks.toml` (spec omits it; the file would ship in the VSIX) |
| `.agents/constitution.md` s.5, `.agents/guidelines/ci.guidelines.md` rule 4 | the one named exception |
| `AGENTS.md` (l.63-71, 84-85, 99), `CONTRIBUTING.md` (l.11-13, 17-18, "Security scan environments", "Vendored code", l.379), `docs/how-we-test.md` (l.40, 118; CI rule 16) | documentation |
| `scripts/package_secret_scan.py` | only the `SKIPPED_RULES` comment ("the gitleaks set-up item ... revisits the choice"): the choice is now made |
| `requirements/` | new SwRS (`okfreq new`, trust-security, derived from StRS-MDOKFSTUDIO-TRUST-014), markers, `tiers/log.md`. TRUST-093 behaviour is unchanged |

Unchanged: `scripts/package-extension.mjs`, `test/security/builtPackage.test.ts`, `release.yml`, `src/`.
Reusable: `scripts/unpack_vsix.py` (strips `extension/`, refuses a non-empty folder).

## 2. Smallest change

1. Pin + install script; `just dev`, `dev-ci security` and `update` call it.
2. `security-scan` gains: build (`{{ npm }} run package`), `unpack_vsix.py` into a fresh
   `out/security/vsix/`, then `gitleaks dir .` from inside `out/security/tree` and from inside the
   unpacked folder, two JSON reports, summary judges both.
3. `release-check` runs a small private target holding the VSIX half of step 2.
4. CI job, workflow tests, docs, rule amendment, SwRS.

## 3. Risks (the first three break the spec as written)

1. **Allowed findings vanish from gitleaks' report**, so "an allowance that no finding uses is stale"
   (spec 5.2, answer 4) cannot be judged from a run with `.gitleaks.toml`. Verified: `.secrets.baseline`
   allowed by `[[allowlists]]` gives report `[]`, exit 0. Proposal: scan once per scope with a
   rules-only config (env `GITLEAKS_CONFIG_TOML` = text of `scripts/package-secret-rules.toml` +
   `[extend]\nuseDefault = true`, the table appended last), and let the summary apply the
   `[[allowlists]]` of `.gitleaks.toml` (`targetRules` + `paths` only, any other key refused). One test
   with the real binary shows that `.gitleaks.toml` gives the same verdict. (Alternative: two runs.)
2. **The security job would fail in the package guard.** `just dev-ci security` creates
   `.venv/security` and `.venv/plugin-scanner` only; `npm run package` then runs
   `uv run --no-sync python ...` on the main `.venv`. Verified (uv 0.13.6): a `.venv` holding only a
   sub-folder gives "cannot be used because it is not a valid Python environment", exit 2. So the
   main environment must exist before the nested ones (for example `uv sync --no-default-groups`
   first in `dev-ci security`). Same trap for the install script. CI's uv version was not checked.
3. **gitleaks on the `.vsix` file is a false green**: `gitleaks dir x.vsix --max-archive-depth 2`
   "scanned ~0 bytes ... no leaks found" (verified). Scan the unpacked folder, and make the summary or
   the recipe fail when a scope holds no file.
4. Exit code 1 means both findings and some errors: pass `--exit-code 3` (or similar), so any other
   non-zero status is a failure.
5. Always pass the config explicitly (a `.gitleaks.toml` in the target is picked up on its own). Run
   from inside each target so allowance paths are relative (`.secrets.baseline`,
   `out/bundle/plantumlPreview.js`); `slashes()` them for Windows. Report paths of the VSIX scope have
   no `extension/` prefix (spec 5.3 says "as the VSIX holds them").
6. Silencers: `gitleaks:allow` comments and `.gitleaksignore` are honoured. `--ignore-gitleaks-allow`
   exists and keeps every allowance in the one reviewed file; recommended.
7. gitleaks' default global allowlist skips fonts, images, `node_modules/`, lock files and any path
   matching `gitleaks\.toml` (so `.gitleaks.toml` and `vendor/gitleaks/gitleaks.toml`). The Python
   guard still reads every VSIX entry; the new SwRS must not claim "every file".
8. Allowances at today's state: only `.secrets.baseline` (11 findings, committed files) and
   `out/bundle/plantumlPreview.js` (1 finding, line 18 in the bundle of the CR-558 worktree) under
   `generic-api-key`. **No `drawioPreview.js` finding**: that allowance would be stale. Re-check on
   the head's own build; the bundle probed was another branch's.
9. `just security-scan` now needs `node_modules` and builds from the working tree, while the other
   tools read `HEAD`: say so in its comment and output. `just preflight` gets longer by one package.
10. `security_scan_summary.py` is also covered by existing tests that call `main()` with the four
    `--*-status` options: new required options change every call there.
11. The CI job named `release-check` is not the `just release-check` target; only the latter changes.
12. `vendor/gitleaks/` is already excluded from detect-secrets and semgrep, so the new sha256 values
    trip neither. The install script must pass `.semgrep/` rules (no shell=True, no eval).

## 4. What is stale in the spec (written at 8d44f0bf)

- 3.2/3.3: `checks` now needs `static, static-windows, security, visual-scope, visual, visual-2,
  visual-3, visual-4, viewer-graph, report`; `tag-release` also needs `perf` (CI rule 14). The
  conclusion holds: a red `security` job stops the tag.
- 3.2: `static-windows` is slimmed (`just ci-static windows`: no `requirements-lint`, `audit`,
  `requirements-report`) but still runs `check`, so S4 and the new `release-tests` file run on Windows.
- 3.1: `security` job took 69 s on main 0577cefc (run 47771371770), not 73 s; job itself unchanged
  (timeout 15, no Node, no LFS). That run's `checks` is red from `integration (1)`, unrelated.
- 3.4: plantuml finding is at line 18, not 352; no drawio finding (risk 8).
- 4: the "set-up item" citation is in `scripts/package_secret_scan.py`, not in `CONTRIBUTING.md`.
  `docs/how-we-test.md` and `.vscodeignore` are missing from the list.
- 4: workflow tests are now split (`test_workflows.py`, `test_ci_parts.py`, `test_perf_workflows.py`,
  `test_ci_concurrency.py`); only `test_workflows.py` pins the `security` job.
- 5.1: the `release-tests` list has grown; add the new test file to it.

## 5. Open PRs of the batch on the same files

| PR | Shared files | Where | Conflict risk |
| --- | --- | --- | --- |
| 633 (draft) | `justfile`, `ci.yml`, `ci.guidelines.md`, `CONTRIBUTING.md`, `docs/how-we-test.md`, `requirements/tiers/log.md` | stress only: `ci-stress` recipe, stress input and job comment, rules 11/12, CONTRIBUTING near l.702, how-we-test l.56 and l.197 | low: different hunks (not rule 4, not `security`) |
| 637 | `CONTRIBUTING.md` | near l.444 | low |
| 638 (draft) | `requirements/tiers/log.md` | log entry | none (`merge=union`); read the log after rebase |
| 639 (draft) | none | | none |

None adds a trust-security SwRS (their file lists); `just requirements-ids-check` covers ids.

## 6. Questions only the user can answer

None. The owner reviews the amendment's wording in the PR (answer 1: put it up front).

## 7. Evidence plan

Kind: `build`/`ci`, nothing visual; no screenshot, no CHANGELOG line.

| Shows | Before | After |
| --- | --- | --- |
| scan covers gitleaks | `just security-scan` output with three tool lines | same command with the gitleaks lines for both scopes, verdict with the head SHA (Windows, pasted) |
| install | no `.venv/gitleaks` | `just dev` output, then a second run that downloads nothing |
| planted key in a bundle fails | the committed-files scan cannot see a build output | test with a key built at run time: `gcp-api-key`, redacted, exit 1 |
| refusals | none | pytest: size, sha256, missing member, path escape: exit 2, nothing written; stale allowance fails |
| CI cost | `security` 69 s (run 47771371770) | duration of the PR's `security` job; `timeout-minutes` about twice it |
| requirements | | `just requirements-lint`, `requirements-update`, scenario markers |
| gate | | `just preflight` |

Cannot be shown locally: the Linux download, LFS checkout and build inside the `security` job (first CI
run only); a tag actually stopped by a finding (follows from `checks` needing `security`); macOS and
Linux arm64 archives (pinned, never run).

## Checks run for this note

gitleaks 8.30.1 (scoop) `dir` on the worktree, on `batch-12-CR-558/out/bundle` and its VSIX; the
allowlist and uv probes of risks 1 and 2 (probe folder removed); `gh pr list`/`diff`, `gh run view`.
No project test, build or `just` target was run.
