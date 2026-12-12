# Verify CR-597 (PR 689, draft)

Head: 6db2fae5635f0ec309c785cf7f07712eebe68930

All claims below were judged at 197c7f40 and are `carried from 197c7f4` to the head 6db2fae by the restack pass at the end of this file (a rebase that changed only a context line of requirements/tiers/log.md). Unless said. Machine: Windows (no `just ci-embed`, no Chromium run here; the forge's `embed`
job is the proof of the scenarios). Scratch (CI artifact, logs, unpacked package) is under `work/scratch/`, not published.
Evidence kept: `verifier/evidence/size.json` (from the `embed` job's artifact `reports-embed-attempt-1`, run 48910311748).

## 1. Forge checks at the head (197c7f40)

Command: `gh pr checks 689` and `gh run view 48910311748 --json headSha` -> headSha 197c7f40c60825c5956a65e61d8a83cb9ad4c317.

- pass: embed (2m4s), security (3m0s), static (7m53s), static-windows (6m54s), visual, visual-2, visual-3, visual-4, viewer-graph, visual-scope, report, checks.
- skipping by design: integration, acceptance, perf, stress, gallery, pages, release, release-check, tag-release, toc-loop.
- `embed` job log (`gh run view 48910311748 --job 150423686055 --log`): `ci-embed: passed`; `ℹ tests 19, pass 18, fail 0, todo 1`.
  The 14 scenarios all appear: 1 (thin entry), 2 (text only), 3 (full document, pass) plus "scenario 3 (open)" (todo), 4 (two tests),
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14 (Vite dev server), plus 3 package tests (name and version, licences, JS only and no URL loading).
- The todo is the Ajv gap: `# gap in the core: Ajv compiles with the Function constructor` and the printed text `✖ Schema validation failed to run: Evaluating a string as JavaScript violates ... 'unsafe-eval'`.
- `security` job log: `plugin-scanner 3.61.0: 0 critical, 5 high ... (new 0, allowed 5, stale allowances 0)`; `gitleaks: 2 findings in unpacked embed package, 2 allowed`; `security-scan: passed ... (blocking findings 0, failures 0)`. No DANGEROUS_DYNAMIC_EXECUTION finding is new: the round-4 fix holds.
- Pre-push note: `before first push at 197c7f4: just check: pass` (cited, not re-run).
- Long gate: none run at this head (`handoff CR-597`: `[ ] long gate passed`; the `ship` log line says `off=['no long gate passed at 197c7f4']`). Not run by me: no gate name is configured.

## 2. `just package-embed` at the head (run here, Windows)

Command: `just package-embed` -> exit 0, last lines `embed-package: 248 source files of the package scanned for dynamic code evaluation`, `embed-package: out/reports/package/markdown-okf-schema-studio-embed-1.16.0.tgz`.
Unpacked with `tar -xzf` into `work/scratch/unpack/`:

- Files: `index.js` (310 bytes), `index.d.ts`, `LICENSE`, `THIRD-PARTY-NOTICES.md`, `package.json`, 17 other `.js` chunks (chunk-*, dist-*, drawio, excalidraw, katex, mermaid, page, plantuml, render-worker, runtime, styles, vega, webStudio). Extension count: 19 js, 1 json, 1 md, 1 ts, LICENSE. No other file type.
- `index.js` is `import"./chunk-YVSA2ZOB.js";async function n(t){...await import("./page-M6PAG2BE.js")...}async function s(t,e){let{createWebStudio:i}=await import("./webStudio-R6KDVTS5.js");...}export{s as createStudio};` -> thin entry, host loaded by dynamic `import()` at the first call.
- `package.json`: name `markdown-okf-schema-studio-embed`, version `1.16.0` (equal to the root's), `type: module`, `exports["."]` with `types` and `import`, `sideEffects: false`, `license: MIT`, no `dependencies`, description says "Experimental".
- `grep -rl "import\.meta\.url" .` -> no file.
- `index.d.ts`: 110 lines, `grep -E "^\s*(import|export .* from)"` -> none: one file.
- `THIRD-PARTY-NOTICES.md`: 301 entries (`## name@version (licence)`), including katex, @excalidraw/excalidraw, draw.io@v32.7.10, @plantuml/core, ajv; 41 entries say "This package ships no licence file" (the PR's 41 is right).
- `new Function(`/`eval(` text in the built chunks: found in `webStudio-*.js`, `render-worker-*.js`, `drawio-*.js`, `vega-*.js`; the hit in webStudio and the worker is Ajv (`this.opts.code.process ... new Function`), i.e. a vendored package, not `src/`. The build check scans the 248 `src/` input files of the metafile only (as the spec says); none matched. No unit test covers the eval check or the licence check (only import.meta.url and the allowed-files check have one): `test/build/embedPackageChecks.test.ts`, 2 tests.
- Unit tests: `node --test out/test/build/embedPackageChecks.test.js out/test/build/checkMarkers.test.js out/test/build/unitGlobs.test.js` -> `tests 17, pass 17, fail 0`.

## 3. `just embed-api-check`

- Green: `embed-api-check: docs/embed/api.d.ts matches the declaration of the sources`.
- Red: appended `export type Extra = string;` to `docs/embed/api.d.ts` (backup restored afterwards): output `docs/embed/api.d.ts differs from the declaration of the sources ...` with the diff `-export type Extra = string;`, `error: recipe embed-api-check failed ... exit code 1`.
- Restored: `git status --short` empty; second run green again.

## 4. Claims of the spec and of the PR Deliverables

| Claim | Judged at | Proof |
| --- | --- | --- |
| Package built by `just package-embed`, ESM only, thin `index.js`, one `index.d.ts`, chunks by dynamic `import()`, LICENSE, notices | 197c7f40 | section 2 |
| Build checks (import.meta.url, allowed files, eval / new Function in `src/` code, d.ts imports, licence) | 197c7f40 | code `scripts/embed-package.mjs` (`buildChecks`, `ownSources`, `apiDeclaration`, notices fail on missing licence); unit tests for the first two only; the build passes (section 2) |
| API snapshot `docs/embed/api.d.ts` and `just embed-api-check` (in `just check`) | 197c7f40 | section 3; justfile line 250 `embed-api-check:format` in the `check` step list |
| Release-notes rule "Embedding API" | 197c7f40 | `uv run --no-sync pytest test/build/test_release.py test/build/test_workflows.py test/build/test_embed_workflow.py test/build/test_gitleaks_binary.py test/build/test_security_scan_summary.py test/build/test_visual_scope.py -q` -> `383 passed`; new tests in the diff: refused without section, accepted with it (2 headings), unchanged needs none, first snapshot refused, tagged version not checked |
| Release workflow builds the package and attaches the `.tgz` before Open VSX | 197c7f40 | diff of `.github/workflows/release.yml`: step `npm run package:embed` after `npm run package`, `out/reports/package/markdown-okf-schema-studio-embed-*.tgz` in the attach step's `files`; `test_release_builds_the_embed_package_and_attaches_its_tgz` passes. A real run and a real GitHub release: **UNVERIFIED** (cannot be run here) |
| Security scan scans the `.tgz` | 197c7f40 | `security` job log: `gitleaks: 2 findings in unpacked embed package, 2 allowed`; locally `scripts/gitleaks_scan.py --embed <tgz>` -> `out/security/embed`, `leaks found: 2` (the two allowed by the two `.gitleaks.toml` allowances in the diff) |
| Sample app `examples/embed-vite` (React + Vite, exact versions, no vite config, `serve.mjs` CSP, no CORS, second origin) | 197c7f40 | `package.json`: react 19.3.1, react-dom 19.3.1, vite 8.4.2; folder holds no `vite.config.*`; `serve.mjs` header comment; the 14 scenarios pass in CI (section 1) |
| `just ci-embed` and the `embed` job, `size.json`, a screenshot per step | 197c7f40 | section 1; artifact holds `embed/size.json`, `embed/screenshots/*`, `embed/logs/*` |
| `docs/embed/README.md`, README line, CHANGELOG line with PR #689 | 197c7f40 | diff read; CHANGELOG line names `PR #689, issue #413` |
| SwRS LIFE-212 to LIFE-217 | 197c7f40 | six files present, markers in `src/host-web/index.ts`, `scripts/embed-package.mjs`, `scripts/release_notes.py`, `test/embed/*`, `test/build/*`; `just requirements-lint` ran (last line `use case diagrams: 100 StRS checked, all parse`); `just requirements-update` clean is a CI `static` proof |
| `.vscodeignore` keeps `docs/embed` and `examples` out of the VSIX; VSIX unchanged | 197c7f40 | `vsce ls --no-dependencies` at the head and on an export of the base branch (`git archive`): the list outside `out/` is identical (74 files each), no `docs/embed` or `examples/` path in the head's list |
| Dependabot, `just dev/update/audit` cover the sample's lock | 197c7f40 | diff: `.github/dependabot.yml` second npm entry `/examples/embed-vite`, `justfile` lines 52, 84, 147-149, 258 |
| Autonomous decision: no `packageEntry.ts`, `src/host-web/index.ts` is the entry | 197c7f40 | spec says `packageEntry.ts`; diff of `src/` is one marker line in `index.ts`; stated in the PR body. Accepted as a disclosed deviation |

## 5. The Known gap (Ajv under the CSP, scenario 3 todo)

Accurate in the PR body and in `docs/embed/README.md` ("Known limit: schema validation under a policy without 'unsafe-eval'"): CI log shows the exact text `Schema validation failed to run: Evaluating a string as JavaScript violates ... 'unsafe-eval'`; the artifact's `03-schema-and-policy.console.log` holds `Error compiling schema, function code` and `securitypolicyviolation script-src eval`; screenshot `03-full-document/01-full-document-drawn.png` shows the red line and the badge `✖ 1`. The doc says it is reported "without failing the job", which is what the `todo` does.

## 6. Failed claims

### F1. Stated size of the package is wrong

PR body, Impacts: "package `.tgz` 9.8 MB". Measured: `verifier/evidence/size.json` `tgz.raw` = 10057269 bytes (10.1 MB; 9.6 MiB); the local build prints `9821.6 kB` where kB is 1024 bytes (the number 9.8 comes from dividing 9821.6 by 1000). `docs/embed/README.md` says 9.6 MB for the same file. The host (4.1 MB, 776 kB) and the worker (4.2 MB, 759 kB) figures match `size.json` in decimal units (4133138 / 775980; 4247920 / 759306). So the PR body and the doc use different units (decimal against binary, both written MB / kB), and the PR's tgz figure matches neither.

### F2. The scenario 3 assertion is narrower than the spec, and the PR body does not say so

Spec scenario 3: "no CSP violation in the console (this is the proof that no engine needs `unsafe-eval`)". The test (`test/embed/rendering.test.ts`, `unexpectedProblems` in `test/embed/sampleHarness.ts`) drops every `style-src` violation and the Permissions-policy `unload` message. In the artifact `embed/logs/03-full-document.console.log` there are 13 `Applying inline style violates ... style-src 'nonce-...'` or `securitypolicyviolation style-src-attr/elem inline` lines. SwRS LIFE-215 (normative text and scenario S1) and the PR's "Known gaps" say the only violation is the schema validator. The comment in the harness says Mermaid and PlantUML set inline styles "in VS Code as well", but this decision (and the 13 violations) appears nowhere in the PR body (Autonomous decisions, Known gaps) or the docs (`docs/embed/README.md` says "No engine needs 'unsafe-eval'", true, and does not mention the inline-style violations of the frame). A decision that narrows a spec'd assertion is undisclosed.

## 7. Unverified here

- A real release workflow run and a real GitHub release with the `.tgz` attached.
- `just ci-embed` end to end on this machine (Linux job only); I rely on the forge's job log and artifact at this head.
- `just requirements-update` clean and `just check` (CI `static` and the Driver's pre-push note).
- The spec's VSIX evidence compares file lists only outside `out/`; a built VSIX was not compared.

## Description pass (short, at 197c7f40, body read with `gh pr view 689 --json body,headRefOid`: headRefOid 197c7f40c60825c5956a65e61d8a83cb9ad4c317)

Earlier failed claims F1 and F2 (section 6) concerned the description only; no code moved since (`git rev-parse HEAD` = 197c7f40...).

- F1 fixed: body says "package `.tgz` 10.1 MB (9.6 MiB; `docs/embed/README.md` gives it as 9.6 MB)". `size.json` tgz.raw = 10057269: /1e6 = 10.06 -> 10.1 MB; /1048576 = 9.59 -> 9.6 MiB. README line 163 (`| Package, .tgz | 9.6 MB | 9.6 MB |`) read at the head: the body's statement about the doc is true. Host 4.1 MB (776 kB) and worker 4.2 MB (759 kB) already matched (section 6).
- F2 fixed: body now has an Autonomous decision (scenario 3 tolerates `style-src` violations of Mermaid and PlantUML in the frame) and a Known gap naming 13 inline-style violations, the SwRS LIFE-215 text and `docs/embed/README.md` not mentioning them. Proof: artifact `embed/logs/03-full-document.console.log` (CI run 48910311748 at 197c7f40): 13 lines `Applying inline style violates ... style-src` (lines 6-11, 18-24) and 13 `securitypolicyviolation style-src-attr/elem inline` lines (12-17, 25-31); `unexpectedProblems` in `test/embed/sampleHarness.ts` drops every `style-src` directive line; `test/embed/rendering.test.ts` line 72-74 tolerates only those plus the Ajv eval lines. The README grep for `style-src`/inline: only the policy string at line 121, no mention of the violations: the body's "neither ... mentions them yet" is true.
- Review box: `chantier log CR-597`: `r4 inspector approved at 6d9fe504`, `r4 approved at 6d9fe504, committed as 197c7f40` (01:00:01Z, 01:00:11Z): the box text is proved.
- Local gates box: log `before first push at 197c7f4: just check: pass` (01:04:06Z). CI box: `gh pr checks 689` at 197c7f4, section 1 (all PR jobs pass, others skipped by design).
- `Fixes #413`: the ticket is present. Body renders (headings, lists, details block); no image. Deliverables and Changes match the diff read in section 4. Known gaps carry the `**UNVERIFIED:**` Ajv claim; the release run is not claimed anywhere in the body beyond "The release workflow builds ... and attaches" (Deliverables), proved by the diff and test, run itself unverified (section 4).
- Decisions: no packageEntry.ts, one d.ts, 41 packages without licence, gitleaks allowances, scenario 3 tolerance: all in the diff, none invented.

Result: every stated fact is proved by this file or the forge; no gap is left out; the two fixes are accurate.

## Wording

Wording: Autonomous decisions: "13 lines in the `embed` job's console log" -> "13 violations, each logged twice, in the `embed` job's console log" (the log holds 26 lines with `style-src`)
Wording: Autonomous decisions: "fails on any other violation (including `script-src`)" -> "fails on any other violation (including `script-src`), but the schema validator's `script-src` eval one (see Known gaps) and the frame's `unload` permissions-policy message" (rendering.test.ts line 17 AJV_EVAL, sampleHarness.ts line 317)
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code): ..." -> checked; proof: the `embed` job (19 tests, 18 pass, 1 todo) and 383 build tests at 197c7f40 (sections 1 and 4)
Wording: Test plan: "- [ ] Requirements: SwRS LIFE-212 to LIFE-217 added ..." -> checked for the six SwRS and markers (section 4); `just requirements-update` clean is the CI `static` job's proof
Wording: Test plan: "- [ ] Changelog: ..." -> checked; the CHANGELOG line names `PR #689, issue #413` (section 4)
Wording: Impacts: "No visual change." -> keep (VSIX file list identical to the base outside `out/`, section 4)
Wording: docs/embed/README.md: "| Package, `.tgz` | 9.6 MB | 9.6 MB |" -> state the unit (MiB, 1024 bytes) or the decimal figure (10.1 MB)

## Restack pass (head 6db2fae5635f0ec309c785cf7f07712eebe68930; move 197c7f4..6db2fae, base c9d7510 -> 49ebd02)

Pushed head: `gh pr view 689 --json headRefOid` -> 6db2fae5635f0ec309c785cf7f07712eebe68930; `git rev-parse origin/chantier/batch-14/cr-597-...` -> same.

- Patch unchanged except one context: `git range-diff c9d7510..197c7f4 49ebd02c..6db2fae` -> `1: 3683d034 = 1: 576954f7`, `2: 6d9fe504 ! 2: 11b56e73` (only the requirements/tiers/log.md hunk: the `## 2026-12-12` heading is no longer added because the base has it), `3: 197c7f40 = 3: 6db2fae5`. `git diff c9d7510 197c7f4 --name-status` equals `git diff 49ebd02c 6db2fae --name-status` (82 files; 4211 against 4209 insertions = the two lines of that heading). Every file of the CR other than log.md has the same blob id at 197c7f4 and 6db2fae (loop of `git rev-parse <sha>:<file>`: no DIFF printed).
- Base brought (`git diff --name-only c9d7510 49ebd02c`): the writing-skill guideline, SKILL.md and examples.md of the skill, `test/core/render/writingSkill.test.ts`, SwRS CORE-073 and log.md. None is a file the CR touches or its proofs exercise (package, sample, release, scan) other than log.md.
- log.md: `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md` -> `requirements-log: passed`; `just requirements-lint` -> last line `use case diagrams: 100 StRS checked, all parse (Mermaid 12.4.1)`; `git diff --check 49ebd02c 6db2fae` -> clean. Head of the file: `# Update Log`, `## 2026-12-12`, CR-610 entry, blank line, `### CR-597 ...` entry.
- Forge at 6db2fae: `gh run list` run 48913068364 headSha 6db2fae5635f0ec309c785cf7f07712eebe68930, conclusion success. `gh pr checks 689`: pass: embed (2m21s), security (3m58s), static (7m11s), static-windows (8m36s), visual, visual-2, visual-3, visual-4, viewer-graph, visual-scope, report, checks; skipping by design: integration, acceptance, perf, stress, gallery, pages, release, release-check, tag-release, toc-loop. The embed job's 14 scenarios and the security scan pass again at this head, so the carried claims hold.
- Pre-push note: none for 6db2fae in `chantier log CR-597` (the last `before first push` note is at 197c7f4: `just check: pass`); not re-run (a Driver step), carried from 197c7f4 because only the log.md context moved and its two checks above pass.
- Long gate: none at 6db2fae (handoff `[ ] long gate passed`); CI is the gate for this CR per the Driver's `no_gate` note.
- Failed claims F1 and F2 (section 6): description-only, fixed in the posted body, carried from 197c7f4.

### Description at 6db2fae: NOT VERIFIED

`gh pr view 689 --json body` -> the body is the one posted at 197c7f4. `grep -n "197c7f4\|6d9fe50"` on it: lines 88, 92, 93, 94 (Test plan) name 197c7f4 and 6d9fe504, neither in the history of 6db2fae. The ship line at 86b2039 already listed the same four lines (`names 197c7f4, not in 86b2039's history`). The head moved past those proofs and the body says neither the new head nor that they are carried (rule "the head moved past a proof"). `chantier log CR-597` at 6db2fae holds no `carried from 197c7f4` note of the Driver for the review claim (last lines: the pushes of 86b2039 and 6db2fae).

Wording: Test plan: "the `embed` job (19 tests, 18 pass, 1 todo) and the build tests pass at 197c7f4" -> "the `embed` job (19 tests, 18 pass, 1 todo) and the build tests pass at 6db2fae"
Wording: Test plan: "`just check` passed before the push at 197c7f4; the PR's CI runs the rest" -> "`just check` passed before the push at 197c7f4 (carried to 6db2fae: the rebase onto the new base changed one line of `requirements/tiers/log.md`, whose checks pass); the PR's CI runs the rest"
Wording: Test plan: "inspector approved the round 4 diff at 6d9fe504, committed as 197c7f4" -> "inspector approved the round 4 diff at 6d9fe504, committed as 197c7f4 (carried to 6db2fae: same patch after the rebase)", with a Driver log note `carried from 197c7f4` added first
Wording: Test plan: "every job that runs on a pull request passes at 197c7f4" -> "every job that runs on a pull request passes at 6db2fae"
Wording: docs/embed/README.md: "| Package, `.tgz` | 9.6 MB | 9.6 MB |" -> state the unit (MiB) or 10.1 MB (open from the first pass; not a blocker)

## Verdict

NOT VERIFIED (the code and the checks hold at 6db2fae; the posted description still cites 197c7f4 and 6d9fe504 as proofs, and the Review claim has no carry note in the log).
