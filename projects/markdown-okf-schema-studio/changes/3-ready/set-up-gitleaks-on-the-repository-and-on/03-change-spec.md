# Run gitleaks on the committed files, the bundles and the VSIX

Short name: `gitleaks`. Repository: `gsemet/markdown-okf-schema-studio`, written against `main`
8d44f0bf ("chore: version 1.15.1"), which holds the merged guard of the CR
"open-vsx-refuses-the-vsix-a-firebase-key" (193e5d51, "build: scan the packaged VSIX for secrets
before publishing", SwRS-MDOKFSTUDIO-TRUST-093). The project's rules rank above this
specification: `AGENTS.md`, `.agents/constitution.md`, `.agents/guidelines/ci.guidelines.md` (cited
as "CI rule N"), `.agents/guidelines/release-process.guidelines.md`, the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"). When this text and a rule conflict, the rule wins and the conflict is reported.

This CR has no `01-intent.md` and no `02-answers.md`: no grill answer exists. The only decisions
here are the owner's own words in [intake/request.md](intake/request.md) (2026-12-02), cited as
R1 to R5 below. Every choice the request leaves open is a question of section 8, never a decision;
where section 5 needs one, it gives the recommended answer marked "pending Qn", and the whole
section follows the answer the Chief of Staff brings back.

No file of this CR, and no file the change adds, holds a real key: tests build their keys at run
time, as `test/build/test_package_secret_scan.py` does.

## 1. Goal

Open VSX refused v1.14.0 for a public Firebase key that the bundler had inlined from
`node_modules` into `out/bundle/excalidrawPreview.js` (rule `gcp-api-key`, a gitleaks rule id).
The existing security scan never saw it: it reads only the committed files of `HEAD`. The owner
wants gitleaks itself in the project's security scan, on what ships, so such a finding stops the
release before the tag:

- R1: gitleaks runs locally (in `just security-scan` or a target of its own, in `just check` or
  `just preflight` as the project's rules say) and in CI (the `security` job), pinned and offline
  like detect-secrets, semgrep and plugin-scanner.
- R2: it scans what ships, not only the repository: the built bundles (`out/bundle/`), the unpacked
  VSIX that `just package` makes, and the committed files.
- R3: a config (`.gitleaks.toml` or equivalent) holds the project's allowances, each with file,
  rule and reason, the way `.plugin-scanner-allowed.json` and `.secrets.baseline` do; a run over
  the release's VSIX in the release check stops the release before the tag on a finding.
- R4: the change says whether gitleaks replaces the guard of SwRS-MDOKFSTUDIO-TRUST-093
  (`scripts/package_secret_scan.py`) or the guard stays as a fast pre-check, and why; it starts
  from that CR's merged state.
- R5: the gitleaks binary is pinned by a lock file or a checksum on Windows and Linux, installed by
  `just dev` (no global install), and its CI cost is known.

## 2. Out of scope

- The git history. The request names the committed files (of `HEAD`, as the other scanners read
  them); GitHub secret scanning, enabled on the repository, covers the history. For the record, a
  history scan today finds 13 `generic-api-key` hits, all in past versions of `.secrets.baseline`
  (section 3.4).
- The VS Code Marketplace and Open VSX publication steps of `.github/workflows/release.yml`: they
  run after the tag; this change stops a release before it (R3). Whether the `package` job of
  `release.yml` also runs gitleaks is Q2.
- A feature clip, release notes and the writing skill `skills/writing-for-markdown-okf-schema-studio/`:
  no rendered syntax and no user-facing behaviour of the extension changes (a `build`/`ci` change;
  no `CHANGELOG.md` line).
- Any change to the extension's code in `src/`.

## 3. Facts found while writing this specification

### 3.1 The scan today

- `just security-scan` (justfile, "Security scan of the committed files of HEAD"): exports
  `git archive HEAD` into `out/security/tree` with the LFS filter off, runs detect-secrets
  (`.secrets.baseline`), semgrep (`.semgrep/`) and plugin-scanner (`.plugin-scanner-allowed.json`)
  inside it, then the manifest check, then `scripts/security_scan_summary.py`, which prints one line
  per tool, judges blocking findings and stale allowances, and gives the verdict. Reports go to
  `out/reports/security/`. It checks that each tool exists in `.venv/security` or
  `.venv/plugin-scanner` and says "run 'just dev'" otherwise.
- It is not in `just check` (AGENTS.md); `just ci-security` runs it, and `just preflight` runs
  `ci-security` on every system, Windows included.
- The `security` job of `.github/workflows/ci.yml`: `ubuntu-latest`, `timeout-minutes: 15`,
  checkout without LFS, `setup-uv`, `setup-just`, `just dev-ci security`, `just ci-security`, upload
  of `out/reports/security/`. No Node.js. On run 47632307349 (main, 2026-12-06) it took 73 s, of which
  62 s in `just ci-security`.
- The tools come from `uv.lock`: group `security` (detect-secrets 1.5.0, semgrep 1.187.0, pytest) and
  group `plugin-scanner` (plugin-scanner 3.61.0), synced by `just _security-envs` into
  `.venv/security` and `.venv/plugin-scanner`.

### 3.2 The guard of SwRS-MDOKFSTUDIO-TRUST-093

- `scripts/package_secret_scan.py` (520 lines, standard library only) applies gitleaks' own rules,
  `vendor/gitleaks/gitleaks.toml` (gitleaks v8.30.1, unedited, sha256 checked against
  `vendor/gitleaks/SOURCE.json`), minus `generic-api-key` (`SKIPPED_RULES`, whose comment says "the
  gitleaks set-up item of the planning surface revisits the choice"), plus the two token rules of
  `scripts/package-secret-rules.toml` (`openvsx-access-token`, `vsce-azure-devops-token`). It reads
  every line of every entry whatever its length or extension, allows no path and honours no
  suppression marker such as `gitleaks:allow`. Exit codes: 0 no finding, 1 a finding, 2 cannot run.
- It runs in two places: `scripts/package-extension.mjs` after `vsce package` (so in `npm run package`,
  `just package`, `just release-check` and the `package` job of `release.yml`, after the tag), and
  `test/security/builtPackage.test.ts` (scenario S4), which builds the bundles and scans the files the
  package ships, in `just check`, so in the `static` and `static-windows` jobs that `checks` and then
  `tag-release` wait for. A finding in a shipped file therefore already blocks the tag today, through
  the Python guard on the shipped files (not on the written VSIX).

### 3.3 How a release is tagged

- The tag is made by the `tag-release` job of `ci.yml`, on a push to `main` that changes the
  version, only when `checks` (which needs `static`, `static-windows`, `security`, `visual-scope`,
  `visual`, `visual-2`, `viewer-graph`, `report`) and the heavy jobs are green (CI rule 14). So a
  gitleaks finding in the `security` job of the version push stops the tag.
- `just release-check` (justfile) runs `npm ci`, the type check, the tests, `just sphinx-check` and
  `npm run package`; no CI job runs it.

### 3.4 gitleaks 8.30.1 on this repository today (scoop binary, read-only probes, redacted output)

- Committed folders at `HEAD` (`gitleaks dir` with its default config): `src`, `test`, `scripts`,
  `vendor`, `sphinx`, `docs`, `skills`, `requirements`, `.plugin-scanner-allowed.json`: no finding.
  `.secrets.baseline`: 11 `generic-api-key` findings (its `hashed_secret` values).
- `out/bundle/` of a local build older than `HEAD` (no `excalidrawPreview.js` in it): one
  `generic-api-key` finding, `plantumlPreview.js` line 352, entropy 4.16 (the obfuscated string of
  the PlantUML engine that the guard's spec already named). The CR 539 probe also named the base64
  alphabet of `drawioPreview.js` under `generic-api-key`.
- Whole history (`gitleaks git`, 917 commits): 13 `generic-api-key` findings, all in
  `.secrets.baseline`. A scan takes 2 to 3 s.
- So with the default rules, every finding today is `generic-api-key`, and none is a secret.

### 3.5 Where a pinned gitleaks binary can come from

- No gitleaks build from its authors is on PyPI or npm (checked 2026-12-06: PyPI `gitleaks`,
  `gitleaks-bin`, `gitleaks-binary` do not exist; `gitleaks-py` and npm `gitleaks` are unrelated
  projects with no binary). Constitution section 5: "Dependencies come from the official PyPI and
  npm registries and are pinned by the lock files"; CI rule 4: `just dev-ci` installs "from the
  lock files". A gitleaks binary therefore cannot be added under the rules as they are written (Q1).
- The official release v8.30.1 (2026-03-21, the tag `vendor/gitleaks/` already pins) publishes one
  archive per system and `gitleaks_8.30.1_checksums.txt`. The sha256 values read on 2026-12-06:
  - `gitleaks_8.30.1_linux_x64.tar.gz` (8,230,402 bytes):
    `551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`
  - `gitleaks_8.30.1_windows_x64.zip` (8,438,883 bytes):
    `d29144deff3a68aa93ced33dddf84b7fdc26070add4aa0f4513094c8332afc4e`
  - `gitleaks_8.30.1_darwin_arm64.tar.gz`:
    `b40ab0ae55c505963e365f271a8d3846efbc170aa17f2607f13df610a9aeb6a5`
  - `gitleaks_8.30.1_darwin_x64.tar.gz`:
    `dfe101a4db2255fc85120ac7f3d25e4342c3c20cf749f2c20a18081af1952709`
  - `gitleaks_8.30.1_linux_arm64.tar.gz`:
    `e4a487ee7ccd7d3a7f7ec08657610aa3606637dab924210b3aee62570fb4b080`
  The checksums file is not signed: the trust is in the values this change records.
- The binary embeds the same default rules as `vendor/gitleaks/gitleaks.toml` at the same tag, needs
  no network to scan, and has its own config format: `[extend] useDefault = true`, extra
  `[[rules]]`, and `[[allowlists]]` tables with `description`, `targetRules`, `paths`, `regexes`.

### 3.6 Cost

- Download: about 8 MB per system, once per machine in `just dev`, once per run in the `security`
  job unless cached. Scan: 2 to 3 s on the committed files.
- Scanning the bundles and the VSIX in the `security` job needs what that job lacks today: Node.js,
  `npm ci`, the LFS objects that the VSIX packs, the compile and bundle steps and `vsce package`
  (Q3). The `static` job, which has all of them, spends 10 s in `just dev-ci` and builds the
  bundles inside `just check`. The added time of the `security` job is to be measured (section 6).

## 4. Areas the change touches

Whatever the answers of section 8, the change touches these, read-only today:

- `justfile`: `dev` and `dev-ci security` (install), `security-scan` (run), possibly a new target
  for the shipped files; their comments.
- `scripts/security_scan_summary.py` and `test/build/test_security_scan_summary.py`: one more tool
  line, its blocking rule and its stale allowances.
- `.github/workflows/ci.yml`, job `security` (CI rules 1, 3, 4, 11), and
  `test/build/test_workflows.py` where it pins the job's steps.
- A gitleaks config and an allowance file at the repository root (R3, Q4).
- `.secrets.baseline`, `.semgrepignore`, `.plugin-scanner-allowed.json`: an entry only if a new file
  (the config, the checksum file) trips one of the other scanners.
- `AGENTS.md` ("Security scan of the committed files of HEAD (detect-secrets, semgrep,
  plugin-scanner)", `just dev`) and `CONTRIBUTING.md` (the security scan section, the
  `vendor/gitleaks/` paragraph that cites the "set-up item").
- `requirements/`: a new SwRS in scope `trust-security` with `okfreq new`, derived from
  StRS-MDOKFSTUDIO-TRUST-014, with `@implements_req` at the code that runs gitleaks and
  `@tests_req` in its tests; SwRS-MDOKFSTUDIO-TRUST-093 updated if the guard changes (Q2, Q5);
  `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `scripts/package_secret_scan.py`, `scripts/package-extension.mjs`, `test/security/builtPackage.test.ts`
  only per Q2 and Q5.

## 5. What changes, area by area (recommended answers, pending section 8)

### 5.1 The binary (pending Q1)

- A committed file records the pinned gitleaks: version `8.30.1` (the tag of
  `vendor/gitleaks/SOURCE.json`, so the binary and the vendored rules stay one version), and per
  system the archive name, its size and its sha256 from section 3.5 (linux x64, windows x64, and the
  macOS and linux arm64 archives a contributor may use, Q6). Recommended place:
  `vendor/gitleaks/SOURCE.json`, a `binaries` object next to `files`.
- A stdlib-only script (`scripts/install_gitleaks.py`, run with `uv run --no-sync python -I`)
  downloads the archive of the current system from
  `https://github.com/gitleaks/gitleaks/releases/download/v<version>/<archive>`, refuses it unless
  size and sha256 match, and extracts only the `gitleaks` (`gitleaks.exe`) member into
  `.venv/gitleaks/bin/`. It does nothing when the binary there already reports the pinned version.
  `just dev` and `just dev-ci security` call it. A system with no pinned archive fails with a line
  naming the system and the file to edit.
- `just security-scan` checks the binary's presence and `gitleaks version` output against the pin,
  with the existing "run 'just dev'" message.
- A test (in `test/build/test_security_scan_summary.py` or its own `test/build/test_gitleaks_pin.py`,
  added to the pytest list of `just check`'s release-tests step) checks the install script against
  an archive built at run time: a matching one is extracted; a size or sha256 mismatch, a missing
  member and a member path that leaves the folder are refused with exit 2 and nothing written.

### 5.2 The config and the allowances (pending Q4, Q5)

- `.gitleaks.toml`: `[extend] useDefault = true`, the two token rules of
  `scripts/package-secret-rules.toml` (one source for both scanners: the config is generated or
  checked against that file by a test, never a second copy edited by hand), and one `[[allowlists]]`
  table per allowance with `description` (the reason), `targetRules` (the rule) and `paths` (the
  file, anchored).
- The allowances known today (section 3.4), each audited: `.secrets.baseline` /
  `generic-api-key` (hashed values of audited detect-secrets findings, not secrets);
  `out/bundle/plantumlPreview.js` / `generic-api-key` (obfuscated string of the PlantUML engine);
  `out/bundle/drawioPreview.js` / `generic-api-key` (base64 alphabet of the draw.io viewer), each
  only if the run at the head under test still finds it.
- `scripts/security_scan_summary.py` reads the gitleaks JSON report, prints
  `gitleaks: <n> findings in <scope>, <a> allowed`, fails on any finding not allowed, on an
  allowance that no finding uses (stale, as for plugin-scanner), on a missing report and on a
  non-zero gitleaks status other than "findings". Findings are printed redacted (gitleaks
  `--redact`); no report holds a full secret.

### 5.3 The three scopes (R2; pending Q3)

`just security-scan` runs gitleaks, with `--no-git`/`dir` mode, `--redact`, the project config and
a JSON report in `out/reports/security/`, on:

1. the export of the committed files of `HEAD` (`out/security/tree`), as the other tools;
2. `out/bundle/` and the unpacked VSIX: `just package` writes
   `out/reports/package/markdown-okf-schema-studio.vsix`, and `scripts/unpack_vsix.py` unpacks its
   `extension/` folder into a fresh folder under `out/security/`. The bundles are in the VSIX, so
   scanning the unpacked VSIX covers `out/bundle/` as it ships; the report names the paths as the
   VSIX holds them.

The VSIX is built from the checkout at `HEAD` (Q3 says where the build runs). The `security` job
gains what the build needs (CI rule 3: `setup-node`, LFS checkout; CI rule 4: `npm ci` in
`just dev-ci security`), stays at two targets (CI rule 1) and keeps a `timeout-minutes` about twice
its new measured duration (CI rule 11). Because `security` is in `checks`, a finding on the version
push stops `tag-release` (R3, section 3.3). `just release-check` also runs the gitleaks VSIX scan
after `npm run package`, so the local release check stops on the same finding.

### 5.4 The guard (R4, pending Q2)

Recommended: the guard stays, as the fast pre-check of the package step, and gitleaks is added
beside it. Why: (a) the guard runs inside `npm run package`, so in the `package` job of
`release.yml`, which holds the publish credentials and installs nothing beyond `npm ci
--ignore-scripts` and uv; adding a downloaded binary there widens what runs next to the
credentials; (b) the guard is stricter on purpose (no line-length skip, no suppression marker, no
path allowance), so a marker added in a bundle cannot silence it, while gitleaks honours
`gitleaks:allow`; (c) the guard runs where Node.js and uv already are, with no download, on every
system that packages. gitleaks brings what the guard lacks: the real engine (RE2 semantics, not a
Python rewrite of 22 regexes), the allowances with reasons, and the committed files. The cost is
two rule engines on the same rules; both pin v8.30.1, and a test checks the binary pin and
`vendor/gitleaks/SOURCE.json` name the same tag.

## 6. Evidence

Each check reads the shipped file at the head under test, never a copy.

1. `just dev` on Windows and on Linux installs `.venv/gitleaks/bin/gitleaks[.exe]`, and a second run
   downloads nothing; `just security-scan` prints the gitleaks line and passes at the head under test
   on both systems (the `static-windows` path does not run the security scan in CI, so Windows is
   proved locally: paste the output).
2. The install-script test of section 5.1: mismatch, missing member and path escape refused with
   exit 2; a match extracted. A prepared archive is used only because a refusal cannot be shown with
   the real one; the real archive's sha256 is checked by item 1.
3. The summary tests: a gitleaks report with one finding not allowed fails the scan; with the
   finding allowed it passes; an allowance with no finding fails as stale; a missing report and
   gitleaks exit 2 fail as "cannot trust". Reports built at run time, keys built at run time.
4. A planted key: a test builds a VSIX (or an unpacked folder) at run time with a Google API key
   built at run time in `extension/out/bundle/x.js`, runs the gitleaks step of `security-scan` on
   it and sees the scan fail with the rule `gcp-api-key` and a redacted secret.
5. `just preflight` passes (static and security stages on Windows; CI runs the others).
6. CI: the `security` job is green on the pull request; its duration before and after is reported
   (73 s today) and its `timeout-minutes` is set from it (CI rule 11). Only the first CI run proves
   the Linux download, the LFS checkout and the build inside that job; the local Linux run is not
   available on this machine unless the coder has one.
7. `just requirements-lint`, `just requirements-update`, and the new SwRS's scenarios mapped to the
   tests of items 2 to 4.

## 7. Delivery

One pull request, `ci`/`build` commits with the allowed scopes, no `CHANGELOG.md` line ("No
user-facing change"). Push protection: no file added holds a key; the gitleaks config holds
patterns only, and `vendor/gitleaks/gitleaks.toml` (with its 16 documentation keys) is already
committed.

## 8. Questions for the Chief of Staff

- Q1 (blocks the change): where does the binary come from? The rules as written allow only PyPI and
  npm dependencies pinned by the lock files (constitution section 5, CI rule 4), and gitleaks is on
  neither. Options: (a) the official release archive, size and sha256 pinned in a committed file,
  installed by `just dev` (section 5.1), with a maintainer-approved amendment to constitution
  section 5 and CI rule 4 in the same pull request naming this one exception; (b) no binary: extend
  `scripts/package_secret_scan.py` to the committed files and the bundles and call that the gitleaks
  set-up (no rule change, but not gitleaks itself, which R1 and R5 ask for); (c) another source the
  owner names. Recommended: (a). A global install (scoop) is refused by R5.
- Q2 (R4): keep the guard as the package step's pre-check beside gitleaks (recommended, section
  5.4), or replace it with gitleaks everywhere, including the `package` job of `release.yml`
  (that job would then download the binary next to the publish credentials)? And does
  `builtPackage.test.ts` S4 keep its Python scan in `just check`?
- Q3: where is the VSIX built and scanned before the tag: in the `security` job (recommended: R1
  names it; it gains Node.js, LFS and `npm ci`, CI cost to measure), or in the `static` job, which
  already builds the bundles (no new setup, but gitleaks would then run in `just check`, also on
  `static-windows`)?
- Q4 (R3): the allowance file: `.gitleaks.toml` `[[allowlists]]` tables (file in `paths`, rule in
  `targetRules`, reason in `description`, recommended), or a JSON list like
  `.plugin-scanner-allowed.json` judged by `security_scan_summary.py`? Either way the summary flags
  stale allowances.
- Q5: `generic-api-key`: gitleaks keeps it by default; today it finds only non-secrets (section 3.4).
  Keep it in gitleaks with the audited allowances (recommended), or skip it as the guard and Open VSX
  do? And does the guard keep skipping it (its comment hands the choice to this item)?
- Q6: which systems get a pinned archive: Windows x64 and Linux x64 (R5), plus macOS arm64/x64 and
  Linux arm64 for contributors (recommended), or only the two the request names?
