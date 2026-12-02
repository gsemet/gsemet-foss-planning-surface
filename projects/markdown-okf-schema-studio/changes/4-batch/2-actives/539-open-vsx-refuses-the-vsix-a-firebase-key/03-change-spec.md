# Strip Excalidraw's Firebase key and scan the VSIX for secrets

Short name: `ovsx-secret`. Repository: `gsemet/markdown-okf-schema-studio`, written against `main`
afe15734 ("chore: version 1.14.0"). The project's rules rank above this specification:
`AGENTS.md`, `.agents/constitution.md`, `.agents/guidelines/ci.guidelines.md` (cited as "CI rule
N"), `.agents/guidelines/release-process.guidelines.md`, the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"). When this text and a rule conflict, the rule wins and the conflict is reported.

No file of this change request, and no file the change adds, holds the real key: it is written
`AIza<REDACTED>` here, and tests build their keys at run time (section 4.6).

## 1. Goal

Open VSX refused v1.14.0 ([intake/request.md](intake/request.md)):

> Extension publication blocked: Potential secret found in extension/out/bundle/excalidrawPreview.js:1
> (rule: gcp-api-key, entropy: 4.680027): AIz***0RU.

After this change:

1. `out/bundle/excalidrawPreview.js` holds no Firebase web configuration, and Excalidraw figures
   draw exactly as before (ovsx-secret-Q1).
2. The package step (`npm run package`, so `just package`, `just install-vsix`, `just release-check`
   and the `package` job of `.github/workflows/release.yml`) scans every file of the written VSIX
   with the rules a secret scan like Open VSX's applies and fails on a finding, before anything is
   published (ovsx-secret-Q2).
3. `just check` (so the `static` and `static-windows` jobs of `ci.yml`, which the `checks` job and
   then `tag-release` wait for) runs the same scan on the files the package ships, built at the
   head under test, so a finding is known before a release is tagged (ovsx-secret-Q2, ovsx-secret-Q8).
4. The scan finds nothing in the shipped files of this change's head.

## 2. Out of scope

- v1.14.0: its tag, GitHub release and Marketplace version stay as published; nothing here
  republishes it or asks Open VSX for an exception (ovsx-secret-Q3, ovsx-secret-Q1).
- The v1.14.1 release (version bump, release notes, the Open VSX publication): a separate release
  change request the Chief of Staff files after this one merges (ovsx-secret-Q3).
- A feature clip and the writing skill `skills/writing-for-markdown-okf-schema-studio/`: no
  rendered syntax changes (ovsx-secret-Q4).
- `just security-scan` and the `security` job: unchanged in what they run. They scan the committed
  files of `HEAD`, never `out/`; only their exclusions get the new vendored folder (section 4.5).
- The other values of Excalidraw's build environment object (backend URLs, the RSA public key of
  its export service, flags): left as they are; only the Firebase configuration is removed
  (ovsx-secret-Q1 names only it, and none of them matches a rule of the scan, section 3.4).
- The git history: GitHub secret scanning (enabled on the repository) covers it.
- Setting up gitleaks on the repository: a separate P1 item
  (`2-backlog/P1/set-up-gitleaks-on-the-repository-and-on`) that starts from this change's merged
  state; it also revisits the `generic-api-key` skip (ovsx-secret-Q5, ovsx-secret-Q7). The owner's
  go for this change and the v1.14.1 release is ovsx-secret-Q5.

## 3. Facts found while writing this specification

### 3.1 Where the key comes from

- `node_modules/@excalidraw/excalidraw/dist/prod/chunk-ZUYEQ4TG.js` (0.18.1, 1572 bytes) is one
  statement: `var c={...,VITE_APP_FIREBASE_CONFIG:'{"apiKey":"AIza<REDACTED>","authDomain":"excalidraw-room-persistence.firebaseapp.com",...}',VITE_APP_ENABLE_TRACKING:"false",VITE_APP_PLUS_EXPORT_PUBLIC_KEY:...,PKG_VERSION:"0.18.1",PROD:!0};export{c as a};`.
  The configuration is a single-quoted JSON string with no quote inside. The file name is a
  content hash: it changes with any Excalidraw version.
- `index.js` imports that object as `v`, `chunk-K2UTITRG.js` as `M`; `data/image-GAAHSSAO.js` and
  the subset worker/shared chunks import it for its side effect only.
- esbuild inlines the object near the top of the drawer: line 1 of the v1.14.0 drawer is 2170
  characters long and holds the key.

### 3.2 The drawer never reads the configuration (evidence for ovsx-secret-Q1)

- The drawer's entry `src/page/modules/excalidrawPreview.ts`, line 11, imports only
  `{ exportToSvg, restore }` from `@excalidraw/excalidraw`, resolved with the `production`
  condition (`scripts/page-bundle.mjs`, `excalidrawBundleOptions`) to the package's
  `dist/prod/index.js`.
- In `dist/prod/`, `VITE_APP_FIREBASE_CONFIG` occurs once: its definition. The word "firebase"
  (any case) occurs only in `chunk-ZUYEQ4TG.js`.
- The readers of the object read named properties only: `index.js` reads `v.DEV`, `v.MODE`,
  `v.PROD`, `v.VITE_APP_LIBRARY_BACKEND`, `v.VITE_APP_LIBRARY_URL`, `v.VITE_APP_ENABLE_TRACKING`,
  `v.VITE_WORKER_ID`; `chunk-K2UTITRG.js` reads `M.DEV`, `M.MODE`, `M.PROD`,
  `M.VITE_APP_DEBUG_ENABLE_TEXT_CONTAINER_BOUNDING_BOX`, `M.PKG_NAME`, `M.PKG_VERSION`. Neither
  file accesses `v` or `M` by bracket, spreads it or passes it whole.
- So no code path, from `restore`, `exportToSvg` or anything else in the bundle, reads the
  Firebase configuration: removing the property changes no behaviour (ovsx-secret-Q1's "whole
  configuration object" case). Section 4.1 makes the build fail if a later Excalidraw version
  breaks one of these facts.

### 3.3 What Open VSX scans with

Read at eclipse/openvsx 2255dd8c7144f6a83b278f7daa09a03b021bd1b2 (EPL-2.0, read only, nothing
copied) and EclipseFdn/open-vsx.org 715d70541a94cbb0f6cf77837b011973e854eaac
(`configuration/application-production.yml`):

- Secret detection is enabled and enforced. Its rules are gitleaks' `config/gitleaks.toml`, fetched
  from gitleaks `master` and refreshed daily, minus the skipped rule `generic-api-key`, plus a
  project rules file with two rules (an Open VSX access token, `ovsx` + `at`/`ap`/`tp` + `_` +
  43 base62 characters; an Azure DevOps token in a `VSCE_TOKEN`/`VSCE_PAT` context).
- Per rule: keyword prefilter, the rule's regex, the rule's allowlists, global allowlists and
  stopwords, Shannon entropy of the secret above the rule's `entropy`.
- It skips lines over 10000 characters, lines over 1000 characters with no whitespace, files under
  a few path patterns (`bundle\.js`, `chunk\.js`, `\.min\.js`, test files, ...) and binary
  extensions (images, fonts, `.map`, ...). Suppression markers in a line (`gitleaks:allow`, ...)
  silence it.

### 3.4 The rules, and the v1.14.0 VSIX under them

- gitleaks v8.30.1 (tag commit 83d9cd684c87d95d656c1458ef04895a7f1cbd8e, MIT) is the latest
  release; its `config/gitleaks.toml` (97731 bytes, sha256
  `e163e53b9e7e8a8511e77271e2b323ed057759542a6d988258afe3a1fa329caf`) is byte-identical to
  `master` on 2026-12-02. It has 222 rules: 221 with a regex, 1 on paths only (`pkcs12-file`).
  Fields used: `regex`, `entropy` (130 rules), `keywords`, `secretGroup` (1), `path` (5), rule
  `allowlists` (9 rules: `regexes`, `regexTarget`, `paths`, `stopwords`, `condition`), and a
  global `[allowlist]`.
- `gcp-api-key`: regex `\b(AIza[\w-]{35})(?:[\x60'"\s;]|\\[nr]|$)`, entropy 4, keyword `aiza`, an
  allowlist of 16 documentation example keys written in full in the file.
- 22 regexes put `(?i)` in mid-pattern (Go RE2 syntax); Python 3.12's `re` refuses them ("global
  flags not at the start of the expression"). Rewriting each mid-pattern `(?i)` as a scoped
  `(?i:...)` up to the end of its enclosing group compiles all 221 regexes.
- A stdlib-only Python probe (tomllib, re, zipfile, math) applying these rules minus
  `generic-api-key`, with keywords, rule allowlists, global value allowlists and entropy, but
  with no line-length skip and no path or extension skip, on every entry of the v1.14.0 VSIX
  (from its GitHub release: 14,389,306 bytes, 261 files) gave exactly one finding:
  `gcp-api-key` in `extension/out/bundle/excalidrawPreview.js` line 1, entropy 4.680027, Open
  VSX's own finding. It ran in 19 to 30 s on this machine.
- With `generic-api-key` kept, the same probe gives four findings: the same Firebase key a
  second time (`excalidrawPreview.js` line 1, gone with section 4.1), and two that are not secrets:
  `plantumlPreview.js` line 18 (an obfuscated string of the PlantUML engine, entropy 4.16) and
  `drawioPreview.js` line 18 (`_keyStr:"..."`, the base64 alphabet, entropy 6.02). gitleaks 8.30.1 itself
  (a scoop binary, not a project dependency) gives `gcp-api-key` and the `plantumlPreview.js`
  `generic-api-key` with its default config.

### 3.5 The tools the project already pins

- detect-secrets 1.5.0 (`security` group of `uv.lock`) has no Google API key plugin; plugin-scanner
  3.61.0's hardcoded-secret check has no `AIza` pattern; semgrep's project rules have none either.
  No gitleaks build is on PyPI or npm from its authors. So no pinned tool covers the
  gcp-api-key family: per ovsx-secret-Q2 the guard is a small script with the rules that matter,
  and the rules are gitleaks' own file, vendored unedited (section 4.3).
- `uv run --no-sync python` in a fresh copy of `pyproject.toml`, `uv.lock` and `.python-version`
  with no `.venv` creates an empty environment and runs Python 3.12.10 with `tomllib`: a
  stdlib-only script needs no new dependency (constitution section 5) and runs wherever the
  package step runs (the `package` job of `release.yml` sets up uv with
  `astral-sh/setup-uv` before `npm run package`).

### 3.6 Facts that bear on committing the vendored rules

- The repository has GitHub secret scanning and push protection enabled. The upstream
  `gitleaks.toml` has no `examples` strings; the 16 sample Google API keys it holds sit in the
  `regexes` of the `gcp-api-key` rule's allowlist (one `[[rules.allowlists]]` table, 20 lines).
  Push protection may refuse a push of the file because of them (section 7, step 4).
- A copy of the file without that allowlist table (no Google API key left in it) applied by the
  probe of section 3.4 to the published v1.14.0 VSIX, minus `generic-api-key`, gives exactly the
  one finding of section 3.4 (`gcp-api-key`, `excalidrawPreview.js` line 1, entropy 4.680027).
- detect-secrets 1.5.0 reports 18 findings (Base64 and Hex High Entropy) in that file; plugin-scanner
  3.61.0 reports none. `vendor/drawio/` is the precedent for unedited vendored files: excluded from
  detect-secrets by the `should_exclude_file` filter of `.secrets.baseline`, from semgrep by
  `.semgrepignore` with a comment saying why, and checked by sha256 against
  `vendor/drawio/SOURCE.json`.
- `.vscodeignore` excludes `vendor/**` and `scripts/**`: neither the rules nor the scanner ship.

### 3.7 The release-notes rule (ovsx-secret-Q3)

`.agents/guidelines/release-process.guidelines.md`, step 2: "Every PR with a `feat` or `fix`
commit adds one user-facing line to `CHANGELOG.md` `## Unreleased`, in that PR", written as in
"CHANGELOG line" of `.agents/guidelines/pull-request.guidelines.md`. This change has a `fix`
commit that changes the shipped package (section 6), so it adds exactly one line; the commit item
is added by the release, and the v1.14.1 notes are the release change request's work.

## 4. What changes

### 4.1 The drawer is built without the Firebase configuration (ovsx-secret-Q1)

`scripts/excalidraw-bundle.mjs`:

- A new export `STRIPPED_ENV_KEYS`, one entry `{ name: "VITE_APP_FIREBASE_CONFIG", why: ... }`,
  next to `STUBBED_MODULES`. The why says: the public Firebase web configuration of
  excalidraw.com, read by no code of the bundle (section 3.2), whose apiKey makes registries
  refuse the package.
- `excalidrawStubPlugin()` gets an `onLoad` for files (namespace `file`) whose path matches
  `inExcalidraw` and ends in `.js`. It reads the file; a file without the text
  `VITE_APP_FIREBASE_CONFIG` returns `undefined` (esbuild loads it as before). In a file with it,
  it removes the property `VITE_APP_FIREBASE_CONFIG:'<string without a quote>',` and returns the
  rest with loader `js`. The match is on content, never on the hashed file name.
- No fallback: the build fails with an esbuild error when
  - the property occurs a number of times other than one in that file, or its value is not a
    single-quoted string: `excalidraw-bundle: VITE_APP_FIREBASE_CONFIG is not one quoted property
    in <file>; review the strip for @excalidraw/excalidraw@<version>`;
  - the stripped text still matches `AIza[\w-]{35}`: `excalidraw-bundle: <file> still holds a Google
    API key after the strip; review the strip for @excalidraw/excalidraw@<version>`;
  - no loaded module defined the property (an `onEnd` that counts the stripped modules):
    `excalidraw-bundle: no module of @excalidraw/excalidraw defines VITE_APP_FIREBASE_CONFIG;
    review the strip for @excalidraw/excalidraw@<version>`.
  `<version>` is read from `node_modules/@excalidraw/excalidraw/package.json`.
- The header comment of the file gains one sentence on the strip.
- `scripts/page-bundle.mjs` is unchanged: `excalidrawBundleOptions` already uses the plugin.
- `MEASURED_EXCALIDRAW_BYTES` in `test/build/bundleSplit.test.ts` is not re-measured: the drawer
  shrinks by about 400 bytes, inside its budget.

### 4.2 The scanner: `scripts/package_secret_scan.py`

A stdlib-only Python 3.12 script (tomllib, re, zipfile, math, hashlib, json, argparse, sys,
pathlib). Inputs, one of:

- `--vsix <path>`: every entry of the zip (`extension/...`, `[Content_Types].xml`,
  `extension.vsixmanifest`), read from the archive;
- `--files <list>`: a text file of lines `<shipped name>\t<path on disk>`, for the check-time run
  (section 4.5).

The rules (section 4.3), applied to every line of every entry, whatever its length or extension
(fonts and images included, as UTF-8 with `errors="replace"`), with no path allowlist and no
suppression marker. This is stricter than Open VSX (section 3.3), on purpose: a bundle that moves a
key onto another line, or a registry that changes its skip list, must not let a key through. The
rule logic follows gitleaks: lowercase keyword prefilter on the line; the regex (rewritten as in
section 3.4); the secret is `secretGroup`, else the first non-empty group, else the whole match;
the rule's allowlists (`regexes` on the target named by `regexTarget`, `stopwords`, `condition`
"OR"/"AND"; `paths` entries are not applied); the global `[allowlist]` `regexes` and `stopwords`
(its `paths` not applied); Shannon entropy of the secret strictly above the rule's `entropy`. The
path-only rule `pkcs12-file` and the rules with a `path` are applied to the shipped name.

Excluded rule: `generic-api-key` (ovsx-secret-Q7), a named constant with its why (Open VSX
production skips it, `application-production.yml` at the commit of section 3.3; here it flags
only the base64 alphabet and an obfuscated string of the PlantUML engine, section 3.4; the P1
gitleaks item revisits it).

Start-up stops, exit code 2, no scan: the vendored file's sha256 differs from
`vendor/gitleaks/SOURCE.json`; a regex does not compile after the rewrite; a rule has a field the
script does not handle. Each message names the file, rule or field.

Output: one line per finding, `package secret scan: <rule> in <shipped name>:<line> (entropy
<4 decimals>): <first 3 characters>***<last 3 characters>`, never the whole secret; then a last
line `package secret scan: <n> finding(s) in <m> files` or `package secret scan: no finding in <m>
files (<k> rules)`. Exit 1 on a finding, 0 on none.

### 4.3 The rules: `vendor/gitleaks/` and the project's two rules

- `vendor/gitleaks/gitleaks.toml`: gitleaks v8.30.1 `config/gitleaks.toml`, unedited (sha256 of
  section 3.4). If push protection refuses it, section 7, step 4 replaces it with the stripped copy
  ruled in ovsx-secret-Q6: the same file without the `[[rules.allowlists]]` table of
  `gcp-api-key` (its 16 sample keys), a comment at its top naming the upstream sha256 and what was
  dropped; `SOURCE.json` then records both sha256 (upstream and stripped copy) and the scanner
  checks the stripped copy's. The guard is then stricter than Open VSX on those documentation
  keys, which the pull request says.
- `vendor/gitleaks/LICENSE`: gitleaks' MIT licence at the same tag.
- `vendor/gitleaks/SOURCE.json`, the shape of `vendor/drawio/SOURCE.json`: repository
  `https://github.com/gitleaks/gitleaks`, tag `v8.30.1`, commit
  `83d9cd684c87d95d656c1458ef04895a7f1cbd8e`, and per file its path at the tag, bytes and sha256.
- `scripts/package-secret-rules.toml`: the two Open VSX rules of section 3.3 written by this
  project (gitleaks' rule format, ids `openvsx-access-token` and `vsce-azure-devops-token`), with a
  comment saying they match the token formats Open VSX rejects and are not copied from its
  EPL-2.0 file. The scanner loads both files.
- `CONTRIBUTING.md`: where the vendored folders are described (draw.io), one paragraph on
  `vendor/gitleaks/`: what it is, that it is unedited, how to update it (new tag, new sha256 in
  `SOURCE.json`, re-run the scan) and that the scanner refuses a changed file (and, with the
  stripped copy, how it was made).

### 4.4 The package step scans the VSIX

`scripts/package-extension.mjs`: when vsce exits 0, it runs
`uv run --no-sync python scripts/package_secret_scan.py --vsix out/reports/package/markdown-okf-schema-studio.vsix`
with `stdio: "inherit"`, and the process exit code is the scan's. A failed start of `uv` (spawn
error) throws, as the vsce spawn does. So `npm run package` fails on a finding, and with it
`just package`, `just install-vsix`, `just release-check` and the `npm run package` step of
`release.yml`, which comes before `vsce publish`, the GitHub release and `ovsx publish`. The
justfile and the workflows are not edited. `AGENTS.md`, "Main targets": the `just package` entry
says it scans the VSIX for secrets.

### 4.5 The check-time scan of the shipped files

`test/security/builtPackage.test.ts`, in the existing test "the bundle step writes the files the
preview loads and the package keeps them" (one build, no second one): after `packaged` is listed,
it lists the repository's shipped files with
`listFiles({ cwd: repositoryRoot, packageManager: PackageManager.None })`, keeps those not under
`out/`, adds the built `out/bundle` files of the test's directory (`packaged` entries under
`out/`), writes the `--files` list in the test's directory, runs the scanner on it with
`uv run --no-sync python` and asserts exit 0, with the scanner's output in the failure message.
So the scan reads the files the package ships, built from the head under test, not a copy. This
runs in `just check` (`security` step), hence in `ci-static` on Linux and Windows on every pull
request and every push to `main`, before `checks` and `tag-release`. It adds the scan's time (19 to
30 s, section 3.4) to that step, accepted by ovsx-secret-Q8.

Scanner exclusions for the new committed folder, as for `vendor/drawio/`:

- `.secrets.baseline`: the `should_exclude_file` pattern becomes `^vendor[/\\\\](?:drawio|gitleaks)[/\\\\]`
  (or a second pattern), so detect-secrets stops on none of the 18 findings of section 3.6.
- `.semgrepignore`: `vendor/gitleaks/` with a comment line saying why (unedited, checked by sha256
  by the scanner and its test).
- `.plugin-scanner-allowed.json`: only if `just security-scan` reports a high or critical finding
  in `vendor/gitleaks/` (none on the probe), with its reason.
- `scripts/package-secret-rules.toml` holds no literal token (its regexes only); if
  `just security-scan` flags it, the reason goes in the same files.

### 4.6 Tests

- `test/build/bundleSplit.test.ts`, test "the Excalidraw drawer is one classic script within its
  size budget ...": the `metafileOf` build is also run with `write: false` (or the test reads the
  output file it already builds) and asserts that the drawer text holds no
  `VITE_APP_FIREBASE_CONFIG` and no match of `AIza[\w-]{35}`. It fails on afe15734 (constitution
  section 3). Tag stays `SwRS-MDOKFSTUDIO-DIAG-131#S3`.
- `test/security/builtPackage.test.ts`: the same two assertions on the built
  `out/bundle/excalidrawPreview.js` next to the existing 3 MiB check, and the scan of section 4.5.
- `test/build/test_package_secret_scan.py` (pytest), added to the file list of `release-tests` in
  the justfile. Keys and tokens are built at run time from pieces (`"AI" + "za" + ...`, with a
  35-character body taken from a fixed hash so the entropy is above 4, checked in the test), so no
  committed file holds a literal key. Cases:
  1. a VSIX built in a temp folder with one entry holding a planted Google API key: exit 1, one
     `gcp-api-key` line with the entry name and line number, the secret shown only as
     `AIz***<last 3>`;
  2. the same VSIX without the key: exit 0 and the "no finding" line;
  3. the key in a `.woff2` entry and in a line of 20000 characters with no space (both skipped by
     Open VSX): found;
  4. the key with a suppression marker `gitleaks:allow` on its line: found;
  5. a `generic-api-key` shape (`api_key = "<high-entropy value>"`): no finding;
  6. one planted token per project rule: one finding each;
  7. a copy of `vendor/gitleaks/gitleaks.toml` with one byte changed, given to the scanner's loader:
     exit 2 naming the sha256 mismatch;
  8. every regex of the vendored file compiles after the rewrite, and the rule count is 221 + 1
     path-only minus `generic-api-key` plus 2;
  9. the `--files` input gives the same findings as the `--vsix` input for the same contents.
  Cases 1 to 6 are prepared texts for cases the shipped files cannot hold (a key); the shipped
  files themselves are scanned by section 4.5 and section 4.4.

## 5. Requirements (okfreq)

Per `requirements/guidelines/project.guidelines.md`, "During a change", run as
`uv run --no-sync --group requirements okfreq`:

- New SwRS in scope `trust-security`, created with `okfreq new ... --lifecycle proposed`, the next
  free TRUST id (TRUST-093 on afe15734), `derives_from: StRS-MDOKFSTUDIO-TRUST-014` ("The extension
  is built from pinned dependencies and ships what it loads", `req_lifecycle: proposed`). That
  StRS already covers the behaviour (the package ships what it loads, nothing else), so it needs
  no edit). Title: "The package step refuses a VSIX that holds a secret". Scenarios:
  - S1 (nominal): the package step scans every entry of the written VSIX with the vendored
    gitleaks rules at their recorded sha256, minus `generic-api-key`, plus the two marketplace
    token rules, and passes with no finding.
  - S2 (error): an entry holding a Google API key fails the package step; the message names the
    rule, the entry and the line and shows the secret only by its first and last three characters.
  - S3 (boundary): long lines, lines with no space, binary entries and suppression markers are
    scanned; a changed vendored rules file stops the scan.
  - S4 (nominal): the files the package ships, built at the head under test, hold no finding
    (`just check`).
- `@implements_req`: directly in the scripts, no companion file and no `requirements/config.yml`
  change: `// @implements_req SwRS-MDOKFSTUDIO-TRUST-0xx` above the scan call of
  `scripts/package-extension.mjs`, and `# @implements_req SwRS-MDOKFSTUDIO-TRUST-0xx` above the scan
  function of `scripts/package_secret_scan.py`. Why this is accepted: `scripts` is a source folder
  of the `rendering-core` scope (`requirements/config.yml`, line 26), and both checks take the
  union of the scopes' source folders, not the folders of the ID's own scope:
  `scripts/check-marker-companions.mjs` (`readScopes`, rule 1) and okfreq's coverage, which lists
  `scripts/page-bundle.mjs` in the `implemented_in_files` of SwRS-MDOKFSTUDIO-DIAG-131 although the
  `diagrams` scope's source folders are `src` and `sphinx` only. `scripts/changelog_refs.py`
  (`# @implements_req SwRS-MDOKFSTUDIO-CORE-094`) is the precedent for a Python script. The Driver
  confirms with `just requirements-lint` and `just check-markers`; if either refuses, it stops and
  reports the exact text.
- `@tests_req`: `test/build/test_package_secret_scan.py` (S1, S2, S3) and
  `test/security/builtPackage.test.ts` (S4), at most three IDs per marker block.
- SwRS-MDOKFSTUDIO-DIAG-131, S3: the THEN line becomes "`out/bundle/excalidrawPreview.js` is one
  classic script of at most 3 MB, holding no Mermaid, no locale file, no font subsetting module and
  no web service configuration of excalidraw.com"; `scripts/excalidraw-bundle.mjs` gets its
  `// @implements_req SwRS-MDOKFSTUDIO-DIAG-131` above the strip, as `scripts/page-bundle.mjs`
  already carries this ID at line 113.
- Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## 6. Commits, CHANGELOG and the pull request

- Commits (`.agents/guidelines/git-commit-message.guidelines.md`; `build` and `ci` take no
  scope):
  1. `fix(render): build the Excalidraw drawer without excalidraw.com's Firebase configuration`
     (section 4.1, its tests, DIAG-131);
  2. `build: scan the packaged VSIX for secrets before publishing` (sections 4.2 to 4.5, the
     pytest file, the new SwRS, its markers, the log entry).
- `CHANGELOG.md`, `## Unreleased`: one line (section 3.7), for example "The Open VSX registry
  accepts the extension again: the Excalidraw drawer no longer carries excalidraw.com's Firebase
  key, and the package step refuses a VSIX that holds a secret." ending with `(CR-<n> ovsx-secret,
  PR #<n>)` as in "CHANGELOG line".
- The pull request follows `.github/PULL_REQUEST_TEMPLATE.md` and
  `.agents/guidelines/pull-request.guidelines.md`; its body quotes the Open VSX refusal with the
  key redacted as above and states that v1.14.0 is not republished and that v1.14.1 is a separate
  release.

## 7. Order of work

1. Section 4.6 test assertions on the drawer, red on afe15734; then section 4.1, green.
2. Section 4.3 (vendored rules, `SOURCE.json`), section 4.2 with its pytest file, then 4.4 and
   4.5; exclusions of section 4.5.
3. Requirements (section 5), CHANGELOG, `just preflight`.
4. Push, with the unedited vendored file. If GitHub push protection refuses the push, the Driver
   stops and reports the exact text, never uses a bypass (ovsx-secret-Q6). The pre-decided answer
   then applies: the vendored copy becomes the stripped copy of section 4.3 (both sha256 recorded,
   the scanner checking the stripped copy's, said in the pull request), the branch is amended by a
   rebase of the CR's own branch, and the push is tried again. Condition before that push: the
   scanner with the stripped copy, run on the published v1.14.0 VSIX (`gh release download v1.14.0
   -p "*.vsix"`, outside the repository), gives exactly the one `gcp-api-key` finding in
   `extension/out/bundle/excalidrawPreview.js`; any other finding is part of this change. A second
   refusal (another sample token) is reported the same way and goes to the Chief of Staff.

## 8. Proof (the evidence the Verifier checks)

1. The new bundleSplit and builtPackage assertions fail on afe15734 and pass at the head (log of
   both runs).
2. `just package` at the head: the scanner's last line is `package secret scan: no finding in
   <m> files (<k> rules)`, `m` being the VSIX's file count; `unzip -p` of the VSIX's drawer holds
   no `VITE_APP_FIREBASE_CONFIG` and no `AIza`.
3. The same `just package` with the strip disabled locally (not committed) fails with one
   `gcp-api-key` finding in `extension/out/bundle/excalidrawPreview.js` and a non-zero exit: the
   package step catches the v1.14.0 case.
4. `just check` passes, its `security` step log showing the scan of section 4.5; the pytest cases
   of section 4.6 pass in `release-tests`.
5. The preview is unchanged: the Excalidraw tests (`test/page/excalidrawExport.test.ts`,
   `excalidrawPage.test.ts`, `excalidrawCsp.test.ts`) pass unchanged, and the `visual` jobs (the
   change touches `scripts/excalidraw-bundle.mjs`, a path of `scripts/visual-scope-paths.txt`)
   pass with no new reference image.
6. `just security-scan` passes with the new exclusions.
6a. The scanner run on the published v1.14.0 VSIX, downloaded outside the repository, gives exactly
   one finding: `gcp-api-key` in `extension/out/bundle/excalidrawPreview.js` line 1 (whichever
   vendored copy, upstream or stripped, the branch holds; with the stripped copy this is the
   condition of section 7, step 4).
6b. With the stripped copy only: `SOURCE.json` holds both sha256, the copy's top comment names the
   upstream sha256, the scanner refuses the upstream file (exit 2), and the pull request body says
   the guard is stricter than Open VSX on the documentation keys.
7. `just preflight` passes; CI green on the pull request.

Host and default matrix (the scan depends on the host it runs on, not on a setting):

| Host | Run | What proves it |
| --- | --- | --- |
| Windows (local) | `just package`, `just check` | proof 2 to 4 on the Driver's machine |
| Linux, `static` job | `just check` | the pull request's CI |
| Windows, `static-windows` job | `just check` | the pull request's CI |
| Linux, `release.yml` `package` job | `npm run package` | only the v1.14.1 release run |

What only a first run can prove: the `release.yml` `package` job is not edited, but its
`npm run package` step now calls `uv run --no-sync python`. setup-uv runs earlier in that job; on
the placeholder-notes path no `uv run` precedes it, and section 3.5 shows `uv run --no-sync`
works with no environment. Whether the runner's uv downloads Python 3.12 there is proved only by
the v1.14.1 release run (the release change request watches it); the `static` job (Linux, same
uv setup through `just dev-ci`) is the nearest evidence before that.
