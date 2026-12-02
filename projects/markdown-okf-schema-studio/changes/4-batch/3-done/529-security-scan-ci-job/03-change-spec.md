# Fix the HOL scan findings and add a security scan job

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/556

Short name: `sec-scan-ci`. Repository: `gsemet/markdown-okf-schema-studio`, written against `main`
860e9424 (it differs from 011f0f5e, where the scan and the files below were read, only in
`requirements/tiers/log.md` and one DIAG SwRS: every line cited below holds). The project's rules
rank above this specification: `AGENTS.md`, `.agents/constitution.md`,
`.agents/guidelines/ci.guidelines.md` (cited below as "CI rule N"), the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"). When this text and a rule conflict, the rule wins and the conflict is reported.

The comment posted on #556 ([work/issue-comment.md](work/issue-comment.md)) is a promise this
change keeps in full: every line of it is delivered below (section 8 maps each to a proof).

## 1. Goal

The HOL registry (https://hol.org/registry/plugins/gsemet%2Fmarkdown-okf-schema-studio#trust)
grades the plugin "Caution": two high findings that are false positives, missing `SECURITY.md`,
Dependabot and `.codexignore`, incomplete Codex interface metadata, and "Continuous scanner CI not
detected" (the scan as read on 2026-12-01 is in [intake/hol-scan.md](intake/hol-scan.md)). The owner
wants (02-answers.md):

1. Every finding of that scan fixed, the two false positives included, without weakening a test
   (sec-scan-ci-Q1).
2. A CI scan with offline tools, pinned from PyPI by the lock file, also runnable locally through
   `just`: detect-secrets (secrets; the owner's choice in sec-scan-ci-Q7, in place of the gitleaks
   named in sec-scan-ci-Q2), semgrep (dynamic execution and similar rules), a manifest validation,
   Dependabot, and HOL's own scanner `plugin-scanner` 3.61.0, judged against a committed allowance
   list (sec-scan-ci-Q2, sec-scan-ci-Q8).
3. The scan fails on a high or critical finding and reports the rest, the rule of `just audit`
   (sec-scan-ci-Q3).
4. `SECURITY.md` sends reports to GitHub private vulnerability reporting (sec-scan-ci-Q5) and holds the
   "Privacy" section the Codex manifest links to; the manifest's terms URL is `LICENSE`
   (sec-scan-ci-Q6).

## 2. Out of scope

- The agentic security review at the end of the development loop (sec-scan-ci-Q4): a separate
  request in chantier, not this repository.
- Repository settings only the owner can change: enabling GitHub private vulnerability reporting,
  Dependabot security updates, and secret scanning with push protection (named as owner actions in
  the PR body, section 6).
- A scan of the git history in the job: the tools read files, not history (section 3). The job
  scans the committed tree of the head under test on every pull request and every push to `main`;
  history and pushes are GitHub secret scanning's part (owner action above). The history was clean on
  011f0f5e (section 3).
- Moving `just audit` or `just security` out of `ci-static`: they stay where they are.
- Re-scanning on the HOL registry: the registry rescans on its own schedule; the new grade is not
  part of the proof (section 8, "What cannot be proved before the merge").

## 3. What the tools read (facts found while writing this specification)

### plugin-scanner

HOL's scanner is published on PyPI as `plugin-scanner` (Apache-2.0; the old name
`codex-plugin-scanner` is now a 2.0.x compatibility alias; HOL ran 3.24.2, the latest on 2026-12-01 is
3.61.0). Its console script is `plugin-scanner`; `plugin-scanner scan <dir>` takes
`--format text|json|markdown|sarif` (one format per run), `--output <file>` and
`--fail-on-severity`; network use is opt-in (`verify --online`, `submit --online`); Cisco analysers are
an optional extra (`cisco`). Read in the wheels of 3.24.2 and 3.61.0, and 3.61.0 run (last bullets):

- The interface checks (`PLUGIN_JSON_INTERFACE_*`) read only `.codex-plugin/plugin.json`
  (`checks/manifest.py`, `load_manifest`). Neither `plugin.json` (Agent Plugins 1.0.0) nor
  `.claude-plugin/plugin.json` is read for them. The repository has no `.codex-plugin/plugin.json`;
  the one `interface` object it has is `{"displayName": ...}` in the Codex marketplace
  `.agents/plugins/marketplace.json`, which matches the registry's list (every field but
  `displayName` missing). Expected fields: `displayName`, `shortDescription`, `longDescription`,
  `developerName`, `category`, `capabilities` (non-empty list of strings), `websiteURL`,
  `privacyPolicyURL`, `termsOfServiceURL` (each `https://`), `composerIcon`, `logo`, `screenshots`
  (relative paths of files in the repository); `defaultPrompt` and `brandColor` are optional.
- **`capabilities` values.** No closed list is published. plugin-scanner 3.61.0
  (`checks/manifest.py` line 301, `verification.py` line 221) checks only a non-empty list of
  non-empty strings; Codex itself reads `capabilities: Vec<String>` with no enumeration
  (`openai/codex`, `codex-rs/plugin/src/manifest.rs` and `codex-rs/core-plugins/src/manifest.rs`).
  OpenAI's own plugin reference, the `plugin-creator` system skill
  (https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/plugin-creator/references/plugin-json-spec.md,
  line 76: "`capabilities` (`array` of `string`): Capability list from implementation"), gives
  `["Interactive", "Write"]` as its example. The 64 manifests of https://github.com/openai/plugins
  (commit 981b02c0c44058b595f3b4180002c3ae3c806d40) use only three values: `Interactive` (45),
  `Read` (26) and `Write` (48).
- **`HARDCODED_SECRET`** in 3.61.0 (`checks/security_secret_patterns.py`, `SECRET_PATTERNS`; reported
  with severity `high`) matches any of:
  `AKIA[0-9A-Z]{16}`;
  `aws_secret_access_key\s*[=:]\s*["']?([A-Za-z0-9/+=]{40})` (case-insensitive);
  a `-----BEGIN (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----` block with its matching `END` line;
  `password\s*[=:]\s*["']([^\s"']{8,})`, `secret\s*[=:]\s*["']([^\s"']{8,})`,
  `token\s*[=:]\s*["']([^\s"']{8,})`, `api_?key\s*[=:]\s*["']([^\s"']{8,})` (all four
  case-insensitive); `API_KEY\s*[=:]\s*["']([^\s"']{8,})` and
  `PRIVATE_KEY\s*[=:]\s*["']([^\s"']{8,})` (case-sensitive);
  `ghp_`, `gho_`, `ghu_`, `ghs_` followed by `[A-Za-z0-9]{36}`; `github_pat_[A-Za-z0-9_]{20,}`;
  `glpat-[A-Za-z0-9\-]{20}`; `xox[bpas]-`, `xoxe-`, `xoxr-`, `xapp-` followed by
  `[A-Za-z0-9\-]{10,}`; `(?<![A-Za-z0-9])sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}`.
  A match is then skipped by `_should_skip_secret_match` (placeholders, shell variables, symbolic
  references and similar). So `const ownerToken = "owner-token";` (line 55 of
  `.agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs`) matches the `token`
  pattern, and `const SECRET = "PRIVATE-KEY-MATERIAL";` matches the `secret` pattern.
- `DANGEROUS_DYNAMIC_EXECUTION` in 3.24.2 matches `\beval\s*\(` or `new\s+Function\s*\(`:
  `page.$$eval(` at line 191 of `.agents/skills/markdown-studio-exploratory-qa-claude/scripts/qa.mjs`
  (`$` is not a word character, so `\b` holds before `eval`). 3.61.0 matches a direct call only
  (`(?<![\w$.#])eval\s*(?:\?\.)?\s*\(`, so `$$eval` and `x.eval(` no longer match) and still
  `new\s+Function\s*\(`, as plain text (comments included) in `.py`, `.js`, `.ts`, `.jsx`, `.tsx`,
  `.mjs`, `.cjs` files outside `node_modules`, `.git`, `dist`, `.next`, `coverage`, `__pycache__`,
  `.venv`, `venv`. It is reported once per file, with no line number.
- `DEPENDABOT_MISSING` wants `.github/dependabot.yml` with a `github-actions` entry (otherwise
  `DEPENDABOT_GITHUB_ACTIONS_MISSING`); `CODEXIGNORE_MISSING` wants `.codexignore` at the root.
- The scanner skips `node_modules`, `.git`, `.venv`, `dist`, `coverage`, `__pycache__`, but not
  `out/`.
- "Continuous scanner CI not detected" is computed by the registry, not by the package: its rule is
  not known.
- **JSON report of 3.61.0** (`--format json`): a top-level `tool_version`, a `summary` with counts per
  severity, a `skippedTargets` list, and a top-level `findings` list whose entries carry `ruleId`,
  `severity` (`critical`, `high`, `medium`, `low`, `info`), `filePath` and `lineNumber`. Its
  code-quality findings carry `lineNumber: null` and `\` paths on Windows
  (`"test\\build\\test_workflows.py"`); its secret findings carry a line and `/` paths. A finding may
  appear twice (`DEPENDABOT_MISSING`). Without `--fail-on-severity` it exits 0 whatever it finds.
- **3.61.0 run on `main`** (`plugin-scanner scan <export> --format json`, on the pointer export of
  860e9424 described below, with the proxy variables of section 4.1 pointing to a dead port): grade C,
  8 high and 3 low.
  - High, `HARDCODED_SECRET`: `vscode-ui.test.mjs` line 55 (the HOL finding), and the two
    `const SECRET = "PRIVATE-KEY-MATERIAL";` test constants of
    `test/security/readOnlyRoot.requirements.test.ts` (16) and `test/session/readOnlyImages.test.ts`
    (17).
  - High, `DANGEROUS_DYNAMIC_EXECUTION`, five files: `esbuild.mjs` (line 86, a `new Function(...)` that
    loads the bundled page assets at build time); `src/page/modules/vegaPreview.ts` (line 4, the
    words "no eval (see" in a comment); `test/build/test_workflows.py` (802, `eval` of a workflow
    condition in the test's own evaluator); `test/page/modules/vegaChart.test.ts` (83, a guard test
    that `new Function` is refused); `test/visual/capture_final_checks.py` (573, a `new Function` in a
    script run in the page). `qa.mjs`'s `$$eval` is no longer reported.
  - Low: `DEPENDABOT_MISSING` (twice), `SECURITY_MD_MISSING`.
  - No `CODEXIGNORE_MISSING` and no `PLUGIN_JSON_INTERFACE_*`: the Codex target of the marketplace is
    skipped (`skippedTargets`: "local plugin manifest not found"; there is no
    `.codex-plugin/plugin.json`); those checks run once the manifest exists.
- **3.61.0 rerun after the rewordings of section 4.2, item 5** (same export, with the four lines
  reworded as section 4.2 proposes: `const ownerToken = FIXTURE_OWNER;`, the two constants renamed
  `HOME_MARKER` with the value `"home-folder-marker-text"`, the comment reading "no string-to-code
  evaluation (see"): grade B, exactly 4 high, all `DANGEROUS_DYNAMIC_EXECUTION`, on `esbuild.mjs`,
  `test\build\test_workflows.py`, `test\page\modules\vegaChart.test.ts` and
  `test\visual\capture_final_checks.py`; no `HARDCODED_SECRET` left; the same 3 low.
- Suppression in 3.61.0 is coarse: a whole rule (`[rules] disabled` in `.plugin-scanner.toml`, or a
  `--baseline` file of rule ids), or a path glob (`[scanner] ignore_paths`). There is no line-level
  comment. This change uses none of them (section 4.6, item 3).

### Resolution and environments

- **plugin-scanner 3.61.0 and semgrep 1.187.0 cannot share one Python environment.** semgrep 1.187.0
  pins `mcp==1.29.0`; plugin-scanner 3.61.0 requires `mcp>=1.30.0,<2` (and `jsonschema>=4.26.0`,
  where semgrep 1.187.0 wants `<4.26`). `uv pip compile` of the three pins for Python 3.12 fails on
  Windows and Linux. With plugin-scanner 3.61.0 the newest semgrep that resolves is 1.85.0 (2024);
  with semgrep 1.187.0 the newest plugin-scanner is 2.2.126. Neither is acceptable (both lose what
  section 3 relies on).
- **They do share one lock file.** Checked on a copy of the repository's `pyproject.toml` and
  `uv.lock`: two dependency groups, `security = ["detect-secrets==1.5.0", "semgrep==1.187.0"]` and
  `plugin-scanner = ["plugin-scanner==3.61.0"]`, declared exclusive with
  `[tool.uv] conflicts = [[{ group = "security" }, { group = "plugin-scanner" }]]`: `uv lock`
  succeeds.
- **The lock then holds two version sets for seven packages**, one for each side of the conflict:
  `click` (8.4.2 / 8.5.0), `jsonschema` (4.25.1 / 4.26.0), `mcp` (1.29.0 / 1.30.0), `pyee`
  (13.0.1 / 14.0.0), `rich` (14.3.4 / 15.0.0), `sphinx` (three entries in the lock: 9.0.4, 9.1.1,
  9.2.0, one of them split by Python version) and `wrapt` (1.17.3 / 2.5.1) (the round-3 critic's
  lock; the Driver re-lists them from the branch's `uv.lock`). The side without the security group
  takes the newer set (`click` 8.5.0, `jsonschema` 4.26.0, `wrapt` 2.5.1).
- **So neither conflicting group may live in the main `.venv`.** The justfile has syncing `uv run`
  lines that name other groups but not `security` (`release-tests`, line 215; `bump-version`, line
  578; `version`, line 586): each re-syncs the main environment to the non-security set, and semgrep
  would then run on `click` 8.5.0, `jsonschema` 4.26.0 and `wrapt` 2.5.1, against its own pins
  (`uv pip check` reports 4 incompatibilities; round-3 critic, on a copy), and a local run would
  differ from CI. Each conflicting group therefore gets its own environment nested in `.venv/`, and
  the main environment keeps only `docs`, `release` and `requirements`. Checked on a copy of the
  repository's `pyproject.toml` and `uv.lock` (with `pytest` added to the security group, section
  4.5): `uv sync --group docs --group release --group requirements` (the current line) fills `.venv`
  without semgrep or plugin-scanner; `UV_PROJECT_ENVIRONMENT=<root>/.venv/security uv sync
  --only-group security` fills `.venv/security/` (semgrep 1.187.0, detect-secrets 1.5.0, `jsonschema`
  4.25.1, `click` 8.4.2); `UV_PROJECT_ENVIRONMENT=<root>/.venv/plugin-scanner uv sync --only-group
  plugin-scanner` fills `.venv/plugin-scanner/` (plugin-scanner 3.61.0); `uv pip check` passes in all
  three; a later syncing `uv run --group release` of the main environment leaves both nested ones in
  place, and both run. Being under `.venv/`, the nested environments are skipped by everything that
  skips `.venv` (`.gitignore`, `.vscodeignore`, `just clean`, the mutation config, the extension's
  own workspace scans, plugin-scanner itself).
- **`uv run` must name the project when it runs inside the export.** The export (section 4.6) holds
  the repository's own `pyproject.toml` and `uv.lock`; `uv run --no-sync <tool>` run from inside it
  takes the export as the project, creates an empty `.venv` there and fails ("Failed to spawn:
  program not found"). `uv run --no-sync --project <root> <tool>` with the working folder inside the
  export uses the repository's environment, keeps the export as the working folder (checked:
  `os.getcwd()` is the export), and creates no `.venv` in it. `<root>` written `C:/Users/...` (the
  form `{{ replace(justfile_directory(), '\', '/') }}` gives, already used by the justfile's
  `check-no-merge-commits`) and `/c/Users/...` both work from Git for Windows `bash`. With
  `UV_PROJECT_ENVIRONMENT` set to `<root>/.venv/security` or `<root>/.venv/plugin-scanner` the same
  form runs the tool from its nested environment.

### detect-secrets

**detect-secrets** (Yelp, PyPI, Apache-2.0): 1.5.0 is the latest (2024-05-06), one pure-Python wheel
(`py3-none-any`), dependencies `pyyaml` and `requests`. Run on a pointer export of `main` 860e9424
(`git archive` with the LFS filter off, below and section 4.6):

- `git archive` runs the LFS smudge filter on this machine: Git for Windows sets `filter.lfs.smudge`,
  `filter.lfs.process` and `filter.lfs.required=true` in its system gitconfig, and
  `git archive 860e9424 images/logo.png` gives the PNG. With
  `git -c filter.lfs.smudge= -c filter.lfs.process= -c filter.lfs.required=false archive ...`, or with
  `GIT_LFS_SKIP_SMUDGE=1`, it gives the pointer text (both checked). The tree has 307 LFS files. The CI
  checkout fetches no LFS object, so an export that smudges would download them or fail there.
- `detect-secrets scan --all-files --no-verify`, run from inside the pointer export, takes about 13
  seconds and finds 13 strings in 8 files (the pointers' `oid sha256:` lines add none), all false
  positives: hex digests and commit SHAs in `guidelines.lock.json` (lines 16, 23),
  `test/build/perf547ThreadIndex.test.ts` (24, 26, 27), `test/core/preview/commentStyles.test.ts` (17),
  `test/site/poGallery.test.ts` (37), `test/site/reviewIndexText.test.ts` (6); three "Base64 High
  Entropy String" in the `previous-campaigns` front matter line of
  `.agents/skills/markdown-studio-exploratory-qa-claude/SKILL.md` (line 8); the test constant
  `const SECRET = "PRIVATE-KEY-MATERIAL";` in `test/security/readOnlyRoot.requirements.test.ts` (16) and
  `test/session/readOnlyImages.test.ts` (17) ("Secret Keyword"). With the two constants reworded as
  above, the same run finds **11 strings in 6 files**: the two "Secret Keyword" entries are gone, the
  other 11 are unchanged.
- `scan --baseline <file>` skips as a target only the file it names, as a path from the working
  folder. Run from inside the export with the export's own `.secrets.baseline`, it does not read the
  baseline as a target. Run with a copy outside the export, it also scans the export's
  `.secrets.baseline` and reports its hashed secrets (quoted hex strings): 24 more on the first run,
  and every run would add the previous run's hashes; no allowance can close it.
- Without `--no-verify`, the plugins that can check a secret against its service (Slack, Stripe and
  others) make network calls: the scan is offline only with `--no-verify`.
- `--all-files` is needed on an export (no `.git`, so no `git ls-files`).
- `scan --baseline <file>` takes its plugins and filters from that baseline (27 plugins and its
  filters are recorded in it) and rewrites the file; an entry audited `"is_secret": false` keeps that
  field, a new finding has none. A planted `"ghp_"` followed by 36 random alphanumerics was reported
  as "GitHub Token" and "Base64 High Entropy String", without the field.
- The result keys are paths with the system's separator: `.agents\skills\...` on Windows,
  `.agents/skills/...` on Linux. A baseline matched by detect-secrets' own file keys would differ
  between the two systems.
- `detect-secrets audit` 1.5.0 has `--report`, `--only-real`, `--only-false`, `--json`, but no
  `--fail-on-*` option: the verdict is computed by the project (section 4.7).
- It reads files only, never the git history. The history was checked before the owner chose it:
  gitleaks 8.30.1 `gitleaks git` on 011f0f5e found no leak in any commit reachable from `HEAD`.

### semgrep

semgrep 1.187.0 (PyPI, LGPL-2.1-or-later, still the latest on 2026-12-01) ships `win_amd64` and
`manylinux_2_34_x86_64` wheels; `semgrep scan` takes `--json-output=<file>` and
`--sarif-output=<file>`. `src/` at 860e9424 has no telemetry and no network call (`git grep` for
`fetch(`, `telemetry`, `https.request`, `net.connect`, `XMLHttpRequest`, `WebSocket(`: none; its URLs
are XML namespaces and a Vega schema).

Checked by running semgrep 1.187.0 (Python 3.12) on a probe folder holding one `eval(` file per
folder, with a one-rule config:

- With no `.semgrepignore`, semgrep applies its built-in default list: `test/`, `tests/`, `build/`,
  `dist/`, `vendor/`, `node_modules/` and `*.min.js` were not scanned. A `.semgrepignore` replaces that
  list: one naming only `node_modules/` let `test/`, `tests/`, `build/`, `dist/`, `vendor/` and
  `*.min.js` be scanned.
- It takes the project root from the enclosing git repository and reads `.gitignore` and
  `.semgrepignore` there, not in the scanned folder. An export under a checkout's `out/` (ignored by
  that checkout's `.gitignore`) gave zero files scanned and exit 0. With `--no-git-ignore` it scanned
  files, but still with the default list: the export's own `.semgrepignore` was not read.
- `--project-root .` (it needs `--semgrepignore-v2` in 1.187.0), run from inside the export, makes the
  export the root of a project without version control: semgrep reads the export's `.semgrepignore`
  and no `.gitignore` (a `.gitignore` in the export naming `src/` did not skip `src/`).
- `nosemgrep: <rule-id>` on the finding's line suppresses it, also with text after the id
  (`// nosemgrep: no-eval -- reason`) and after another comment on the line
  (`# noqa: S307  # nosemgrep: ...`); a different rule id does not suppress it. Result paths use `\` on
  Windows; `check_id` is the rule id prefixed by the config path in dots.

## 4. What changes

### 4.1 The scanner check (first step, before any other change)

1. **The lock.** The Driver adds the two dependency groups and the `[tool.uv] conflicts` declaration of
   section 4.5 to `pyproject.toml` and runs `uv lock`. It must succeed with `plugin-scanner==3.61.0`,
   `semgrep==1.187.0` and `detect-secrets==1.5.0`, and `just dev` must then fill both nested environments on
   this machine (section 3, "Resolution and environments": checked on a copy; the Driver confirms on
   the branch). The Linux side is proved by the job's first CI run (section 8).
2. **Offline.** The Driver runs, on `main` before any other change, `plugin-scanner scan .
   --format json` from inside the export of section 4.6 (command form of section 4.6, item 3), twice:
   once normally, once with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` set to `http://127.0.0.1:9`
   and `NO_PROXY` empty. The proxy variables reach only a client that honours them (Python `requests`
   and `urllib`, uv); a direct socket call would bypass them. It is the offline check this
   specification can ask for without a network sandbox, and the PR body says it is limited in that
   way. It passes when both runs exit the same way and give the same findings, with no network error
   in the output, and `scan` sends nothing (no `submit`, no `--online`, no `cisco` extra).
3. **Stop rule (no fallback).** If `uv lock` fails with `plugin-scanner==3.61.0` pinned, if either
   environment does not install, or if the offline check fails, the Driver stops and reports to the
   steering session: no other version, no manual-only run, no other tool in its place.
4. If the baseline reports the interface findings on another file than `.codex-plugin/plugin.json`,
   the Driver stops and reports to the steering session before choosing a manifest (section 4.2).

The Driver writes the result in the PR body (Test plan): the versions, the `uv lock` outcome, the two
runs, and the list of findings of the baseline against [intake/hol-scan.md](intake/hol-scan.md).
Section 3 shows what to expect on `main`: 8 high and 3 low.

### 4.2 The findings of the HOL scan

1. **`SECURITY.md`** (new, root), English, plain, no internal ids:
   - supported versions: the latest release on the VS Code Marketplace and Open VSX;
   - reporting (sec-scan-ci-Q5): privately through GitHub private vulnerability reporting, the
     repository's Security tab, "Report a vulnerability"
     (`https://github.com/gsemet/markdown-okf-schema-studio/security/advisories/new`); never a public
     issue. No email address;
   - what to expect after a report, and what is in scope (the extension, the writing skill and its
     plugin manifests);
   - a section headed "Privacy" (sec-scan-ci-Q6), the target of the Codex manifest's
     `privacyPolicyURL`: the extension and the writing skill collect no data and send none (no
     telemetry, no account, no network call of their own). Before writing it, the Driver repeats the
     check of section 3 on `src/` and `skills/` at the head of the branch; if anything there sends
     data, or if the preview fetches remote resources a document names, the Driver says so in the
     section in plain words and reports it to the steering session, and the PR body quotes the
     section for the owner.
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
   marketplace entry); `capabilities` a non-empty list taken only from the three values OpenAI's
   own manifests use, `Interactive`, `Read`, `Write` (section 3: no closed list is published; the
   source is OpenAI's `plugin-creator` reference and the `openai/plugins` manifests, both linked
   there), chosen by the Driver for what the skill does and listed under "Autonomous decisions";
   `websiteURL` the repository URL;
   `termsOfServiceURL` `https://github.com/gsemet/markdown-okf-schema-studio/blob/main/LICENSE` (MIT)
   and `privacyPolicyURL` the "Privacy" section of `SECURITY.md` on GitHub
   (`https://github.com/gsemet/markdown-okf-schema-studio/blob/main/SECURITY.md#privacy`; the anchor
   matches the heading GitHub renders) (sec-scan-ci-Q6); `logo` and `composerIcon` `images/logo.png`;
   `screenshots` two or three existing files of `images/readme/`.
   Nothing is added to `plugin.json`: its pinned Agent Plugins 1.0.0 schema rejects unknown keys
   (`test_agent_plugins_schema_rejects_unknown_keys`, SwRS-MDOKFSTUDIO-CORE-074 S2). Nothing is added
   to `.claude-plugin/plugin.json` either.
   - `scripts/version.py`: `PLUGIN_MANIFESTS` gains `.codex-plugin/plugin.json`, so the version commit
     writes six files (SwRS-MDOKFSTUDIO-CORE-075).
   - `test/build/test_release.py` keeps its own list: its `PLUGIN_MANIFESTS` (line 18) gains
     `.codex-plugin/plugin.json`, and its setup, which creates only `.claude-plugin/` (line 140), also
     creates `.codex-plugin/`, so the version-commit test covers the new manifest.
   - `.vscodeignore` adds `.codex-plugin/**`, `.codexignore`, `.semgrep/**`, `.semgrepignore`,
     `.secrets.baseline`, `.plugin-scanner-allowed.json` and `out/security/**` (the export of section
     4.6: `.vscodeignore` excludes `out/reports/**` and `out/site/**` but ships the rest of `out/`, so
     without this line a `just package` after a scan would ship the exported tree). The nested
     environments `.venv/security/` and `.venv/plugin-scanner/` are already covered by `.venv/**`.
5. **The false positives**, reworded so a static scanner no longer matches them, the tests unchanged
   in effect. The two of the HOL scan:
   - `vscode-ui.test.mjs`: the literal moves out of a `...token = "..."` assignment, for example a
     module constant `const FIXTURE_OWNER = "fixture-owner";` and `const ownerToken = FIXTURE_OWNER;`
     at line 55. The file, the session and the assertions keep comparing the same value; no
     assertion changes. Proof: `node --test
     .agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs` passes before and after
     with the same number of tests.
   - `qa.mjs` `notifications()`: `page.$$eval(selector, fn)` becomes
     `page.locator(selector).evaluateAll(fn)` (same Playwright result: the function receives every
     matched element, an empty array when none match). No other `$$eval` or `$eval` is left in
     `.agents/` and `skills/`, where HOL looked (the Driver greps; any other match there is treated the
     same way). `page.$$eval` in `test/page/frameReadsInChromium.test.ts` (lines 193, 239, 343) stays:
     semgrep's AST rules do not match it and plugin-scanner 3.61.0 no longer reports member calls
     (section 3).

   And the three that plugin-scanner 3.61.0 adds (sec-scan-ci-Q8):
   - `src/page/modules/vegaPreview.ts` line 4, a comment: "no eval (see `vegaChart.ts`)" is reworded
     so no `eval` followed by `(` remains, for example "no string-to-code evaluation (see
     `vegaChart.ts`)", the comment rewrapped to the line limit. No code changes.
   - `test/security/readOnlyRoot.requirements.test.ts` line 16 and `test/session/readOnlyImages.test.ts`
     line 17: `const SECRET = "PRIVATE-KEY-MATERIAL";` is renamed and revalued so neither
     plugin-scanner's `secret`, `token`, `password`, `api_?key` or `PRIVATE_KEY` pattern (section 3)
     nor detect-secrets' keyword plugin matches it, for example
     `const HOME_MARKER = "home-folder-marker-text";`, every use of `SECRET` in the file renamed with
     it. The value is only a unique text written into files of the sandbox home folder that the
     assertions check is never shown (`includes(...)` is `false`) or is shown where allowed; any
     unique text keeps that meaning. No assertion changes beyond the rename; each file passes before
     and after with the same number of tests.
   - The Driver reruns plugin-scanner and detect-secrets after these rewordings (proof 4): no
     `HARDCODED_SECRET` is left, and detect-secrets' count drops from 13 to 11 (section 3: checked on
     a reworded export; the Driver confirms at the head and audits the 11 into `.secrets.baseline`).

   The deliberate `eval(`, `new Function(` and string `setTimeout` lines of the tests get a
   `nosemgrep` comment (section 4.6, item 2); the four deliberate dynamic executions plugin-scanner
   reports are allowed in `.plugin-scanner-allowed.json` (section 4.6, item 3).

### 4.3 The manifest validation

The project's manifest validation is `test/build/test_plugin_manifests.py` (run by
`just release-tests`, in `just check`, in `ci-static`). It is extended, not duplicated:

- `VERSIONED` gains `.codex-plugin/plugin.json`.
- A new test checks the Codex manifest as it ships, read from the repository at the head under
  test: the plugin name, no `skills` key, every interface field of section 3 present and non-empty,
  `capabilities` a non-empty list of values among `Interactive`, `Read`, `Write`, the three URLs
  start with `https://`, every asset and screenshot path is relative, stays inside the repository and
  names a tracked file.
- `test_hosts_share_one_names_and_one_skill_tree` covers `.codex-plugin/plugin.json` in its "no
  `skills` key" loop; `test_vsix_does_not_ship_the_plugin_manifests` checks `.codex-plugin/**`.
- The refusals are tested on a copy of the shipped manifest with one field removed, one path made
  absolute or outside the repository, or one capability outside the three values (a prepared text,
  for refusals only, paired with the test of the shipped file above).

### 4.4 The scan targets (justfile)

- `just security-scan`: runs the tools of section 4.6 on the repository, writes their reports under
  `out/reports/security/`, prints one summary line per tool (counts per severity), and exits non-zero
  when a blocking finding exists (section 4.7). It runs locally on Windows (Git for Windows `bash`, as
  every recipe) and on Linux, with the same result (CI rule 2). It is a `#!/usr/bin/env bash` recipe
  that computes the repository root once, `root="{{ replace(justfile_directory(), '\', '/') }}"` (the
  form `check-no-merge-commits` already uses; `C:/...` on Windows, which uv accepts, section 3), and
  passes it to every `uv run` of section 4.6.
- `just ci-security`: runs `just security-scan` and ends with `ci-security: passed` or
  `ci-security: FAILED` (CI rule 8), like `ci-static`.
- **Environments** (section 4.5; round-3 decision). The main `.venv` never holds the `security` or
  the `plugin-scanner` group: the main `uv sync` lines of `dev` (justfile line 35), `dev-ci` (52) and
  `update` (114) stay as they are, and no `uv run` of the justfile names either group. Each group is
  synced into its own nested environment by its own line (`$root` computed as above; a recipe becomes
  a bash recipe where it is not one):

  ```sh
  UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv sync --only-group security
  UV_PROJECT_ENVIRONMENT="$root/.venv/plugin-scanner" uv sync --only-group plugin-scanner
  ```

  - `just dev` runs both lines after its main `uv sync`;
  - `just dev-ci security`, a new stage, installs only what `ci-security` uses: the two lines, then
    `uv pip check` on each of the two environments, no `npm ci`, no main `uv sync` (CI rule 4: a job
    sets up only what its target uses). `dev-ci`'s stage check (line 44) accepts `security`; the
    other stages keep their `uv sync` line (line 52) unchanged and never sync the nested environments
    (they never scan);
  - `just update` runs both lines after its main `uv sync --upgrade` (the lock is already upgraded by
    then), or `just security-scan` (`--no-sync`) runs on stale environments.
  If a nested environment is missing (for example after uv recreated `.venv`), the scan fails with a
  line saying to run `just dev`; it never installs anything itself.
- **The manifest check is part of the scan** (round-3 decision; the comment on #556 lists "a manifest
  check" in the scan runnable through `just`): `just security-scan` also runs
  `UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv run --no-sync --project "$root" pytest test/build/test_plugin_manifests.py`
  from the root (it reads the checkout, as in `just check`); its result is one line of the summary and
  part of the verdict (a failure blocks). It stays in `just release-tests` too. It needs `pytest` and
  `jsonschema` (its imports): `jsonschema` already comes with semgrep, `pytest` is added to the
  security group (section 4.5).
- `test/build/test_workflows.py` gains a test that guards the split: no `uv sync` and no `uv run` of
  the justfile names `--group security` or `--group plugin-scanner`; each `--only-group security` or
  `--only-group plugin-scanner` line sets `UV_PROJECT_ENVIRONMENT` to `.venv/security` or
  `.venv/plugin-scanner` under the root; every `uv run` of `security-scan` sets one of the two.
- `just release-tests` runs a fixed list of pytest files (justfile line 215): the test file of the
  summary script (section 4.7) is added to it, so `just check` and `ci-static` run it.
- `just preflight` runs `just ci-security` right after `just ci-static`, before the Windows early exit,
  so it runs on Windows too (CI rule 7). `test_preflight_skips_only_the_stages_that_need_linux_or_macos_on_windows`
  is updated for it.
- `AGENTS.md` ("Main targets", the CI jobs line) and CONTRIBUTING.md name `just security-scan` and the
  `security` job; CONTRIBUTING.md explains in a short paragraph the two nested environments
  `.venv/security/` and `.venv/plugin-scanner/`: why (section 3: plugin-scanner's `mcp` and
  `jsonschema` pins conflict with semgrep's, and a conflicting group in the main `.venv` would be
  swapped back by every syncing `uv run`), what fills them (`just dev`, `just update`), and that a
  missing one is fixed by `just dev`.

### 4.5 Tools and pins

Every scan tool comes from PyPI, at an exact version in a dependency group of `pyproject.toml`,
locked in `uv.lock` (constitution, section 5). Nothing is downloaded outside the lock file, nothing
found on `PATH` is used, and nothing is installed at scan time. Two groups, because plugin-scanner
3.61.0 and semgrep 1.187.0 cannot share an environment (section 3):

```toml
[dependency-groups]
security = ["detect-secrets==1.5.0", "semgrep==1.187.0", "pytest>=9.2.0"]
plugin-scanner = ["plugin-scanner==3.61.0"]

[tool.uv]
conflicts = [[{ group = "security" }, { group = "plugin-scanner" }]]
```

(the `[tool.uv]` table already exists: `conflicts` is added to it). `pytest` takes the bound the
`docs` group already uses; it serves the manifest check of the scan (section 4.4). The `security`
group lives alone in `.venv/security/`, the `plugin-scanner` group alone in `.venv/plugin-scanner/`;
the main `.venv` holds neither (sections 3 and 4.4).

Every tool runs with the working folder inside the export (section 4.6) and in this form, never a
bare `uv run --no-sync` there (section 3: it would create a `.venv` in the export and fail):

```sh
UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv run --no-sync --project "$root" <detect-secrets|semgrep> ...
UV_PROJECT_ENVIRONMENT="$root/.venv/plugin-scanner" uv run --no-sync --project "$root" plugin-scanner ...
```

- **detect-secrets** `1.5.0` (or the latest at implementation time). Always run with `--no-verify`
  (section 3: without it, some plugins call their service).
- **semgrep** `1.187.0` (the latest at implementation time). Run with `--metrics=off`, the
  repository's own rules only (no registry `p/...` config, no login), `SEMGREP_ENABLE_VERSION_CHECK=0`,
  and `--project-root . --semgrepignore-v2 --no-git-ignore` (section 4.6, item 2). If a later version
  is pinned, the Driver repeats the probes of section 3 (default list, project root, `nosemgrep`) on
  it.
- **plugin-scanner** `3.61.0`, exactly (sec-scan-ci-Q8). Never with `submit`, `--online`, `verify
  --online` or the `cisco` extra. Section 4.1, item 3 settles what happens if it does not lock,
  install or pass the offline check.

### 4.6 What the scan runs

Paths in this section are relative to the repository root, `$root` in commands (section 4.4).

The committed tree: every tool reads an export of the tracked files of `HEAD`, extracted under
`out/security/tree/` (removed and rebuilt at each run) by

`git -c filter.lfs.smudge= -c filter.lfs.process= -c filter.lfs.required=false archive HEAD | tar -x -C out/security/tree`

so a local run does not see `out/`, `.venv/`, `node_modules/` or uncommitted files and gives the CI's
result (CI rule 2); the HOL registry also reads a clone. The `-c` options turn the LFS filter off on
every system (section 3: Git for Windows smudges by default; the CI checkout has no LFS object), so the
307 LFS files are pointer texts in the export, locally and in CI, and the export never downloads. The
summary checks it: `images/logo.png` in the export starts with
`version https://git-lfs.github.com/spec/v1`, or the scan fails. The summary line says the commit
scanned. The scanner only checks that asset files exist, so pointers are enough. No `.venv` may
appear in the export: every `uv run` names `--project "$root"` (section 4.5), and the summary fails
if `out/security/tree/.venv` exists after the tools ran.

The three tools run in this order, each with the working folder `out/security/tree/`
(`cd "$root/out/security/tree"`), each even when an earlier one failed (section 4.7).

1. **detect-secrets**:
   `UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv run --no-sync --project "$root" detect-secrets scan --all-files --no-verify --baseline .secrets.baseline`.
   The baseline is the export's own copy of the committed `.secrets.baseline`, so detect-secrets
   skips it as a target (section 3: with a copy anywhere else it scans the baseline and reports its
   hashes, a loop no allowance closes). Before the scan, the recipe copies the export's
   `.secrets.baseline` as exported to `out/reports/security/detect-secrets-allowed.json`;
   detect-secrets then rewrites the export's copy, and the recipe copies the result to
   `out/reports/security/detect-secrets.json` (its JSON report). The working tree's
   `.secrets.baseline` is never written.
   - `.secrets.baseline` is created at the head of the branch, after the rewordings of section 4.2,
     by `detect-secrets scan --all-files --no-verify` run from inside the export in the form above
     (the default plugins and filters, none disabled), its paths written with `/`, and each result
     audited `"is_secret": false` (the 11 false positives of section 3, rechecked there; if the count
     differs, the Driver lists the difference in the PR body). JSON holds no comment: the commit that
     adds or changes an allowed entry gives, for each, the file, the line and why it is not a secret,
     and the PR body repeats the list.
   - An allowance is one entry of the baseline: a path, a type and the hashed secret, audited
     `"is_secret": false`. Never `--exclude-files`, `--exclude-lines`, `--exclude-secrets` or a
     disabled plugin over source or tests, and no `pragma: allowlist secret` comment (one place lists
     every allowance).
   - The summary script (section 4.7) matches a finding to an allowance by path with `/` separators,
     type and hashed secret, not by line number (lines move) and not by detect-secrets' own file keys
     (they carry `\` on Windows, section 3), so Windows and Linux give the same verdict.
2. **semgrep**:
   `SEMGREP_ENABLE_VERSION_CHECK=0 UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv run --no-sync --project "$root" semgrep scan --config .semgrep/ --project-root . --semgrepignore-v2 --no-git-ignore --metrics=off --json-output="$root/out/reports/security/semgrep.json" --sarif-output="$root/out/reports/security/semgrep.sarif"`.
   `--project-root .` makes the export a project without version control, so the checkout's
   `.gitignore` (which ignores `out/`) is not applied and the export's own `.semgrepignore` is read
   (section 3); `--no-git-ignore` says the same to a reader. A committed `.semgrepignore` (root) states
   the scope and replaces semgrep's default list (which skips `test/`, `tests/`, `build/`, `dist/`,
   `vendor/` and `*.min.js`): every tracked file is in scope, `test/` and `tests/` included; any
   pattern it holds (none is expected) has a comment line saying why. The summary prints the number
   of files semgrep scanned (`paths.scanned` of the JSON report) and fails when it is zero. The rules
   live in `.semgrep/*.yml`, written for this repository, each with a severity:
   - `ERROR` (blocking): `eval(...)` and `new Function(...)` in JavaScript and TypeScript;
     `setTimeout` or `setInterval` with a string; `child_process` `exec`/`execSync` with a non-literal
     command; Python `eval`/`exec`, `subprocess` with `shell=True` and a non-literal command,
     `yaml.load` without a safe loader; a shell `curl ... | sh` or `wget ... | sh`.
   - `WARNING` or `INFO` (reported): rules the Driver adds where the baseline shows they add signal
     (for example `innerHTML` writes in `src/page`), only if they do not flood the report.
   An AST rule does not match `page.$$eval` or `locator.evaluateAll`. A justified exception is a
   `nosemgrep: <rule-id> -- <reason>` comment on the finding's line (`# nosemgrep` in Python,
   `// nosemgrep` in TypeScript and JavaScript), the reason on the same line (section 3: semgrep
   accepts it). Three deliberate test lines of 860e9424 match the `ERROR` rules; each gets one (Chief
   of Staff's decision), and the PR body lists them with their reasons:
   - `test/build/test_workflows.py:802`, `eval(...)` of a workflow condition in the test's own
     evaluator, already `# noqa: S307`: `# noqa: S307  # nosemgrep: <rule-id> -- <reason>`.
   - `test/page/modules/vegaChart.test.ts:83`, `new Function("return 1")` in a test that checks the
     guard refuses it.
   - `test/page/chartCsp.test.ts:65`, `setTimeout` with a string in a test that checks the CSP refuses
     it.
   Any other `ERROR` match of the Driver's first run (for example `esbuild.mjs:86` or
   `test/visual/capture_final_checks.py:573`, which plugin-scanner reports in section 3) is fixed, or
   gets the same comment with its reason and is added to that list in the PR body.
3. **plugin-scanner** (sec-scan-ci-Q8, option A), two runs, JSON then SARIF:
   `UV_PROJECT_ENVIRONMENT="$root/.venv/plugin-scanner" uv run --no-sync --project "$root" plugin-scanner scan . --format json --output "$root/out/reports/security/plugin-scanner.json"`,
   and the same with `--format sarif --output "$root/out/reports/security/plugin-scanner.sarif"`.
   No `--fail-on-severity`: the summary script judges the JSON report (section 4.7) against the
   allowance file.
   - **The allowance file** is `.plugin-scanner-allowed.json` at the root (a fixed name, committed,
     read by the summary from the export, so the version judged is the committed one, as for
     `.secrets.baseline`). Format:

     ```json
     {
       "allowed": [
         {
           "file": "esbuild.mjs",
           "rule": "DANGEROUS_DYNAMIC_EXECUTION",
           "reason": "Build-time new Function that loads the bundled page assets; never shipped."
         }
       ]
     }
     ```

     Each entry has exactly three non-empty string keys: `file` (a repository path with `/`
     separators, as plugin-scanner reports it relative to the scanned root), `rule` (the `ruleId`)
     and `reason` (why it is not a vulnerability). A file that is not valid JSON, or an entry with a
     missing, empty or extra key, is a failure of the scan. No `.plugin-scanner.toml`, no
     `--baseline`, no `ignore_paths` and no disabled rule (section 3): this file is the one place
     that lists every plugin-scanner allowance, and the PR body repeats it.
   - **Its content at the head of the branch: exactly four entries**, all
     `DANGEROUS_DYNAMIC_EXECUTION`, each with its reason: `esbuild.mjs` (the build-time
     `new Function`), `test/build/test_workflows.py` (`eval` of a workflow condition in the test's own
     evaluator), `test/page/modules/vegaChart.test.ts` (checks that the guard refuses
     `new Function`), `test/visual/capture_final_checks.py` (a `new Function` in a script the visual
     check runs in the page). The allowance is per file and rule: a new `eval(` in one of those four
     files would pass this tool, but semgrep still blocks it at line level (item 2).
   - **Matching** (in the summary script): a finding is allowed when its `filePath`, with every `\`
     turned into `/`, equals an entry's `file`, and its `ruleId` equals the entry's `rule`.
     `lineNumber` is never used (it is `null` for code-quality findings, and lines move). An entry no
     finding matches is printed as stale (reported, not blocking), so a reworded or deleted file shows
     its leftover allowance.

### 4.7 Blocking rule (sec-scan-ci-Q3)

High and critical block; the rest is reported, as `just audit` (`--audit-level=high`) does:

| Tool | Blocks | Reported only |
| --- | --- | --- |
| detect-secrets | every finding not allowed by `.secrets.baseline`, and every entry audited `"is_secret": true` (detect-secrets has no severity; a found secret is high by nature) | the allowed findings (counted); stale allowances |
| semgrep | `ERROR` | `WARNING`, `INFO` |
| plugin-scanner | `high` and `critical` findings not allowed by `.plugin-scanner-allowed.json` | the allowed findings (counted); `medium`, `low`, `info`; stale allowances |

A small script (`scripts/security_scan_summary.py`, standard library only, run from the root in the
security environment with
`UV_PROJECT_ENVIRONMENT="$root/.venv/security" uv run --no-sync --project "$root" python scripts/security_scan_summary.py`)
reads its inputs:

- `out/reports/security/detect-secrets.json` and `out/reports/security/detect-secrets-allowed.json`
  (the committed `.secrets.baseline` as exported, section 4.6);
- `out/reports/security/semgrep.json`;
- `out/reports/security/plugin-scanner.json` and `out/security/tree/.plugin-scanner-allowed.json`
  (the committed allowance file as exported);
- the export itself, for the LFS pointer check of `images/logo.png` and the absence of
  `out/security/tree/.venv`;
- the exit status of the manifest check (section 4.4), passed by the recipe.

It prints one line per tool with its version (plugin-scanner: `tool_version`) and its counts per
severity (for detect-secrets and plugin-scanner: also new, allowed and stale; for semgrep: also the
number of files scanned), one line for the manifest check (passed or failed), then the blocking
findings (file with `/` separators, line when there is
one, rule or type), and returns the verdict. Zero files scanned by semgrep, an export whose
`images/logo.png` is not an LFS pointer, a `.venv` in the export, a failed manifest check, a missing
report, or a malformed
allowance file is a failure. Every tool runs even when an earlier one failed, so one run reports all
(as `ci-visual` does).

Its unit tests, in `test/build/test_security_scan_summary.py` (added to `just release-tests`,
section 4.4), feed it prepared reports:

- each tool: a blocking finding; only reported findings; an empty report; a missing report
  (failure);
- detect-secrets: a report with `\` paths matched by a `/` baseline entry (allowed); the same secret
  on another line (still allowed); an entry audited `true` (blocks);
- semgrep: a report with zero scanned files (failure);
- plugin-scanner:
  - an allowed `high` finding (verdict passed, counted as allowed);
  - a `high` finding not on the list (blocks), and a `critical` one (blocks);
  - a finding whose `filePath` uses `\` matched by a `/` entry (allowed);
  - a finding with `lineNumber: null` (matched by file and rule; allowed when listed, blocking when
    not);
  - a stale allowance, an entry no finding matches (printed as stale, verdict passed);
  - an allowed file with another rule (blocks: the match is file and rule, not file alone);
  - an allowance entry without `reason` (failure);
- the export: `images/logo.png` not a pointer (failure); a `.venv` folder in it (failure);
- the manifest check: a failed status (failure, named in the summary).

### 4.8 The CI job

The guideline settles the shape: the workflow only provides a machine and calls `just dev-ci <stage>`
then one `just ci-<name>` (CI rules 1 and 3), the job installs only what its target uses (rule 4),
jobs are independent (rule 5), the aggregate `checks` needs every gating job (rule 6), preflight runs
the same targets (rule 7). Both placements satisfy rules 1, 3, 7; rule 4 decides: inside `static`, the
plain `just dev-ci` that `static`, `static-windows`, `integration`, `acceptance`, `stress`,
`report` and the probe jobs all call would install the scan tools for jobs that never use them, or
`static` and `static-windows` would need a stage of their own. A separate job installs only the scan
tools and needs neither Node.js nor `npm ci`. It is also a job the issue asks for ("in a GitHub job")
and that a reader of the workflow sees. So: a new job, `security`, in `.github/workflows/ci.yml`:

- `runs-on: ubuntu-latest`; `permissions: contents: read`; `timeout-minutes: 15`, the value CI rule
  11 gives the jobs it does not name (Chief of Staff's decision; setup about 2 minutes, scans under 2
  on this machine; the first CI run's duration is checked against it, section 8).
- Steps: `actions/checkout` pinned to the SHA the other jobs use, the default depth (the export reads
  only `HEAD`), no LFS; `astral-sh/setup-uv` and `extractions/setup-just` as in `static`; no
  `setup-node`; `just dev-ci security`; `just ci-security`; an `if: always()` upload of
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
uv; no `.venv` before `just dev-ci security` creates `.venv/security/` (security group) and
`.venv/plugin-scanner/` (plugin-scanner group), both from `uv.lock`, and no main environment (the job
needs none); no `node_modules`, no `out/` (no
build runs); no semgrep login or token, no secret of any kind (the scan needs none); network only for
the setup (PyPI through the uv cache); the scans themselves make no network call (`--no-verify`,
`--metrics=off`, plugin-scanner offline, section 4.1); the export needs no LFS object (the filter is
off, section 4.6). Paths use `/` (the baseline's and the allowance file's form). A pull request's
checkout is GitHub's merge commit, so the export is the tree `main` would have after the merge.

## 5. Requirements (okfreq)

Touched:

- **SwRS-MDOKFSTUDIO-CORE-074** (the writing skill packaged as an installable agent plugin): the
  normative text and S1 add the Codex plugin manifest `.codex-plugin/plugin.json` (named, no skill
  redirect, interface fields complete, `capabilities` among `Interactive`, `Read`, `Write`, URLs
  `https://`, assets inside the repository); S2 gains the refusal rows (an interface field missing,
  a capability outside the three values, an asset path absolute, outside the repository or naming no
  file; `.vscodeignore` not excluding `.codex-plugin/**`). Tests: `test/build/test_plugin_manifests.py`
  (its `@tests_req SwRS-MDOKFSTUDIO-CORE-074#S1` header already exists; the S2 tests carry
  `#S2`).
- **SwRS-MDOKFSTUDIO-CORE-075** (one version in every manifest): S1 names `.codex-plugin/plugin.json`
  among the files and says six files, not five; the drift row covers it. Tests:
  `test/build/test_plugin_manifests.py` (`VERSIONED`) and `test/build/test_release.py` (its
  `PLUGIN_MANIFESTS` and its setup, section 4.2 item 4: the version commit holds the six files).

Not touched, and why:

- The scan job, `just security-scan`, the semgrep rules, the detect-secrets baseline, the
  plugin-scanner allowance file, Dependabot, `SECURITY.md` and `.codexignore` describe how the
  repository is checked or reported to, not what the extension or its packaging does; the same kind
  of check, `just audit` and `check-no-merge-commits`, has no SwRS either. The "Privacy" section
  states what the code already does (section 3) and adds no behaviour. The reworded lines change no
  behaviour: two in skill scripts under `.agents/` that carry no marker, one comment in
  `src/page/modules/vegaPreview.ts`, and two test constants renamed with the same meaning (their
  files' `@tests_req` markers stay as they are).

After the change: `just requirements-update`, its generated files committed, a dated entry in
`requirements/tiers/log.md`, and `okfreq validate --check-links --project-root .` with CI's okfreq
before the PR opens. The PR body's Tests section lists CORE-074 and CORE-075 with their files.

## 6. Commits and the pull request

- Commit types per `.agents/guidelines/git-commit-message.guidelines.md`, and no scope on any of these
  (`.agents/guidelines/git-commit-allowed-scopes.md`: scopes only on `fix` and `feat`, never on
  `build` or `ci`):
  - `ci:` the workflow and the `ci-*`/`dev-ci` targets;
  - `build:` the scan targets, the pins and lock, `.secrets.baseline`, `.plugin-scanner-allowed.json`,
    `.semgrepignore`, `.semgrep/` and `dependabot.yml`;
  - `docs:` `SECURITY.md`, and the reworded comment of `src/page/modules/vegaPreview.ts` (a comment
    only, no code change);
  - `test:` the reworded `vscode-ui.test.mjs`, the two renamed constants of
    `test/security/readOnlyRoot.requirements.test.ts` and `test/session/readOnlyImages.test.ts`, the
    `nosemgrep` comments and the new tests;
  - `qa.mjs` is a QA script, not a test: the Driver picks its commit type under the commit guideline,
    as for the Codex manifest with its SwRS change in one commit.
- No `feat` or `fix` is expected, so no `CHANGELOG.md` line; if a commit is one, its line follows
  `.agents/guidelines/pull-request.guidelines.md` ("CHANGELOG line", with `issue #556`).
- The PR follows `.github/PULL_REQUEST_TEMPLATE.md`; its Summary ends with `Fixes #556`
  (pull-request guidelines, "GitHub issues"). The body lists, under "Autonomous decisions", the
  choices this specification leaves to the Driver (semgrep rule set, screenshots chosen, capabilities
  values, the allowed entries of `.secrets.baseline` and of `.plugin-scanner-allowed.json` with their
  reasons, the `nosemgrep` lines with their reasons, the reworded texts), says the offline proof
  covers only proxy-honouring clients (section 4.1), says why plugin-scanner has its own environment
  (section 3), quotes the "Privacy" section, and names the owner actions in the repository settings:
  turn on private vulnerability reporting (`SECURITY.md` points to it, sec-scan-ci-Q5), Dependabot
  security updates, and secret scanning with push protection (it covers the history and the pushes,
  which the job does not read); and add `security` to branch protection only if the owner protects
  jobs by name (the `checks` aggregate already covers it).
- When the PR is linked, the issue comment's last line ("the pull request will be linked here") is
  kept by a reply on #556 naming the PR, posted only with text the owner approved (the steering
  session's part, not the Driver's).

## 7. Order of work

1. `just dev` in the worktree; the lock and scanner check (4.1) and the baselines of the three tools
   on `main`, recorded.
2. The findings (4.2) and the manifest validation (4.3), with CORE-074/075.
3. The tools, targets and job (4.4 to 4.8), how-we-test, AGENTS.md, CONTRIBUTING.md.
4. `just ci-security` green on the branch; `just preflight` (the completion gate; on Windows its static
   stages, CI runs the others).

## 8. Proof (the evidence the Verifier checks)

Each line of the comment on #556 maps to a proof: the HOL fixes (items 4, 6, 7, 8); `SECURITY.md`
and Privacy (item 8); the false positives reworded with the tests unchanged in effect (items 4, 5);
the pinned offline job runnable through `just` with detect-secrets, semgrep, the manifest check
(`test_plugin_manifests.py`, run by `just security-scan` and so by the `security` job) and
plugin-scanner with its allowance list (items 1 to 3, 6, 10, 11 to 13); files, not history (section
2, item 1); high and critical blocking, the rest reported (items 1, 2).

Locally, on the head under test (Windows, this machine):

1. `just ci-security` prints one line per tool (with its version) and `ci-security: passed`, exit 0;
   the reports are in `out/reports/security/`; `git status` shows no change (the committed
   `.secrets.baseline` is not rewritten). The export's `images/logo.png` is an LFS pointer;
   `out/security/tree/.venv` does not exist; the semgrep line gives a file count above zero, and its
   report's scanned paths include `test/` files. The manifest check line says passed. The
   plugin-scanner line shows four allowed high
   findings, no blocking one and no stale allowance: an allowed plugin-scanner finding leaves the
   verdict passed.
2. **Red on a planted high finding**, each tool on its own, in a scratch clone or worktree of the head
   with one throwaway commit (never pushed):
   - a JavaScript file calling `eval(` under `scripts/`, a folder both semgrep and plugin-scanner
     read: the summary names the planted file under the semgrep line (`ERROR`) and under the
     plugin-scanner line (`DANGEROUS_DYNAMIC_EXECUTION`, high, not allowed);
   - the same call in a file under `test/`: semgrep `ERROR` (the default list no longer applies);
   - a file holding a generated credential-shaped string (`"ghp_"` followed by 36 random
     alphanumerics): detect-secrets "GitHub Token" (and plugin-scanner `HARDCODED_SECRET`).
   Each run ends `ci-security: FAILED`, exit non-zero, and the summary names the planted file and
   rule or type under every tool that found it. A planted `WARNING`-only semgrep finding (or a `low`
   plugin-scanner finding) leaves the verdict `passed` and is counted in the report. An allowed
   baseline entry moved to another line by an inserted line stays allowed. Removing one entry of
   `.plugin-scanner-allowed.json` turns the run red on that file; adding an entry for a file with no
   finding prints it as stale and leaves the verdict `passed`.
3. **Offline:** `just ci-security` with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` set to
   `http://127.0.0.1:9` and `NO_PROXY` empty gives the same verdict and counts as item 1, with no
   network error in its output. It proves only that no proxy-honouring client reaches the network
   (section 4.1).
4. **plugin-scanner at the head** (its report from item 1): none of the HOL findings (no
   `HARDCODED_SECRET` anywhere, so none in `vscode-ui.test.mjs` nor in the two renamed constants; no
   `DANGEROUS_DYNAMIC_EXECUTION` in `qa.mjs` nor in `src/page/modules/vegaPreview.ts`; no
   `SECURITY_MD_MISSING`, no `DEPENDABOT_MISSING`, no `CODEXIGNORE_MISSING`, no
   `PLUGIN_JSON_INTERFACE_*`). Its `high` and `critical` findings are exactly the four allowed
   file and rule pairs of section 4.6, item 3 (`esbuild.mjs`, `test/build/test_workflows.py`,
   `test/page/modules/vegaChart.test.ts`, `test/visual/capture_final_checks.py`, all
   `DANGEROUS_DYNAMIC_EXECUTION`), and the summary says `passed`. The Codex target is scanned (not in
   `skippedTargets`) and reports neither `CODEXIGNORE_MISSING` nor `PLUGIN_JSON_INTERFACE_*` (on
   `main` those checks did not run, section 3). detect-secrets at the head reports 11 allowed and 0
   new (or the count the Driver lists, section 4.6, item 1).
5. `node --test .agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs` passes with
   the same number of tests before and after; `git diff` of that file changes no assertion. The same
   holds for `test/security/readOnlyRoot.requirements.test.ts` and
   `test/session/readOnlyImages.test.ts` under the project's test runner: same number of tests, the
   diff a rename of the constant and its value only.
6. `just release-tests` (and so `just check`) passes, with the new manifest tests reading
   `.codex-plugin/plugin.json`, `.vscodeignore` and `scripts/version.py` from the repository as they
   ship; each refusal test fails when its guard is removed. The unit tests of
   `scripts/security_scan_summary.py` (section 4.7) pass.
7. `just package`, run after `just ci-security` (so `out/security/` exists), builds a VSIX whose file
   list holds none of `.codex-plugin/`, `.codexignore`, `.semgrep/`, `.semgrepignore`,
   `.secrets.baseline`, `.plugin-scanner-allowed.json`, `out/security/` or `.venv/`.
8. `SECURITY.md` names GitHub private vulnerability reporting and has a "Privacy" heading; the
   manifest's `privacyPolicyURL` anchor and `termsOfServiceURL` point to files and a heading that
   exist at the head.
9. `just requirements-lint` and `just preflight` pass.
10. **Environments** (round-3 decision): after `just dev`, then `just release-tests` (a syncing
    `uv run` of the main environment), `uv pip list --python .venv` shows neither semgrep,
    detect-secrets nor plugin-scanner; `uv pip check --python <env>` reports every package
    compatible in each of `.venv`, `.venv/security` and `.venv/plugin-scanner`; `just ci-security`
    then gives the same verdict and counts as item 1 (the nested environments were not swapped).
    The guard test of section 4.4 passes. On a scratch copy, a failing manifest test (one interface
    field removed from `.codex-plugin/plugin.json`) turns `just ci-security` red with the manifest
    check named.

In CI (the first runs prove what the local machine cannot, below):

11. On the PR: the `security` job green, its report artifact present, `checks` green.
12. **Red in CI on a planted high finding**: a throwaway branch from the PR head with one commit adding
    a JavaScript `eval(` call under `scripts/` (no secret is pushed to the forge), run with
    `gh workflow run ci.yml --ref <branch>`: `security` red with the planted file named in its log
    under semgrep and plugin-scanner, and in its SARIF reports, `checks` red. The branch is deleted
    afterwards. The run ids go in the PR body.
13. After the merge, the `security` job green on the push to `main` (the Verifier reads that run when
    the batch is still open, otherwise the steering session does).

Host matrix: the scan target runs on two systems; one line each.

| System | Where proved |
| --- | --- |
| Windows 11, Git for Windows bash, `just security-scan` | locally (items 1 to 10) |
| Ubuntu 24.04 GitHub runner, `just ci-security` | first CI runs (items 11 to 13) |

What only the job's first CI run can prove: the Linux wheels of semgrep and of plugin-scanner's
dependencies and the detect-secrets wheel install from the lock file on the runner, in their two
nested environments, and `uv pip check` passes in both there (`dev-ci security` runs it, so the CI
log shows it); the baselines written on Windows match the findings of a Linux run (same allowed counts,
nothing new, no stale allowance: plugin-scanner's `/` paths on Linux match the same entries); the
job's duration fits `timeout-minutes: 15` with about half to spare.

What cannot be proved before the merge: the HOL registry's new grade and its "Continuous scanner CI"
signal (the registry rescans on its own schedule and its detection rule is not published); how
Dependabot's `uv` updates handle the `[tool.uv] conflicts` declaration (its first weekly run shows
it). A grouped `uv` update (minor and patch grouped, section 4.2 item 2) moves both version sets of
the seven forked packages of section 3 in one pull request; that pull request runs the `security`
job, which proves the security set still installs and scans, and `ci-static`, which proves the main
set; the reviewer checks that both sets moved in `uv.lock`.

## 9. Settled questions

**sec-scan-ci-Q8, plugin-scanner's blocking rule: settled A by the owner on 2026-12-01
(02-answers.md, series 3).** plugin-scanner 3.61.0 runs offline in the sense of section 4.1 and
reports 8 high findings on `main` (section 3). Section 4.2 rewords four of them away
(`vscode-ui.test.mjs`, the comment of `vegaPreview.ts`, the two `SECRET` constants); the other four
(`esbuild.mjs` and the three test files) are allowed in `.plugin-scanner-allowed.json` with their
reasons (section 4.6, item 3); the summary script blocks on any other `high` or `critical` finding
(section 4.7). The options not chosen, for the record: B, the four files in `[scanner] ignore_paths`
of a `.plugin-scanner.toml` (hides every rule for those files, and the glob must list `\` and `/`
forms); C, plugin-scanner reported only, never blocking; D, plugin-scanner out of the job.

Settled by the owner on 2026-12-01 (02-answers.md, series 2):

- sec-scan-ci-Q5: reports go to GitHub private vulnerability reporting (section 4.2, item 1; owner
  action in section 6).
- sec-scan-ci-Q6: terms → `LICENSE` on GitHub; privacy → the "Privacy" section of `SECURITY.md`
  (section 4.2, items 1 and 4).
- sec-scan-ci-Q7: detect-secrets from PyPI, pinned by `uv.lock`, in place of gitleaks (sections 3,
  4.5 to 4.8, 8); the git history is left to GitHub secret scanning (section 2).

No question is open. One fact found in this revision goes against the round-2 premise and is
reported to the steering session rather than decided here: plugin-scanner 3.61.0 and semgrep 1.187.0
do not resolve into one environment (section 3); this specification keeps both pins, each
conflicting group in its own lock-pinned environment nested in `.venv/` (sections 3, 4.4, 4.5;
round-3 decision for `.venv/security/`). If the steering session refuses that, the stop rule of
section 4.1, item 3 applies as written.
