# Make SECURITY.md exact and drop stray files from the VSIX

## Goal

Follow-up of CR-599 (PR #681). In the user's terms: `SECURITY.md` says only what the code does
and a test proves, and the VSIX ships no development file. It closes the gaps reported when
CR-599 was handed back:

1. `SECURITY.md` overstates two restrictions of external PlantUML:
   - "allows it no address": a `PLANTUML_ALLOWLIST_URL` inherited from the extension host's
     environment reaches PlantUML today, since the runner adds the renderer's variables on top of
     the host's environment (`src/core/render/plantUmlRenderer.ts`, the `env` built in
     `renderPlantUmlDiagrams`, "The runner adds these to the host's own environment.";
     `src/node-services/processRunner.ts`, `{ ...process.env, ...options.env }`);
   - "runs ... under PlantUML's `ALLOWLIST` security profile": the security profile reaches
     PlantUML through the environment only (`PLANTUML_SECURITY_PROFILE=ALLOWLIST`), for the
     configured JAR and for the `plantuml` command alike. The Java properties of the JAR path carry
     only the allowlist path and the size limit (`-Dplantuml.allowlist.path=<workspace root>`,
     `-DPLANTUML_LIMIT_SIZE=4096`); the `plantuml` command gets no property at all (`-pipe -tsvg`).
     A PlantUML too old to read `PLANTUML_SECURITY_PROFILE`, or a launcher that does not pass its
     environment on, does not apply the profile.
2. No test proves the "no network call of their own" sentence of `SECURITY.md` ("Privacy") for
   the code the extension ships, and no test covers the inherited environment of the PlantUML
   process.
3. `release-notes.md`, `.python-version` and `tsconfig.vscode-min.json` ship in the VSIX: they are
   on `scripts/package-content-allowlist.txt` and no line of `.vscodeignore` excludes them. None is
   read by the extension at run time.

## Order and starting point

- The CR runs after every other CR of batch-14 (answer of 2026-12-11), so after CR-605
  ("deep-analysis-review", point 3 "the PlantUML process gets a minimal environment", which gives
  the PlantUML process only an allowlist of host variables plus the `PLANTUML_*` variables the
  renderer sets).
- It starts by re-reading the code at the head of `main` as it is then. A point that CR-605 or
  another merged CR already closed is reported in the pull request ("already closed by #NNN,
  checked by <test>"), not redone.
- An overstated restriction is fixed by correcting the text, or by a small code change that makes
  it true when that is the smaller and safer way; a missing proof is a test (answer of the Chief of
  Staff). Applied to each point below.

## What changes

### A. The inherited `PLANTUML_ALLOWLIST_URL` (proof, and the small fix if still needed)

- Expected after CR-605: an inherited `PLANTUML_ALLOWLIST_URL` (and any other inherited
  `PLANTUML_*` variable the renderer does not set itself) no longer reaches the PlantUML process.
  Then "allows it no address" is true and this CR adds its proof.
- If the re-read shows an inherited `PLANTUML_ALLOWLIST_URL` still reaches the process (CR-605's
  allowlist passes inherited `PLANTUML_*` variables through, or the filter does not cover it), this
  CR makes the small change itself (settled by the Chief of Staff, 2026-12-11): the renderer drops
  or overrides `PLANTUML_ALLOWLIST_URL` in the environment it hands the runner (for example
  `PLANTUML_ALLOWLIST_URL` set to the empty string, or removed by the environment CR-605 makes
  explicit), so no address is allowed whatever the host's environment holds. It builds no second
  environment filter of its own beside CR-605's.
- Tests, each at the layer that owns the behaviour:
  - Runner level, the environment actually passed to the spawn: in
    `test/node-services/processRunner.test.ts` (next to, or as an extra case of, CR-605's real
    spawn of `node -e` through `createNodeProcessRunner` that prints its environment). With
    `PLANTUML_ALLOWLIST_URL=https://example.invalid` and `PLANTUML_SECURITY_PROFILE=UNSECURE` in
    the host environment, and the environment the PlantUML renderer hands over as the options, the
    spawned process's environment holds no `PLANTUML_ALLOWLIST_URL` (or holds it empty, whichever
    the fix chose) and holds `PLANTUML_SECURITY_PROFILE=ALLOWLIST`.
  - Renderer level, what the renderer hands over: in `test/core/render/plantUmlRenderer.test.ts`,
    with a recording `ProcessRunner`, for the JAR path and for the `plantuml` command on `PATH`:
    the options the renderer passes hold `PLANTUML_SECURITY_PROFILE=ALLOWLIST`, the allowlist path
    and the size limit, ask for no inherited environment (as CR-605 expresses it), and carry no
    `PLANTUML_ALLOWLIST_URL` with an address; the JAR args hold exactly the two Java properties
    `-Dplantuml.allowlist.path=` and `-DPLANTUML_LIMIT_SIZE=`. This test does not claim what the
    child process receives; the runner test does.

### B. The security profile and the `plantuml` command (text)

No code change can make an old PlantUML or a user's launcher script honour the profile, so the
text is corrected. `SECURITY.md`, "Privacy", the external PlantUML bullet, says in substance:

- external PlantUML is off by default; when you turn it on in a trusted workspace, the extension
  runs the PlantUML installed on your machine and asks it, through its environment
  (`PLANTUML_SECURITY_PROFILE`), for PlantUML's `ALLOWLIST` security profile with no allowed
  address. This holds for the configured JAR and for a `plantuml` command found on `PATH`; for
  the JAR, Java properties also set the folder PlantUML may read (`plantuml.allowlist.path`) and
  the size limit (`PLANTUML_LIMIT_SIZE`), not the profile;
- a PlantUML too old to read `PLANTUML_SECURITY_PROFILE`, or a `plantuml` launcher that does not
  pass its environment on, does not apply the profile;
- what that program reads is then decided by PlantUML.

`docs/security-evidence.md` says the same thing in the same terms: its PlantUML bullet is
corrected where it implies the JAR gets the profile as a Java property ("The `plantuml` command
gets that profile through its environment only..." becomes true of both paths). If the re-read
shows the code at that head passes the profile differently, both texts say what the code does at
that head.

### C. Proof that the shipped code makes no network call of its own

A new test guards the sentence "no network call of their own" for the code the extension runs
outside the preview page (the preview page is bounded by its Content Security Policy, already
tested; settled by the Chief of Staff, 2026-12-11), and for the Python files the VSIX ships, which
the skills and the Sphinx preview run on the user's machine:

- Files read: the check rebuilds at the head under test, in the way `test/security/builtPackage.test.ts`
  does: the project's own bundle step into a temporary directory, then the packaging tool's
  `listFiles` for the list of files the VSIX would hold. It reads, from that list:
  - the host bundles `extension.js`, `renderWorker.js`, `lazy/highlight.js` and `lazy/katex.js`
    (the files of `LOADED_BUNDLES` that the host loads; the page bundles are left out);
  - every `.py` file of the list (today `skills/review/scripts/comment.py`,
    `skills/review/scripts/watch.py`, `sphinx/conf.py`, `sphinx/preview_source_mapping.py`), so a
    Python file added to the VSIX later is read without a change to the test.
  It is a rebuild of the head, not the VSIX file `just package` writes; Evidence 3 says so.
- The check lives in `test/security/builtPackage.test.ts` (or a test next to it that reuses its
  build) and fails when:
  - a host bundle requires a Node.js module outside an explicit allowlist kept in the test (today:
    `vscode`, `node:path`/`path`, `node:fs`, `node:fs/promises`, `node:crypto`,
    `node:child_process`, `node:worker_threads`, `node:util`, `node:os`, `process`, `url`,
    `buffer`, and the `ajv` runtime modules); `http`, `https`, `http2`, `net`, `tls`, `dgram`,
    `dns` and `undici`, with or without the `node:` prefix, are never on it;
  - a host bundle calls the global `fetch`, `WebSocket` or `XMLHttpRequest` (a method named
    `fetch` of an object, as KaTeX's parser has, does not count);
  - a Python file imports a network module: `socket`, `ssl`, `http`, `http.client`,
    `http.server`, `urllib.request`, `urllib3`, `requests`, `httpx`, `aiohttp`, `ftplib`,
    `smtplib`, `poplib`, `imaplib`, `xmlrpc`, `websocket`, `websockets` (`import x`,
    `import x.y`, `from x import ...`, `from x.y import ...`). Today none does: their imports are
    standard library modules for files, time, hashing and arguments, and `docutils`/`sphinx`.
  The failure message names the file and the module or call.
- The test has its counter-cases: a bundle text with `require("node:https")`, one with a bare
  `fetch(`, and a Python text with `import urllib.request` each fail the check, so the check is
  not empty.
- `node:child_process` stays on the allowlist: its only use is the opt-in external PlantUML,
  which `SECURITY.md` already describes; the test names that reason next to the entry.
- If the build at the head under test shows a real network module or call in a host bundle or a
  shipped Python file, the CR stops and asks the Chief of Staff (a finding, not a text fix).
- `SECURITY.md`, "Privacy": the sentence says "the skills" (the shipped skills and their scripts)
  among the parts that make no network call of their own, and the sentence holds for exactly what
  the test reads.

### D. The three files out of the VSIX

- `.vscodeignore` gains `release-notes.md`, `.python-version` and `tsconfig.vscode-min.json`.
- `scripts/package-content-allowlist.txt` loses `extension/.python-version`,
  `extension/tsconfig.vscode-min.json` and `extension/release-notes.md` with its comment line
  ("Written at the root of the checkout by .github/workflows/release.yml before it packages.").
  The release workflow still writes `release-notes.md` at the root and uses it for the GitHub
  release body and the notes artifact; only the VSIX stops holding it. `.github/workflows/release.yml`
  is not changed.
- `test/security/package-contract.test.ts`, `assertIgnoreContract`: the three patterns join the
  list of patterns `.vscodeignore` must exclude, so removing one fails the test (its counter-case
  test gains a row for one of the three).
- The package content check of SwRS-MDOKFSTUDIO-TRUST-095 then refuses any of the three, should
  one come back.

### E. Requirements

- A: SwRS-MDOKFSTUDIO-DIAG-084 (or the SwRS CR-605 created for the environment): a scenario "an
  inherited `PLANTUML_ALLOWLIST_URL` or `PLANTUML_SECURITY_PROFILE` does not reach PlantUML",
  `@tests_req` on the runner test and on the renderer test; `@implements_req` on the small fix if
  this CR makes one.
- C: a new StRS with `okfreq new` in scope `trust-security`, whose text is the one the user
  approved (02-answers, 2026-12-11): "The extension collects no data and makes no network call of
  its own." It is approved by the user, so it is recorded as approved with that date.
- C: a new SwRS with `okfreq new` in scope `trust-security`, derived from that new StRS: "The code
  the extension ships outside the preview page SHALL load no network module and call no network
  API." `@tests_req` on the test of C; the `@implements_req` anchor follows
  `requirements/guidelines/project.guidelines.md` for a property of the build (for example the
  host bundle entries of `esbuild.mjs`), or the SwRS takes an `annotation_exemption` with its
  reason if the guidelines allow none.
- D: SwRS-MDOKFSTUDIO-TRUST-092 (what the package holds) gains the three files in the list it
  excludes, `@tests_req` unchanged on `assertIgnoreContract`'s tests.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### F. Documents

- `SECURITY.md`: B and the "skills" wording of C, and nothing else unless the re-read finds
  another sentence the code does not do (then reported, and fixed by the same rule).
- `docs/security-evidence.md`: the PlantUML bullet as in B, naming the runner and renderer tests
  of A; "The package" names the test of C, what it reads, and the three excluded files.
- `CHANGELOG.md`: one line under the unreleased section (security documentation made exact,
  three development files no longer shipped), with the pull request number.

## Out of scope

- The PlantUML environment allowlist itself (CR-605); this CR only drops or overrides
  `PLANTUML_ALLOWLIST_URL` if that allowlist still lets it through.
- Any change to `.github/workflows/release.yml` or `scripts/release_notes.py`.
- The preview page bundles in the test of C (bounded by the Content Security Policy).
- A runtime network interception in a real VS Code window; the build test of C is the proof.
- Other files of the VSIX (`readme.md`, `changelog.md`, `SECURITY.md`, `LICENSE.txt`, the
  `sphinx/` files and the skills ship on purpose).
- The writing skill: no rendered syntax changes.

## Evidence

1. Re-read report in the pull request: for each of the five gaps (two PlantUML sentences, two
   missing proofs, the three files), "closed here by <change>" or "already closed by #NNN, checked
   by <test>".
2. A: the runner test's spawned environment holds no `PLANTUML_ALLOWLIST_URL` address and holds
   `PLANTUML_SECURITY_PROFILE=ALLOWLIST` at the head, and fails with the environment filter (or
   this CR's fix) reverted; the renderer test passes for both paths.
3. C: the new build test passes at the head; its counter-cases fail with a message that names the
   file and the module or call. The pull request states that the test reads a rebuild of the head
   (bundle step and `listFiles`), not the VSIX file `just package` writes, and lists the files it
   read.
4. D: `just package` writes a VSIX whose entry list (`unzip -l` or the package content check
   output) has no `extension/release-notes.md`, `extension/.python-version` or
   `extension/tsconfig.vscode-min.json`, with a `release-notes.md` present at the root of the
   checkout during that run; the package content check passes with the shortened allowlist;
   `assertIgnoreContract` fails when one of the three lines is removed from `.vscodeignore`.
5. `SECURITY.md` diff reviewed against `docs/security-evidence.md` and the code at the head: each
   sentence of "Privacy" names a test or SwRS in `docs/security-evidence.md`; the profile
   sentence says "environment" for both paths and names the two Java properties for what they
   are.
6. `just requirements-lint` and `just check` pass; `just preflight` passes (static and security
   stages on Windows, CI runs the rest).
