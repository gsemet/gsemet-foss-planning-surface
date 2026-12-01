# Fix the HOL scan findings and add a security scan job

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/556

Short name: `sec-scan-ci`. Repository: `gsemet/markdown-okf-schema-studio`, written against `main`
011f0f5e. The project's rules rank above this specification: `AGENTS.md`, `.agents/constitution.md`,
`.agents/guidelines/ci.guidelines.md` (cited below as "CI rule N"), the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"). When this text and a rule conflict, the rule wins and the conflict is reported.

## 1. Goal

The HOL registry (https://hol.org/registry/plugins/gsemet%2Fmarkdown-okf-schema-studio#trust)
grades the plugin "Caution": two high findings that are false positives, missing `SECURITY.md`,
Dependabot and `.codexignore`, incomplete Codex interface metadata, and "Continuous scanner CI not
detected" (the scan as read on 2026-12-01 is in [intake/hol-scan.md](intake/hol-scan.md)). The owner
wants (02-answers.md):

1. Every finding of that scan fixed, the two false positives included, without weakening a test
   (sec-scan-ci-Q1).
2. A CI scan with generic offline tools, pinned, also runnable locally through `just`: gitleaks
   (secrets), semgrep (dynamic execution and similar rules), a manifest validation, Dependabot; HOL's
   own scanner only if it installs and runs as an offline CLI (sec-scan-ci-Q2).
3. The scan fails on a high or critical finding and reports the rest, the rule of `just audit`
   (sec-scan-ci-Q3).

## 2. Out of scope

- The agentic security review at the end of the development loop (sec-scan-ci-Q4): a separate
  request in chantier, not this repository.
- Repository settings only the owner can change: enabling GitHub private vulnerability reporting
  and Dependabot security updates (named as owner actions in the PR body, section 6).
- Moving `just audit` or `just security` out of `ci-static`: they stay where they are.
- Re-scanning on the HOL registry: the registry rescans on its own schedule; the new grade is not
  part of the proof (section 8, "What cannot be proved before the merge").

## 3. What the scanner reads (facts found while writing this specification)

HOL's scanner is published on PyPI as `plugin-scanner` (Apache-2.0; the old name
`codex-plugin-scanner` is now a 2.0.x compatibility alias; HOL ran 3.24.2, the latest on 2026-12-01 is
3.61.0). Its console script is `plugin-scanner`; `plugin-scanner scan . --fail-on-severity high` and
`--format sarif|json --output <file>` exist; network use is opt-in (`verify --online`,
`submit --online`); Cisco analysers are an optional extra. Read in the wheels of 3.24.2 and 3.61.0
(not run):

- The interface checks (`PLUGIN_JSON_INTERFACE_*`) read only `.codex-plugin/plugin.json`
  (`checks/manifest.py`, `load_manifest`). Neither `plugin.json` (Agent Plugins 1.0.0) nor
  `.claude-plugin/plugin.json` is read for them. The repository has no `.codex-plugin/plugin.json`;
  the one `interface` object it has is `{"displayName": ...}` in the Codex marketplace
  `.agents/plugins/marketplace.json`, which matches the registry's list (every field but
  `displayName` missing). Expected fields: `displayName`, `shortDescription`, `longDescription`,
  `developerName`, `category`, `capabilities` (non-empty list of strings), `websiteURL`,
  `privacyPolicyURL`, `termsOfServiceURL` (each `https://`), `composerIcon`, `logo`, `screenshots`
  (relative paths of files in the repository); `defaultPrompt` and `brandColor` are optional.
- `HARDCODED_SECRET` matches `token\s*[=:]\s*["']([^\s"']{8,})` (case-insensitive):
  `const ownerToken = "owner-token";` at line 55 of
  `.agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs`.
- `DANGEROUS_DYNAMIC_EXECUTION` matches `\beval\s*\(` or `new\s+Function\s*\(`: `page.$$eval(` at
  line 191 of `.agents/skills/markdown-studio-exploratory-qa-claude/scripts/qa.mjs` (`$` is not a
  word character, so `\b` holds before `eval`).
- `DEPENDABOT_MISSING` wants `.github/dependabot.yml` with a `github-actions` entry (otherwise
  `DEPENDABOT_GITHUB_ACTIONS_MISSING`); `CODEXIGNORE_MISSING` wants `.codexignore` at the root.
- The scanner skips `node_modules`, `.git`, `.venv`, `dist`, `coverage`, `__pycache__`, but not
  `out/`.
- "Continuous scanner CI not detected" is computed by the registry, not by the package: its rule is
  not known.

gitleaks 8.30.1 (the version on this machine, from winget; latest release on 2026-12-01) on `main`
011f0f5e: `gitleaks git` (the whole history) finds no leak; `gitleaks dir .` finds 3, all in untracked
generated files (`.venv/.../playwright/...`, `out/bundle/plantumlPreview.js`). semgrep 1.187.0 (PyPI,
LGPL-2.1-or-later) ships `win_amd64` and `manylinux_2_34_x86_64` wheels.

## 4. What changes

### 4.1 The scanner check (first step, before any other change)

The Driver installs the pinned `plugin-scanner` (section 4.5) and runs, on `main` before any change,
`plugin-scanner scan <export> --format json` where `<export>` is the committed tree (section 4.6),
twice: once normally, once with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` set to
`http://127.0.0.1:9` and `NO_PROXY` empty. It is an offline CLI when:

- it installs from the lock file (it resolves with the project's other groups, or in its own group
  declared in `[tool.uv] conflicts`), on Windows and Linux;
- both runs exit the same way and give the same findings, with no network error in the output;
- `scan` sends nothing (no `submit`, no `--online`, no Cisco extra).

The Driver writes the result in the PR body (Test plan): the version, the two runs, and the list of
findings of the baseline against [intake/hol-scan.md](intake/hol-scan.md).

- **Offline:** it is the third tool of the scan (section 4.6), with `--fail-on-severity high`.
- **Not offline, or not installable:** it is left out of the scan and of the lock file. The Driver runs
  it once by hand at the head of the branch (`uvx --from plugin-scanner==<version> plugin-scanner
  scan ...`) to show that the HOL findings are gone, puts that output in the PR body, and the PR body
  says the job holds gitleaks, semgrep and the manifest validation only, and that the registry's
  "Continuous scanner CI" signal may stay. No other tool replaces it.
- If the baseline reports the interface findings on another file than `.codex-plugin/plugin.json`,
  the Driver stops and reports to the steering session before choosing a manifest (section 4.2).

### 4.2 The findings of the HOL scan

1. **`SECURITY.md`** (new, root): supported versions (the latest release on the VS Code Marketplace
   and Open VSX), how to report a vulnerability privately (section 9, sec-scan-ci-Q5), what to
   expect after a report, and what is in scope (the extension, the writing skill and its plugin
   manifests). English, plain, no internal ids.
2. **`.github/dependabot.yml`** (new), version 2, three entries, weekly:
   - `npm` at `/` (`package-lock.json`); commit messages prefixed `build` without a scope
     (`.agents/guidelines/git-commit-allowed-scopes.md`: no scope for `build` or `ci`; so no
     `include: scope`);
   - `uv` at `/` (`uv.lock`), prefix `build`;
   - `github-actions` at `/`, prefix `ci`.
   Minor and patch updates grouped per ecosystem; an open pull request limit of 5 per ecosystem.
   The actions stay pinned to a commit SHA with the tag in a comment
   (`test/build/test_workflows.py`, `test_actions_are_pinned_to_a_commit_sha_with_the_tag_in_a_comment`
   must still pass on Dependabot's pull requests: Dependabot keeps that form).
3. **`.codexignore`** (new, root), `.gitignore` syntax: `node_modules/`, `out/`, `.venv/`, `.cache/`,
   `.artifacts/`, `.pytest_cache/`, `__pycache__/`, `*.vsix`, `.env`, `.env.*`, `*.pem`, `*.key`,
   and the local state folders the repository's `.gitignore` already names.
4. **`.codex-plugin/plugin.json`** (new): the Codex plugin manifest, the only file the scanner reads
   for interface fields. `name` `markdown-okf-schema-studio`, `version` equal to `package.json`,
   `description`, `author`, `homepage`, `repository`, `license` and `keywords` as in
   `.claude-plugin/plugin.json`, no `skills` key (the root `skills/` default applies, as for the other
   manifests), and an `interface` object with every field of section 3: `displayName`
   "Markdown OKF-Schema Studio"; `shortDescription` and `longDescription` from the existing
   descriptions; `developerName` "Gaetan Semet"; `category` "Productivity" (the value of the Codex
   marketplace entry); `capabilities` naming what the skill does (for example `["skills"]`, the
   Driver checks the values the Codex plugin reference allows); `websiteURL` the repository URL;
   `privacyPolicyURL` and `termsOfServiceURL` per section 9 (sec-scan-ci-Q6); `logo` and
   `composerIcon` `images/logo.png`; `screenshots` two or three existing files of `images/readme/`.
   Nothing is added to `plugin.json`: its pinned Agent Plugins 1.0.0 schema rejects unknown keys
   (`test_agent_plugins_schema_rejects_unknown_keys`, SwRS-MDOKFSTUDIO-CORE-074 S2). Nothing is added
   to `.claude-plugin/plugin.json` either.
   - `scripts/version.py`: `PLUGIN_MANIFESTS` gains `.codex-plugin/plugin.json`, so the version commit
     writes six files (SwRS-MDOKFSTUDIO-CORE-075).
   - `.vscodeignore`: adds `.codex-plugin/**`, `.codexignore`, and the scan's own configuration
     files (section 4.6), so the VSIX ships none of them.
5. **The two false positives**, reworded so a static scanner no longer matches them, the tests unchanged
   in effect:
   - `vscode-ui.test.mjs`: the literal moves out of a `...token = "..."` assignment, for example a
     module constant `const FIXTURE_OWNER = "fixture-owner";` and `const ownerToken = FIXTURE_OWNER;`
     at line 55. The file, the session and the assertions keep comparing the same value; no
     assertion changes. Proof: `node --test
     .agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs` passes before and after
     with the same number of tests.
   - `qa.mjs` `notifications()`: `page.$$eval(selector, fn)` becomes
     `page.locator(selector).evaluateAll(fn)` (same Playwright result: the function receives every
     matched element, an empty array when none match). No other `$$eval`, `$eval` or `eval(` is
     left in `.agents/`, `scripts/`, `src/`, `test/` and `skills/` (the Driver greps; any other match
     is reported and treated the same way, or justified in the PR body).

### 4.3 The manifest validation

The project's manifest validation is `test/build/test_plugin_manifests.py` (run by
`just release-tests`, in `just check`, in `ci-static`). It is extended, not duplicated:

- `VERSIONED` gains `.codex-plugin/plugin.json`.
- A new test checks the Codex manifest as it ships, read from the repository at the head under
  test: the plugin name, no `skills` key, every interface field of section 3 present and non-empty,
  the three URLs start with `https://`, every asset and screenshot path is relative, stays inside the
  repository and names a tracked file.
- `test_hosts_share_one_names_and_one_skill_tree` covers `.codex-plugin/plugin.json` in its "no
  `skills` key" loop; `test_vsix_does_not_ship_the_plugin_manifests` checks `.codex-plugin/**`.
- The refusals are tested on a copy of the shipped manifest with one field removed or one path made
  absolute or outside the repository (a prepared text, for refusals only, paired with the test of
  the shipped file above).

### 4.4 The scan targets (justfile)

- `just security-scan`: runs the tools of section 4.6 on the repository, writes their reports under
  `out/reports/security/`, prints one summary line per tool (counts per severity), and exits non-zero
  when a blocking finding exists (section 4.7). It runs locally on Windows (Git for Windows `bash`, as
  every recipe) and on Linux, with the same result (CI rule 2).
- `just ci-security`: runs `just security-scan` and ends with `ci-security: passed` or
  `ci-security: FAILED` (CI rule 8), like `ci-static`.
- `just dev` installs the scan tools too (the security dependency group in its `uv sync`, and the
  pinned gitleaks); `just dev-ci security`, a new stage, installs only what `ci-security` uses: the
  security group and the pinned gitleaks, no `npm ci` (CI rule 4: a job sets up only what its target
  uses). `uv sync` is exact: every `uv sync` of `dev` and `dev-ci` that must keep the scan tools names
  the security group, or the next sync removes them.
- `just preflight` runs `just ci-security` right after `just ci-static`, before the Windows early exit,
  so it runs on Windows too (CI rule 7). `test_preflight_skips_only_the_stages_that_need_linux_or_macos_on_windows`
  is updated for it.
- `AGENTS.md` ("Main targets", the CI jobs line) and CONTRIBUTING.md name `just security-scan` and the
  `security` job.

### 4.5 Tools and pins

- **semgrep**: PyPI, exact version in a new dependency group of `pyproject.toml` (for example
  `security = ["semgrep==1.187.0"]`, the latest at implementation time), locked in `uv.lock`
  (constitution, section 5). Run with `--metrics=off`, the repository's own rules only (no registry
  `p/...` config, no login), `SEMGREP_ENABLE_VERSION_CHECK=0`.
- **plugin-scanner**: same group, exact version, if section 4.1 says offline. If it conflicts with
  semgrep's dependencies, two groups declared in `[tool.uv] conflicts`, each synced by `dev` and
  `dev-ci security`.
- **gitleaks**: not on PyPI or npm. The version is pinned in the justfile (8.30.1 or the latest at
  implementation time) with the SHA-256 of each official release archive it uses (`linux_x64`,
  `windows_x64`, `darwin_arm64`, `darwin_x64`), taken from the release's `checksums.txt`. A recipe
  downloads the archive from `https://github.com/gitleaks/gitleaks/releases/download/v<ver>/` into
  `.cache/tools/gitleaks-<ver>/` (already ignored by `/.cache/`), checks the SHA-256 and refuses on a
  mismatch, and the scan always runs that copy, never a `gitleaks` found on `PATH` (this machine has
  one from winget: local and CI must run the same binary). This is a tool of the toolchain, like
  `just`, `uv` and `plantuml`; whether the constitution's section 5 allows it is open question
  sec-scan-ci-Q7.

### 4.6 What the scan runs

1. **gitleaks**, `gitleaks git` on the repository's history (every commit reachable from `HEAD`),
   `--redact`, JSON and SARIF reports. The repository's `.gitleaks.toml` extends the default rules;
   any allowance is one finding by its fingerprint (`.gitleaksignore`) with a comment saying why,
   never a path pattern over source or tests. On `main` 011f0f5e nothing needs one (section 3).
2. **semgrep**, `semgrep scan --config .semgrep/` on the committed tree, JSON and SARIF reports. The
   rules live in `.semgrep/*.yml`, written for this repository, each with a severity:
   - `ERROR` (blocking): `eval(...)` and `new Function(...)` in JavaScript and TypeScript;
     `setTimeout` or `setInterval` with a string; `child_process` `exec`/`execSync` with a non-literal
     command; Python `eval`/`exec`, `subprocess` with `shell=True` and a non-literal command,
     `yaml.load` without a safe loader; a shell `curl ... | sh` or `wget ... | sh`.
   - `WARNING` or `INFO` (reported): rules the Driver adds where the baseline shows they add signal
     (for example `innerHTML` writes in `src/page`), only if they do not flood the report.
   An AST rule does not match `page.$$eval` or `locator.evaluateAll`. A justified exception is a
   `// nosemgrep: <rule-id> <reason>` comment on the line.
3. **plugin-scanner** (if offline), `plugin-scanner scan <export> --fail-on-severity high`, JSON and
   SARIF reports.

The committed tree: semgrep and plugin-scanner read an export of the tracked files of `HEAD`
(`git archive HEAD` extracted under `out/security/tree/`, removed and rebuilt at each run), so a local
run does not see `out/`, `.venv/`, `node_modules/` or uncommitted files and gives the CI's result
(CI rule 2); the HOL registry also reads a clone. The summary line says the commit scanned. LFS files
are pointers in the export; the scanner only checks that asset files exist.

### 4.7 Blocking rule (sec-scan-ci-Q3)

High and critical block; the rest is reported, as `just audit` (`--audit-level=high`) does:

| Tool | Blocks | Reported only |
| --- | --- | --- |
| gitleaks | every finding (a leaked secret is high by nature) | none |
| semgrep | `ERROR` | `WARNING`, `INFO` |
| plugin-scanner | `high`, `critical` | `medium`, `low`, `info` |

A small script (`scripts/security_scan_summary.py`, run with `uv run --no-sync`) reads the JSON
reports, prints one line per tool with its counts per severity and the blocking findings (file, line,
rule), and returns the verdict; it has unit tests in `test/build/` that feed it prepared reports
(a blocking finding, only reported findings, an empty report, a missing report = failure). Every tool
runs even when an earlier one failed, so one run reports all (as `ci-visual` does).

### 4.8 The CI job

The guideline settles the shape: the workflow only provides a machine and calls `just dev-ci <stage>`
then one `just ci-<name>` (CI rules 1 and 3), the job installs only what its target uses (rule 4),
jobs are independent (rule 5), the aggregate `checks` needs every gating job (rule 6), preflight runs
the same targets (rule 7). Both placements satisfy rules 1, 3, 7; rule 4 decides: inside `static`, the
plain `just dev-ci` that `static`, `static-windows`, `integration`, `acceptance`, `stress`,
`report` and the probe jobs all call would install semgrep and gitleaks for jobs that never use them,
or `static` and `static-windows` would need a stage of their own. A separate job installs only the
scan tools and needs neither Node.js nor `npm ci`. It is also a job the issue asks for ("in a GitHub
job") and that a reader of the workflow sees. So: a new job, `security`, in
`.github/workflows/ci.yml`:

- `runs-on: ubuntu-latest`; `permissions: contents: read`; `timeout-minutes: 10` (setup about 2
  minutes, scans under 2 on this machine: about twice the healthy duration, CI rule 11; the first CI
  run's duration is checked against it, section 8).
- Steps: `actions/checkout` pinned to the SHA the other jobs use, `fetch-depth: 0` (gitleaks reads
  the history), no LFS; `astral-sh/setup-uv` and `extractions/setup-just` as in `static`; no
  `setup-node`; `actions/cache` (pinned SHA, tag in a comment) of `.cache/tools`, keyed on the
  gitleaks version; `just dev-ci security`; `just ci-security`; an `if: always()` upload of
  `out/reports/security/` as `reports-security-attempt-${{ github.run_attempt }}`.
- Runs on every pull request and every push to `main` (it is a static check, not a heavy one).
- `checks.needs` gains `security`.
- `docs/how-we-test.md` (CI rule 16): the Security row of the table names `just ci-security` and the
  job `security`; its sections and diagram (`images/how-we-test/test-levels.svg` if it draws the jobs)
  name the job; `test/site/howWeTest.test.ts` passes.
- `test/build/test_workflows.py`: a test that the `security` job calls exactly `just dev-ci security`
  and `just ci-security`, has its timeout and read-only permissions, uploads its reports under an
  attempt-suffixed name, and that `checks` needs it; the existing pin, permission and preflight
  tests pass.

**The environment of the job, and what it lacks that a local machine has:** a fresh Ubuntu 24.04
runner (glibc 2.39, above semgrep's `manylinux_2_34`); Python 3.12 from `.python-version`, fetched by
uv; no `.venv`, no `node_modules`, no `out/` (no build runs); no `gitleaks` on `PATH`; no semgrep
login or token, no secret of any kind (the scan needs none); network only for the setup (PyPI through
the uv cache, the gitleaks archive from GitHub releases unless cached); the scans themselves make no
network call. A pull request's checkout is GitHub's merge commit, so gitleaks reads `main`'s history
plus the branch.

## 5. Requirements (okfreq)

Touched:

- **SwRS-MDOKFSTUDIO-CORE-074** (the writing skill packaged as an installable agent plugin): the
  normative text and S1 add the Codex plugin manifest `.codex-plugin/plugin.json` (named, no skill
  redirect, interface fields complete, URLs `https://`, assets inside the repository); S2 gains the
  refusal rows (an interface field missing, an asset path absolute, outside the repository or naming
  no file; `.vscodeignore` not excluding `.codex-plugin/**`). Tests: `test/build/test_plugin_manifests.py`
  (its `@tests_req SwRS-MDOKFSTUDIO-CORE-074#S1` header already exists; the S2 tests carry
  `#S2`).
- **SwRS-MDOKFSTUDIO-CORE-075** (one version in every manifest): S1 names `.codex-plugin/plugin.json`
  among the files and says six files, not five; the drift row covers it. Tests:
  `test/build/test_plugin_manifests.py` (`VERSIONED`) and `test/build/test_release.py` (the version
  commit holds the six files).

Not touched, and why:

- The scan job, `just security-scan`, the semgrep rules, the gitleaks setup, Dependabot,
  `SECURITY.md` and `.codexignore` describe how the repository is checked, not what the extension
  or its packaging does; the same kind of check, `just audit` and `check-no-merge-commits`, has no
  SwRS either. The two reworded lines are in skill scripts under `.agents/` that carry no marker and
  produce no shipped behaviour.

After the change: `just requirements-update`, its generated files committed, a dated entry in
`requirements/tiers/log.md`, and `okfreq validate --check-links --project-root .` with CI's okfreq
before the PR opens. The PR body's Tests section lists CORE-074 and CORE-075 with their files.

## 6. Commits and the pull request

- Commit types per `.agents/guidelines/git-commit-message.guidelines.md`: `ci:` for the workflow and
  the `ci-*`/`dev-ci` targets, `build:` for the scan targets, pins and `dependabot.yml`, `docs:` for
  `SECURITY.md`, `test:` for the two reworded scripts and the new tests; the Codex manifest with its
  SwRS change in one commit (the Driver picks its type by the guideline). No scope on `build` or `ci`.
- No `feat` or `fix` is expected, so no `CHANGELOG.md` line; if a commit is one, its line follows
  `.agents/guidelines/pull-request.guidelines.md` ("CHANGELOG line", with `issue #556`).
- The PR follows `.github/PULL_REQUEST_TEMPLATE.md`; its Summary ends with `Fixes #556`
  (pull-request guidelines, "GitHub issues"). The body lists, under "Autonomous decisions", the
  choices this specification leaves to the Driver (semgrep rule set, screenshots chosen, capabilities
  values), and under owner actions: enable private vulnerability reporting (if sec-scan-ci-Q5 keeps
  it) and Dependabot security updates in the repository settings, and add `security` to branch
  protection only if the owner protects jobs by name (the `checks` aggregate already covers it).

## 7. Order of work

1. `just dev` in the worktree; the scanner check (4.1) and the baselines of the three tools on `main`,
   recorded.
2. The findings (4.2) and the manifest validation (4.3), with CORE-074/075.
3. The tools, targets and job (4.4 to 4.8), how-we-test, AGENTS.md, CONTRIBUTING.md.
4. `just ci-security` green on the branch; `just preflight` (the completion gate; on Windows its static
   stages, CI runs the others).

## 8. Proof (the evidence the Verifier checks)

Locally, on the head under test (Windows, this machine):

1. `just ci-security` prints one line per tool and `ci-security: passed`, exit 0; the reports are in
   `out/reports/security/`.
2. **Red on a planted high finding**, each tool on its own, in a scratch clone or worktree of the head
   with one throwaway commit (never pushed): a JavaScript file calling `eval(` (semgrep `ERROR`, and
   plugin-scanner `DANGEROUS_DYNAMIC_EXECUTION` if present); a file holding a generated
   credential-shaped string (for example `"ghp_"` followed by 36 random alphanumerics, not a known
   example key, which gitleaks allowlists). Each run ends `ci-security: FAILED`, exit non-zero, and the
   summary names the planted file and rule. A planted `WARNING`-only semgrep finding (or a `low`
   plugin-scanner finding) leaves the verdict `passed` and is counted in the report.
3. `plugin-scanner` (in the job, or by hand per 4.1) on the head: no `HARDCODED_SECRET`, no
   `DANGEROUS_DYNAMIC_EXECUTION`, no `SECURITY_MD_MISSING`, no `DEPENDABOT_MISSING`, no
   `CODEXIGNORE_MISSING`, no `PLUGIN_JSON_INTERFACE_*`. The baseline of step 1 of section 7 shows them
   on `main`.
4. `node --test .agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs` passes with
   the same number of tests before and after; `git diff` of that file changes no assertion.
5. `just release-tests` (and so `just check`) passes, with the new manifest tests reading
   `.codex-plugin/plugin.json`, `.vscodeignore` and `scripts/version.py` from the repository as they
   ship; each refusal test fails when its guard is removed.
6. `just package` builds a VSIX whose file list holds none of `.codex-plugin/`, `.codexignore`,
   `.semgrep/`, `.gitleaks.toml`, `.gitleaksignore`.
7. The pin of gitleaks: a wrong SHA-256 makes the download refuse (a test of the recipe, or the
   Driver's recorded run), and the scan runs `.cache/tools/gitleaks-<ver>/`, not the one on `PATH`
   (the summary line prints the binary's path and version).
8. `just requirements-lint` and `just preflight` pass.

In CI (the first runs prove what the local machine cannot, below):

9. On the PR: the `security` job green, its report artifact present, `checks` green.
10. **Red in CI on a planted high finding**: a throwaway branch from the PR head with one commit adding
    a JavaScript `eval(` call (no secret is pushed to the forge), run with `gh workflow run ci.yml
    --ref <branch>`: `security` red with the planted file named in its log and its SARIF, `checks`
    red. The branch is deleted afterwards. The run ids go in the PR body.
11. After the merge, the `security` job green on the push to `main` (the Verifier reads that run when
    the batch is still open, otherwise the steering session does).

Host matrix: the scan target runs on two systems; one line each.

| System | Where proved |
| --- | --- |
| Windows 11, Git for Windows bash, `just security-scan` | locally (items 1 to 8) |
| Ubuntu 24.04 GitHub runner, `just ci-security` | first CI runs (items 9 to 11) |

What only the job's first CI run can prove: the Linux wheels of semgrep (and plugin-scanner) install
from the lock file on the runner; the gitleaks `linux_x64` archive downloads and its SHA-256 matches;
the cache of `.cache/tools` restores; `fetch-depth: 0` gives gitleaks the full history on a pull
request's merge commit; the job's duration fits `timeout-minutes: 10` with about half to spare.

What cannot be proved before the merge: the HOL registry's new grade and its "Continuous scanner CI"
signal (the registry rescans on its own schedule and its detection rule is not published).

## 9. Open questions

- **sec-scan-ci-Q5, how to report a vulnerability (SECURITY.md).** Default: GitHub private
  vulnerability reporting (`https://github.com/gsemet/markdown-okf-schema-studio/security/advisories/new`),
  which the owner turns on in the repository settings. Alternative: an email address.
- **sec-scan-ci-Q6, the privacy and terms URLs of the Codex manifest.** The scanner wants both as
  `https://` URLs. Default: terms → `LICENSE` on GitHub (MIT); privacy → a short "Privacy" section of
  `SECURITY.md` on GitHub saying the extension and the skill collect and send no data (no telemetry in
  `src/` on 011f0f5e). A privacy statement is a claim the owner makes: the owner confirms the text.
- **sec-scan-ci-Q7, gitleaks and the constitution's section 5** ("Dependencies come from the official
  PyPI and npm registries and are pinned by the lock files"). gitleaks is on neither. Default: it is
  a tool of the toolchain, like `just`, `uv`, `plantuml` and `graphviz`, pinned by version and SHA-256
  of the official release (section 4.5), and the PR reports the reading. Alternative within PyPI:
  `detect-secrets` instead of gitleaks, which departs from sec-scan-ci-Q2's named tool.
