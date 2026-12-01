# Fix the HOL scan findings and add a security scan job

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/556

Short name: `sec-scan-ci`. Repository: `gsemet/markdown-okf-schema-studio`, written against `main`
860e9424 (it differs from 011f0f5e, where the scan and the files below were read, only in
`requirements/tiers/log.md` and one DIAG SwRS: every line cited below holds). The project's rules
rank above this specification: `AGENTS.md`, `.agents/constitution.md`,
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
2. A CI scan with generic offline tools, pinned, also runnable locally through `just`: detect-secrets
   (secrets; the owner's choice in sec-scan-ci-Q7, in place of the gitleaks named in sec-scan-ci-Q2),
   semgrep (dynamic execution and similar rules), a manifest validation, Dependabot; HOL's own scanner
   only if it installs and runs as an offline CLI (sec-scan-ci-Q2).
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
- A scan of the git history in the job: detect-secrets reads files, not history (section 3). The job
  scans the committed tree of the head under test on every pull request and every push to `main`;
  history and pushes are GitHub secret scanning's part (owner action above). The history was clean on
  011f0f5e (section 3).
- Moving `just audit` or `just security` out of `ci-static`: they stay where they are.
- Re-scanning on the HOL registry: the registry rescans on its own schedule; the new grade is not
  part of the proof (section 8, "What cannot be proved before the merge").

## 3. What the scanner reads (facts found while writing this specification)

HOL's scanner is published on PyPI as `plugin-scanner` (Apache-2.0; the old name
`codex-plugin-scanner` is now a 2.0.x compatibility alias; HOL ran 3.24.2, the latest on 2026-12-01 is
3.61.0). Its console script is `plugin-scanner`; `plugin-scanner scan . --fail-on-severity high` and
`--format sarif|json --output <file>` exist; network use is opt-in (`verify --online`,
`submit --online`); Cisco analysers are an optional extra. Read in the wheels of 3.24.2 and 3.61.0,
and 3.61.0 run once (last bullets):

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
- `DANGEROUS_DYNAMIC_EXECUTION` in 3.24.2 matches `\beval\s*\(` or `new\s+Function\s*\(`:
  `page.$$eval(` at line 191 of `.agents/skills/markdown-studio-exploratory-qa-claude/scripts/qa.mjs`
  (`$` is not a word character, so `\b` holds before `eval`). 3.61.0 matches a direct call only
  (`(?<![\w$.#])eval\s*(?:\?\.)?\s*\(`, so `$$eval` and `x.eval(` no longer match) and still
  `new\s+Function\s*\(`, as plain text (comments included) in `.py`, `.js`, `.ts`, `.jsx`, `.tsx`,
  `.mjs`, `.cjs` files outside `node_modules`, `.git`, `dist`, `.next`, `coverage`, `__pycache__`,
  `.venv`, `venv`.
- `DEPENDABOT_MISSING` wants `.github/dependabot.yml` with a `github-actions` entry (otherwise
  `DEPENDABOT_GITHUB_ACTIONS_MISSING`); `CODEXIGNORE_MISSING` wants `.codexignore` at the root.
- The scanner skips `node_modules`, `.git`, `.venv`, `dist`, `coverage`, `__pycache__`, but not
  `out/`.
- "Continuous scanner CI not detected" is computed by the registry, not by the package: its rule is
  not known.
- **3.61.0 run** (`plugin-scanner scan <export> --format json`, on the pointer export of 860e9424
  described below, with the proxy variables of section 4.1 pointing to a dead port; exit 0, as no
  `--fail-on-severity` was given): grade C, 8 high and 3 low.
  - High, `HARDCODED_SECRET`: `vscode-ui.test.mjs` line 55 (the HOL finding), and the two
    `const SECRET = "PRIVATE-KEY-MATERIAL";` test constants of
    `test/security/readOnlyRoot.requirements.test.ts` (16) and `test/session/readOnlyImages.test.ts`
    (17).
  - High, `DANGEROUS_DYNAMIC_EXECUTION`, five files: `esbuild.mjs` (line 86, a `new Function(...)` that
    loads the bundled page assets at build time); `src/page/modules/vegaPreview.ts` (line 4, the
    words "no eval (see" in a comment); `test/build/test_workflows.py` (802);
    `test/page/modules/vegaChart.test.ts` (83); `test/visual/capture_final_checks.py` (573, a
    `new Function` in a script run in the page). `qa.mjs`'s `$$eval` is no longer reported.
  - Low: `DEPENDABOT_MISSING` (two), `SECURITY_MD_MISSING`.
  - No `CODEXIGNORE_MISSING` and no `PLUGIN_JSON_INTERFACE_*`: the Codex target of the marketplace is
    skipped ("local plugin manifest not found": there is no `.codex-plugin/plugin.json`); those checks
    run once the manifest exists.
  - Its code-quality findings carry no line number and `\` paths on Windows; its secret findings carry
    a line and `/` paths.
- Suppression in 3.61.0 is coarse: a whole rule (`[rules] disabled` in `.plugin-scanner.toml`, or a
  `--baseline` file of rule ids), or a path glob (`[scanner] ignore_paths`, `fnmatch` on the finding's
  path as reported, which hides every rule for that file). There is no line-level comment.

**detect-secrets** (Yelp, PyPI, Apache-2.0): 1.5.0 is the latest (2024-05-06), one pure-Python wheel
(`py3-none-any`), dependencies `pyyaml` and `requests`; it resolves with `semgrep==1.187.0` for
Python 3.12 (`uv pip compile`). Run with `uvx` on this machine, on a pointer export of `main` 860e9424
(`git archive` with the LFS filter off, below and section 4.6):

- `git archive` runs the LFS smudge filter on this machine: Git for Windows sets `filter.lfs.smudge`,
  `filter.lfs.process` and `filter.lfs.required=true` in its system gitconfig, and
  `git archive 860e9424 images/logo.png` gives the PNG. With
  `git -c filter.lfs.smudge= -c filter.lfs.process= -c filter.lfs.required=false archive ...`, or with
  `GIT_LFS_SKIP_SMUDGE=1`, it gives the pointer text (both checked). The tree has 307 LFS files. The CI
  checkout fetches no LFS object, so an export that smudges would download them or fail there.
- `detect-secrets scan --all-files --no-verify`, run from inside the pointer export, takes about 13
  seconds and finds 13 strings in 8 files (recounted on the pointer export: the pointers'
  `oid sha256:` lines add none), all false positives: hex digests and commit SHAs in
  `guidelines.lock.json` (lines 16, 23), `test/build/perf547ThreadIndex.test.ts` (24, 26, 27),
  `test/core/preview/commentStyles.test.ts` (17), `test/site/poGallery.test.ts` (37),
  `test/site/reviewIndexText.test.ts` (6); three "Base64 High Entropy String" in the
  `previous-campaigns` front matter line of
  `.agents/skills/markdown-studio-exploratory-qa-claude/SKILL.md` (line 8); the test constant
  `const SECRET = "PRIVATE-KEY-MATERIAL";` in `test/security/readOnlyRoot.requirements.test.ts` (16) and
  `test/session/readOnlyImages.test.ts` (17) ("Secret Keyword").
- `scan --baseline <file>` skips as a target only the file it names, as a path from the working
  folder. Run from inside the export with the export's own `.secrets.baseline`, it reports the same 13
  strings and does not read the baseline as a target. Run with a copy outside the export, it also
  scans the export's `.secrets.baseline` and reports 37: 24 more, all in that file (its hashed secrets
  are quoted hex strings). Every run would then add the previous run's hashes: no allowance can
  close it.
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

semgrep 1.187.0 (PyPI, LGPL-2.1-or-later, still the latest on 2026-12-01) ships `win_amd64` and
`manylinux_2_34_x86_64` wheels. `src/` at 860e9424 has no telemetry and no network call (`git grep`
for `fetch(`, `telemetry`, `https.request`, `net.connect`, `XMLHttpRequest`, `WebSocket(`: none; its
URLs are XML namespaces and a Vega schema).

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

The Driver installs the pinned `plugin-scanner` (section 4.5) and runs, on `main` before any change,
`plugin-scanner scan <export> --format json` where `<export>` is the committed tree (section 4.6),
twice: once normally, once with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` set to
`http://127.0.0.1:9` and `NO_PROXY` empty. The proxy variables reach only a client that honours
them (Python `requests` and `urllib`, uv); a direct socket call would bypass them. It is the offline
check this specification can ask for without a network sandbox, and the PR body says it is limited
in that way. It is an offline CLI when:

- it installs from the lock file (it resolves with the project's other groups, or in its own group
  declared in `[tool.uv] conflicts`), on Windows and Linux;
- both runs exit the same way and give the same findings, with no network error in the output;
- `scan` sends nothing (no `submit`, no `--online`, no Cisco extra).

The Driver writes the result in the PR body (Test plan): the version, the two runs, and the list of
findings of the baseline against [intake/hol-scan.md](intake/hol-scan.md).

Section 3 shows what to expect from 3.61.0: offline in that sense, and 8 high findings on `main`, of
which only one is a HOL finding this specification fixes in section 4.2.

- **Offline:** it is the third tool of the scan (section 4.6), with the blocking rule section 9
  settles (sec-scan-ci-Q8); its 8 high findings on `main` are handled as section 9 says.
- **Not offline, or not installable:** it is left out of the scan and of the lock file. The Driver runs
  it once by hand at the head of the branch (`uvx --from plugin-scanner==<version> plugin-scanner
  scan ...`) to show that the HOL findings are gone, puts that output in the PR body, and the PR body
  says the job holds detect-secrets, semgrep and the manifest validation only, and that the
  registry's "Continuous scanner CI" signal may stay. That `uvx` run is a one-time manual check at the
  branch head: it is never part of `just security-scan`, `just ci-security` or the lock file. No other
  tool replaces it.
- If the baseline reports the interface findings on another file than `.codex-plugin/plugin.json`,
  the Driver stops and reports to the steering session before choosing a manifest (section 4.2).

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
   marketplace entry); `capabilities` naming what the skill does (for example `["skills"]`, the
   Driver checks the values the Codex plugin reference allows); `websiteURL` the repository URL;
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
     matched element, an empty array when none match). No other `$$eval` or `$eval` is left in
     `.agents/` and `skills/`, where HOL looked (the Driver greps; any other match there is treated the
     same way). `page.$$eval` in `test/page/frameReadsInChromium.test.ts` (lines 193, 239, 343) stays:
     semgrep's AST rules do not match it and plugin-scanner 3.61.0 no longer reports member calls
     (section 3). The deliberate `eval(`, `new Function(` and string `setTimeout` lines of the tests
     get a `nosemgrep` comment (section 4.6, item 2).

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
- `just dev` installs the scan tools too (the security dependency group in its `uv sync`);
  `just dev-ci security`, a new stage, installs only what `ci-security` uses: the security group, no
  `npm ci` (CI rule 4: a job sets up only what its target uses). `uv sync` is exact: every `uv sync`
  of `dev` and `dev-ci` that must keep the scan tools names the security group, or the next sync
  removes them.
- `just update` (justfile line 114: `uv sync --upgrade --group docs --group release --group
  requirements`) names the security group too, or `just security-scan` (`--no-sync`) fails after an
  update. The three lines to change are in `dev` (35), `dev-ci` (52) and `update` (114).
- `just release-tests` runs a fixed list of pytest files (justfile line 215): the test file of the
  summary script (section 4.7) is added to it, so `just check` and `ci-static` run it.
- `just preflight` runs `just ci-security` right after `just ci-static`, before the Windows early exit,
  so it runs on Windows too (CI rule 7). `test_preflight_skips_only_the_stages_that_need_linux_or_macos_on_windows`
  is updated for it.
- `AGENTS.md` ("Main targets", the CI jobs line) and CONTRIBUTING.md name `just security-scan` and the
  `security` job.

### 4.5 Tools and pins

Every scan tool comes from PyPI, at an exact version in a new dependency group of `pyproject.toml`,
locked in `uv.lock` (constitution, section 5), run with `uv run --no-sync`. Nothing is downloaded
outside the lock file and nothing found on `PATH` is used.

- **detect-secrets**: `detect-secrets==1.5.0` (or the latest at implementation time) in the group,
  for example `security = ["detect-secrets==1.5.0", "semgrep==1.187.0"]`. Always run with
  `--no-verify` (section 3: without it, some plugins call their service).
- **semgrep**: exact version in the same group (1.187.0, the latest at implementation time). Run with
  `--metrics=off`, the repository's own rules only (no registry `p/...` config, no login),
  `SEMGREP_ENABLE_VERSION_CHECK=0`, and `--project-root . --semgrepignore-v2 --no-git-ignore`
  (section 4.6, item 2). If a later version is pinned, the Driver repeats the probes of section 3
  (default list, project root, `nosemgrep`) on it.
- **plugin-scanner**: same group, exact version, if section 4.1 says offline. If it conflicts with
  the other tools' dependencies, two groups declared in `[tool.uv] conflicts`, each synced by `dev`
  and `dev-ci security`.

### 4.6 What the scan runs

Paths in this section are relative to the repository root.

The committed tree: every tool reads an export of the tracked files of `HEAD`, extracted under
`out/security/tree/` (removed and rebuilt at each run) by

`git -c filter.lfs.smudge= -c filter.lfs.process= -c filter.lfs.required=false archive HEAD | tar -x -C out/security/tree`

so a local run does not see `out/`, `.venv/`, `node_modules/` or uncommitted files and gives the CI's
result (CI rule 2); the HOL registry also reads a clone. The `-c` options turn the LFS filter off on
every system (section 3: Git for Windows smudges by default; the CI checkout has no LFS object), so the
307 LFS files are pointer texts in the export, locally and in CI, and the export never downloads. The
summary checks it: `images/logo.png` in the export starts with
`version https://git-lfs.github.com/spec/v1`, or the scan fails. The summary line says the commit
scanned. The scanner only checks that asset files exist, so pointers are enough.

1. **detect-secrets**, run from inside the export (working folder `out/security/tree/`):
   `detect-secrets scan --all-files --no-verify --baseline .secrets.baseline`. The baseline is the
   export's own copy of the committed `.secrets.baseline`, so detect-secrets skips it as a target
   (section 3: with a copy anywhere else it scans the baseline and reports its hashes, a loop no
   allowance closes). Before the scan, the recipe copies the export's `.secrets.baseline` as exported
   to `out/reports/security/detect-secrets-allowed.json`; detect-secrets then rewrites the export's
   copy, and the recipe copies the result to `out/reports/security/detect-secrets.json` (its JSON
   report). The working tree's `.secrets.baseline` is never written.
   - `.secrets.baseline` is created on `main` by `detect-secrets scan --all-files --no-verify` run
     from inside the export (the default plugins and filters, none disabled), its paths written with
     `/`, and each result audited `"is_secret": false` (the 13 false positives of section 3, rechecked
     at the head of the branch). JSON holds no comment: the commit that adds or changes an allowed
     entry gives, for each, the file, the line and why it is not a secret, and the PR body repeats the list.
   - An allowance is one entry of the baseline: a path, a type and the hashed secret, audited
     `"is_secret": false`. Never `--exclude-files`, `--exclude-lines`, `--exclude-secrets` or a
     disabled plugin over source or tests, and no `pragma: allowlist secret` comment (one place lists
     every allowance).
   - The summary script (section 4.7) matches a finding to an allowance by path with `/` separators,
     type and hashed secret, not by line number (lines move) and not by detect-secrets' own file keys
     (they carry `\` on Windows, section 3), so Windows and Linux give the same verdict.
2. **semgrep**, run from inside the export (working folder `out/security/tree/`):
   `semgrep scan --config .semgrep/ --project-root . --semgrepignore-v2 --no-git-ignore --metrics=off`,
   JSON and SARIF reports written to `out/reports/security/`. `--project-root .` makes the export a
   project without version control, so the checkout's `.gitignore` (which ignores `out/`) is not
   applied and the export's own `.semgrepignore` is read (section 3); `--no-git-ignore` says the same to
   a reader. A committed `.semgrepignore` (root) states the scope and replaces semgrep's default list
   (which skips `test/`, `tests/`, `build/`, `dist/`, `vendor/` and `*.min.js`): every tracked file is
   in scope, `test/` and `tests/` included; any pattern it holds (none is expected) has a comment line
   saying why. The summary prints the number of files semgrep scanned (`paths.scanned` of the JSON
   report) and fails when it is zero. The rules live in `.semgrep/*.yml`, written for this repository,
   each with a severity:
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
3. **plugin-scanner** (if offline, section 4.1), run from inside the export: `plugin-scanner scan .`
   with JSON and SARIF reports written to `out/reports/security/`, and the blocking rule of section 9
   (sec-scan-ci-Q8).

### 4.7 Blocking rule (sec-scan-ci-Q3)

High and critical block; the rest is reported, as `just audit` (`--audit-level=high`) does:

| Tool | Blocks | Reported only |
| --- | --- | --- |
| detect-secrets | every finding not allowed by `.secrets.baseline`, and every entry audited `"is_secret": true` (detect-secrets has no severity; a found secret is high by nature) | the allowed findings (counted) |
| semgrep | `ERROR` | `WARNING`, `INFO` |
| plugin-scanner | `high`, `critical`, as section 9 settles | `medium`, `low`, `info` |

A small script (`scripts/security_scan_summary.py`, run with `uv run --no-sync`) reads the JSON
reports and `out/reports/security/detect-secrets-allowed.json` (the committed `.secrets.baseline` as
exported, section 4.6), prints one line per tool with its version and its counts per severity (for
detect-secrets: new, allowed; for semgrep: also the number of files scanned), and the blocking
findings (file with `/` separators, line, rule or type), and returns the verdict. Zero files scanned
by semgrep, or an export whose `images/logo.png` is not an LFS pointer, is a failure. An allowance of
the baseline that no longer matches any finding is printed as stale (reported, not blocking). It has
unit tests in `test/build/` that feed it prepared reports: a blocking finding of each tool; only
reported findings; an empty report; a missing report (= failure); a detect-secrets report with `\`
paths matched by a `/` baseline entry (allowed); the same secret on another line (still allowed); an
entry audited `true` (blocks); a semgrep report with zero scanned files (failure). The test file is
added to `just release-tests` (section 4.4). Every tool runs even when an earlier one failed, so one
run reports all (as `ci-visual` does).

### 4.8 The CI job

The guideline settles the shape: the workflow only provides a machine and calls `just dev-ci <stage>`
then one `just ci-<name>` (CI rules 1 and 3), the job installs only what its target uses (rule 4),
jobs are independent (rule 5), the aggregate `checks` needs every gating job (rule 6), preflight runs
the same targets (rule 7). Both placements satisfy rules 1, 3, 7; rule 4 decides: inside `static`, the
plain `just dev-ci` that `static`, `static-windows`, `integration`, `acceptance`, `stress`,
`report` and the probe jobs all call would install semgrep and detect-secrets for jobs that never use
them, or `static` and `static-windows` would need a stage of their own. A separate job installs only
the scan tools and needs neither Node.js nor `npm ci`. It is also a job the issue asks for ("in a
GitHub job") and that a reader of the workflow sees. So: a new job, `security`, in
`.github/workflows/ci.yml`:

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
uv; no `.venv`, no `node_modules`, no `out/` (no build runs); no semgrep login or token, no secret of
any kind (the scan needs none); network only for the setup (PyPI through the uv cache); the scans
themselves make no network call (`--no-verify`, `--metrics=off`, plugin-scanner offline); the export
needs no LFS object (the filter is off, section 4.6). Paths use `/` (the baseline's form). A pull
request's checkout is GitHub's merge commit, so the export is the tree `main` would have after the
merge.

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
  `test/build/test_plugin_manifests.py` (`VERSIONED`) and `test/build/test_release.py` (its
  `PLUGIN_MANIFESTS` and its setup, section 4.2 item 4: the version commit holds the six files).

Not touched, and why:

- The scan job, `just security-scan`, the semgrep rules, the detect-secrets baseline, Dependabot,
  `SECURITY.md` and `.codexignore` describe how the repository is checked or reported to, not what
  the extension or its packaging does; the same kind of check, `just audit` and
  `check-no-merge-commits`, has no SwRS either. The "Privacy" section states what the code already
  does (section 3) and adds no behaviour. The two reworded lines are in skill scripts under `.agents/`
  that carry no marker and produce no shipped behaviour.

After the change: `just requirements-update`, its generated files committed, a dated entry in
`requirements/tiers/log.md`, and `okfreq validate --check-links --project-root .` with CI's okfreq
before the PR opens. The PR body's Tests section lists CORE-074 and CORE-075 with their files.

## 6. Commits and the pull request

- Commit types per `.agents/guidelines/git-commit-message.guidelines.md`: `ci:` for the workflow and
  the `ci-*`/`dev-ci` targets, `build:` for the scan targets, pins, `.secrets.baseline`,
  `.semgrepignore`, `.semgrep/` and `dependabot.yml`, `docs:` for `SECURITY.md`, `test:` for the
  reworded `vscode-ui.test.mjs`, the `nosemgrep` comments and the new tests. `qa.mjs` is a QA script,
  not a test: the Driver picks its commit type under the commit guideline, as for the Codex manifest
  with its SwRS change in one commit.
  No scope on `build` or `ci`.
- No `feat` or `fix` is expected, so no `CHANGELOG.md` line; if a commit is one, its line follows
  `.agents/guidelines/pull-request.guidelines.md` ("CHANGELOG line", with `issue #556`).
- The PR follows `.github/PULL_REQUEST_TEMPLATE.md`; its Summary ends with `Fixes #556`
  (pull-request guidelines, "GitHub issues"). The body lists, under "Autonomous decisions", the
  choices this specification leaves to the Driver (semgrep rule set, screenshots chosen, capabilities
  values, the allowed entries of `.secrets.baseline` with their reasons, the `nosemgrep` lines with
  their reasons), says the offline proof covers only proxy-honouring clients (section 4.1), quotes
  the "Privacy" section, and names the owner actions in the repository settings: turn on private vulnerability
  reporting (`SECURITY.md` points to it, sec-scan-ci-Q5), Dependabot security updates, and secret
  scanning with push protection (it covers the history and the pushes, which the job does not read);
  and add `security` to branch protection only if the owner protects jobs by name (the `checks`
  aggregate already covers it).

## 7. Order of work

1. `just dev` in the worktree; the scanner check (4.1) and the baselines of the three tools on `main`,
   recorded.
2. The findings (4.2) and the manifest validation (4.3), with CORE-074/075.
3. The tools, targets and job (4.4 to 4.8), how-we-test, AGENTS.md, CONTRIBUTING.md.
4. `just ci-security` green on the branch; `just preflight` (the completion gate; on Windows its static
   stages, CI runs the others).

## 8. Proof (the evidence the Verifier checks)

Locally, on the head under test (Windows, this machine):

1. `just ci-security` prints one line per tool (with its version) and `ci-security: passed`, exit 0;
   the reports are in `out/reports/security/`; `git status` shows no change (the committed
   `.secrets.baseline` is not rewritten). The export's `images/logo.png` is an LFS pointer; the
   semgrep line gives a file count above zero, and its report's scanned paths include `test/` files.
2. **Red on a planted high finding**, each tool on its own, in a scratch clone or worktree of the head
   with one throwaway commit (never pushed): a JavaScript file calling `eval(` under `scripts/`, a
   folder both semgrep and plugin-scanner read (semgrep `ERROR`, and plugin-scanner
   `DANGEROUS_DYNAMIC_EXECUTION` if present); the same call in a file under `test/` (semgrep `ERROR`:
   the default list no longer applies); a file holding a generated
   credential-shaped string (`"ghp_"` followed by 36 random alphanumerics, detect-secrets "GitHub
   Token"). Each run ends `ci-security: FAILED`, exit non-zero, and the summary names the planted
   file and rule or type. A planted `WARNING`-only semgrep finding (or a `low` plugin-scanner
   finding) leaves the verdict `passed` and is counted in the report. An allowed baseline entry moved
   to another line by an inserted line stays allowed.
3. **Offline:** `just ci-security` with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` set to
   `http://127.0.0.1:9` and `NO_PROXY` empty gives the same verdict and counts as item 1, with no
   network error in its output. It proves only that no proxy-honouring client reaches the network
   (section 4.1).
4. `plugin-scanner` (in the job, or by hand per 4.1) on the head: none of the HOL findings (no
   `HARDCODED_SECRET` in `vscode-ui.test.mjs`, no `DANGEROUS_DYNAMIC_EXECUTION` in `qa.mjs`, no
   `SECURITY_MD_MISSING`, no `DEPENDABOT_MISSING`, no `CODEXIGNORE_MISSING`, no
   `PLUGIN_JSON_INTERFACE_*`), and the other high findings of section 3 handled as section 9 settles.
   The baseline of step 1 of section 7 shows the findings it reports on `main`; with 3.61.0,
   `CODEXIGNORE_MISSING` and `PLUGIN_JSON_INTERFACE_*` are not among them (section 3: the Codex
   target is skipped until `.codex-plugin/plugin.json` exists), so at the head the Driver shows that
   the Codex target is scanned (not in `skippedTargets`) and reports neither.
5. `node --test .agents/skills/markdown-studio-exploratory-qa/scripts/vscode-ui.test.mjs` passes with
   the same number of tests before and after; `git diff` of that file changes no assertion.
6. `just release-tests` (and so `just check`) passes, with the new manifest tests reading
   `.codex-plugin/plugin.json`, `.vscodeignore` and `scripts/version.py` from the repository as they
   ship; each refusal test fails when its guard is removed. The unit tests of
   `scripts/security_scan_summary.py` (section 4.7) pass.
7. `just package` builds a VSIX whose file list holds none of `.codex-plugin/`, `.codexignore`,
   `.semgrep/`, `.semgrepignore`, `.secrets.baseline`, nor the plugin-scanner allowance or config
   file if section 9 adds one.
8. `SECURITY.md` names GitHub private vulnerability reporting and has a "Privacy" heading; the
   manifest's `privacyPolicyURL` anchor and `termsOfServiceURL` point to files and a heading that
   exist at the head.
9. `just requirements-lint` and `just preflight` pass.

In CI (the first runs prove what the local machine cannot, below):

10. On the PR: the `security` job green, its report artifact present, `checks` green.
11. **Red in CI on a planted high finding**: a throwaway branch from the PR head with one commit adding
    a JavaScript `eval(` call under `scripts/` (no secret is pushed to the forge), run with `gh workflow run ci.yml
    --ref <branch>`: `security` red with the planted file named in its log and its SARIF, `checks`
    red. The branch is deleted afterwards. The run ids go in the PR body.
12. After the merge, the `security` job green on the push to `main` (the Verifier reads that run when
    the batch is still open, otherwise the steering session does).

Host matrix: the scan target runs on two systems; one line each.

| System | Where proved |
| --- | --- |
| Windows 11, Git for Windows bash, `just security-scan` | locally (items 1 to 9) |
| Ubuntu 24.04 GitHub runner, `just ci-security` | first CI runs (items 10 to 12) |

What only the job's first CI run can prove: the Linux wheels of semgrep (and plugin-scanner) and the
detect-secrets wheel install from the lock file on the runner; the baseline written on Windows
matches the findings of a Linux run (same allowed count, nothing new); the job's duration fits
`timeout-minutes: 15` with about half to spare.

What cannot be proved before the merge: the HOL registry's new grade and its "Continuous scanner CI"
signal (the registry rescans on its own schedule and its detection rule is not published).

## 9. Settled questions

**sec-scan-ci-Q8, plugin-scanner's blocking rule: settled A by the owner on 2026-12-01 (02-answers.md, series 3).** Found in this revision
(section 3): plugin-scanner 3.61.0 runs offline in the sense of section 4.1 and reports 8 high findings
on `main`. Section 4.2 fixes one (`vscode-ui.test.mjs`). The other seven: two `HARDCODED_SECRET` on the
`const SECRET = "PRIVATE-KEY-MATERIAL";` test constants; `DANGEROUS_DYNAMIC_EXECUTION` on a comment
of `src/page/modules/vegaPreview.ts` (line 4), on `esbuild.mjs` (build-time `new Function`), and on
three deliberate test lines (`test/build/test_workflows.py`, `test/page/modules/vegaChart.test.ts`,
`test/visual/capture_final_checks.py`). Its suppression is per rule or per path glob, with no line
comment, and its code-quality paths carry `\` on Windows. With `--fail-on-severity high`, the job is
red on `main` unless they are handled. Options:

- **A (recommended).** It joins the job without `--fail-on-severity`; the summary script judges its
  JSON like detect-secrets. It blocks on `high` and `critical` except the allowances of a committed
  file (for example `.plugin-scanner-allowed.json`: file with `/` separators, rule id, reason; one
  place lists every allowance, the PR body repeats it; a stale allowance is reported). The comment of
  `vegaPreview.ts` and the two `SECRET` constants are reworded so no scanner matches them, the tests
  unchanged in effect (as `vscode-ui.test.mjs`; the two constants are also two of the 13 detect-secrets
  allowances, which may then drop to 11). The four deliberate dynamic executions (`esbuild.mjs` and the
  three test files) are allowed with their reasons. The allowance is per file: a new `eval(` in one of
  those four files would pass this tool, but semgrep still blocks it at line level.
- **B.** The same four files in `[scanner] ignore_paths` of a committed `.plugin-scanner.toml`: no
  summary logic, but every rule is hidden for those files, and the glob is matched against `\` paths
  on Windows and `/` paths on Linux, so both forms must be listed (CI rule 2).
- **C.** It joins the job as reported only: it never blocks. This departs from sec-scan-ci-Q3 for
  this tool.
- **D.** It stays out of the job (section 4.1, second branch): a one-time manual run in the PR body,
  and the registry's "Continuous scanner CI" signal may stay.

Sections 4.6 to 4.8 and 8 apply option A. No question is open.

Settled by the owner on 2026-12-01 (02-answers.md, series 2):

- sec-scan-ci-Q5: reports go to GitHub private vulnerability reporting (section 4.2, item 1; owner
  action in section 6).
- sec-scan-ci-Q6: terms → `LICENSE` on GitHub; privacy → the "Privacy" section of `SECURITY.md`
  (section 4.2, items 1 and 4).
- sec-scan-ci-Q7: detect-secrets from PyPI, pinned by `uv.lock`, in place of gitleaks (sections 3,
  4.5 to 4.8, 8); the git history is left to GitHub secret scanning (section 2).
