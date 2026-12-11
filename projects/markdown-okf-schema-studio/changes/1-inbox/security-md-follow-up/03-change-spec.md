# Make SECURITY.md exact and drop stray files from the VSIX

## Goal

Follow-up of CR-599 (PR #681). In the user's terms: `SECURITY.md` says only what the code does
and a test proves, and the VSIX ships no development file. It closes the gaps reported when
CR-599 was handed back:

1. `SECURITY.md` overstates two restrictions of external PlantUML:
   - "allows it no address": a `PLANTUML_ALLOWLIST_URL` inherited from the extension host's
     environment reaches PlantUML today, since the runner adds the renderer's variables on top of
     the host's environment (`src/core/render/plantUmlRenderer.ts`, the `env` built in
     `renderPlantUmlDiagrams`, "The runner adds these to the host's own environment.");
   - "runs ... under PlantUML's `ALLOWLIST` security profile": a `plantuml` command found on
     `PATH` (no `plantuml.jarPath`) gets that profile through its environment only (args are
     `-pipe -tsvg`); it applies only if that launcher passes the environment to a PlantUML recent
     enough to read it. `docs/security-evidence.md` already says so; `SECURITY.md` does not.
2. No test proves the "no network call of their own" sentence of `SECURITY.md` ("Privacy") for
   the extension host, and no test covers the inherited environment of the PlantUML process.
3. `release-notes.md`, `.python-version` and `tsconfig.vscode-min.json` ship in the VSIX: they are
   on `scripts/package-content-allowlist.txt` and no line of `.vscodeignore` excludes them. None is
   read by the extension at run time.

## Order and starting point

- The CR runs after every other CR of batch-14 (answer of 2026-12-11).
- It starts by re-reading the code at the head of `main` as it is after CR-605
  ("deep-analysis-review", point 3 "the PlantUML process gets a minimal environment", which gives
  the PlantUML process only an allowlist of host variables plus the `PLANTUML_*` variables the
  renderer sets). A point that CR-605 or another merged CR already closed is reported in the pull
  request ("already closed by #NNN, checked by <test>"), not redone.
- An overstated restriction is fixed by correcting the text, or by a small code change that makes
  it true when that is the smaller and safer way; a missing proof is a test (answer of the Chief of
  Staff). Applied to each point below.

## What changes

### A. The inherited `PLANTUML_ALLOWLIST_URL` (code already, test here)

- Expected after CR-605: an inherited `PLANTUML_ALLOWLIST_URL` (and any other inherited
  `PLANTUML_*` variable the renderer does not set itself) no longer reaches the PlantUML process.
  Then "allows it no address" is true and this CR only adds its proof:
  - a unit test in `test/core/render/plantUmlRenderer.test.ts` (or the test CR-605 added for the
    environment allowlist, next to it): with `PLANTUML_ALLOWLIST_URL=https://example.invalid` and
    `PLANTUML_SECURITY_PROFILE=UNSECURE` in the host environment given to the renderer, the
    environment of the started process (JAR path and `PATH` command both) holds no
    `PLANTUML_ALLOWLIST_URL` and holds `PLANTUML_SECURITY_PROFILE=ALLOWLIST`;
  - the test reads the environment the process runner actually passes to the spawn (the
    environment CR-605 makes explicit), not only the renderer's own `env` record.
- If the re-read shows the inherited variable still reaches the process (CR-605 not merged, or its
  allowlist keeps inherited `PLANTUML_*` variables), the CR does not build its own environment
  filter: it stops and asks the Chief of Staff (see the questions).

### B. The `plantuml` command on `PATH` (text)

No code change can make a user's launcher script honour the profile, so the text is corrected.
`SECURITY.md`, "Privacy", the external PlantUML bullet, says in substance:

- external PlantUML is off by default; when you turn it on in a trusted workspace, the extension
  runs the PlantUML installed on your machine and asks it for PlantUML's `ALLOWLIST` security
  profile with no allowed address: through Java properties and the environment for the configured
  JAR, through the environment only for a `plantuml` command found on `PATH`, which applies the
  profile only if it passes its environment to a PlantUML recent enough to read it;
- what that program reads is then decided by PlantUML.

The wording follows `docs/security-evidence.md` ("The `plantuml` command gets that profile
through its environment only...") and the glossary; the two documents say the same thing. If the
re-read after CR-605 shows the JAR path passes the profile differently (for example also as a
`-D` property), the text says what the code does at that head.

### C. Proof that the extension host makes no network call

A new test guards the sentence "no network call of their own" for the code that runs in the
extension host (the preview page is already covered by its Content Security Policy tests):

- Test: a build test (`test/security/`, next to `builtPackage.test.ts`, or in it) reads the host
  bundles of `out/bundle/` at the head under test, built by the project's own bundle step
  (`extension.js`, `renderWorker.js` and the `lazy/*.js` modules they load in the host), and fails
  when one of them:
  - requires a Node.js module outside an explicit allowlist kept in the test (today: `vscode`,
    `node:path`/`path`, `node:fs`, `node:fs/promises`, `node:crypto`, `node:child_process`,
    `node:worker_threads`, `node:util`, `node:os`, `process`, `url`, `buffer`, and the `ajv`
    runtime modules); `http`, `https`, `http2`, `net`, `tls`, `dgram`, `dns` and `undici`, with
    or without the `node:` prefix, are never on it;
  - calls the global `fetch`, `WebSocket` or `XMLHttpRequest` (a method named `fetch` of an
    object, as KaTeX's parser has, does not count).
  The failure message names the bundle and the module or call.
- The test has its counter-case: a bundle text with `require("node:https")` or a bare `fetch(`
  fails the check, so the check is not empty.
- `node:child_process` stays on the allowlist: its only use is the opt-in external PlantUML,
  which `SECURITY.md` already describes; the test names that reason next to the entry.
- If the build at the head under test shows a real network module or call in a host bundle, the
  CR stops and asks the Chief of Staff (a finding, not a text fix).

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
  `@tests_req` on the new test.
- C: a new SwRS with `okfreq new` in scope `trust-security`, derived from
  StRS-MDOKFSTUDIO-TRUST-006 ("...from loading anything from the network..."): "The extension
  host code SHALL load no network module and call no network API." `@tests_req` on the test;
  the `@implements_req` anchor follows `requirements/guidelines/project.guidelines.md` for a
  property of the build (for example the host bundle entries of `esbuild.mjs`), or the SwRS
  takes an `annotation_exemption` with its reason if the guidelines allow none.
- D: SwRS-MDOKFSTUDIO-TRUST-092 (what the package holds) gains the three files in the list it
  excludes, `@tests_req` unchanged on `assertIgnoreContract`'s tests.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### F. Documents

- `SECURITY.md`: B, and nothing else unless the re-read finds another sentence the code does not
  do (then reported, and fixed by the same rule).
- `docs/security-evidence.md`: the PlantUML environment bullet names the new test of A; "The
  package" names the test of C and the three excluded files.
- `CHANGELOG.md`: one line under the unreleased section (security documentation made exact,
  three development files no longer shipped), with the pull request number.

## Out of scope

- The PlantUML environment allowlist itself (CR-605).
- Any change to `.github/workflows/release.yml` or `scripts/release_notes.py`.
- A runtime network interception in a real VS Code window; the build test of C is the proof.
- Other files of the VSIX (`readme.md`, `changelog.md`, `SECURITY.md`, `LICENSE.txt`, the
  `sphinx/` files and the skills ship on purpose).
- The writing skill: no rendered syntax changes.

## Evidence

1. Re-read report in the pull request: for each of the five gaps (two PlantUML sentences, two
   missing proofs, the three files), "closed here by <change>" or "already closed by #NNN, checked
   by <test>".
2. A: the new renderer test fails on the code before CR-605 (or with the environment filter
   reverted) and passes at the head.
3. C: the new build test passes at the head; its counter-cases fail with a message that names the
   bundle and the module or call.
4. D: `just package` writes a VSIX whose entry list (`unzip -l` or the package content check
   output) has no `extension/release-notes.md`, `extension/.python-version` or
   `extension/tsconfig.vscode-min.json`, with a `release-notes.md` present at the root of the
   checkout during that run; the package content check passes with the shortened allowlist;
   `assertIgnoreContract` fails when one of the three lines is removed from `.vscodeignore`.
5. `SECURITY.md` diff reviewed against `docs/security-evidence.md` and the code at the head: each
   sentence of "Privacy" names a test or SwRS in `docs/security-evidence.md`.
6. `just requirements-lint` and `just check` pass; `just preflight` passes (static and security
   stages on Windows, CI runs the rest).

## Questions for the Chief of Staff

1. If, at the start of this CR, the inherited `PLANTUML_ALLOWLIST_URL` still reaches the PlantUML
   process (CR-605 not merged, or its allowlist passes inherited `PLANTUML_*` variables through):
   should this CR wait for CR-605, or make the small change itself (the renderer drops or
   overrides `PLANTUML_ALLOWLIST_URL` in the environment it hands the runner)?
2. Should C's build test cover the preview page bundles too, or stay on the extension host (the
   page is already bounded by its Content Security Policy, which the existing tests check)? The
   specification assumes the host only.
