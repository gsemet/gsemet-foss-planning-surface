# CR-699 verification

Result: VERIFIED
Head: f8b0fb6b1f6a86d33b692f224bc0a67a28737d6a
open: none

## Basis

- Head, worktree and PR 838 agree: `git rev-parse HEAD` and `gh pr view 838 --json headRefOid` both give f8b0fb6b; `git status --short` prints nothing after all probes.
- `gh pr checks 838` at f8b0fb6 (run 51998280793): every job that runs passes (static, static-unit, static-windows, static-windows-unit, security, embed, equality 1-4, visual 1-4, viewer-graph, visual-scope, report, checks). Skipped: the jobs that run on main or on release only.
- Long gate: `handoff CR-699` shows none configured in chantier.yaml. Cited instead: the forge's checks above and the Driver's `before first push at a5604ca` notes.
- Run by the Verifier: `just audit` and probes of it (C5, C6, C8, C9, C13, C14). The way out of the "not yours" rule applies: the CR changes what the audit covers. No test suite, lint or type check was run.
- Proof files are under `verifier/evidence/`. No image in this CR, none opened.

## Claims

C5 VERIFIED at f8b0fb6. `node verifier/probe.mjs <worktree>` on the lists a real `just audit` wrote (`c5-c6-real-lists.txt`):
- vsix 273, embed 281, canvas 283 packages; each holds `@excalidraw/excalidraw@0.18.1` and `nanoid@3.3.20` (every 3.x nanoid >= 3.3.18).
- `js-yaml@4.3.2` and `devlop@1.1.0` are in the canvas list only.
- No recorded version (lodash-es 4.17.21, minimatch 10.2.6, katex 0.16.47) is in any list.
- Extra check: the 25 npm packages of the build-time module `pageBuildEntry.ts` (no recorded metafile, its result becomes `preview.css`) are all in the three lists, so nothing is missed through it.

C6 VERIFIED at f8b0fb6. Same probe, on the real output of the three builds: a stray `zz-verifier-stray.mjs` in `out/bundle`, `out/embed/package`, `out/embed/page` (embed and canvas) and the canvas `build/` makes `readShippedList` throw, naming the file, the target and its build; without it each list is accepted (`c5-c6-real-lists.txt`). The prepared-folder tests passed in CI `static-unit` (`c6-c7-ci-unit-tests.txt`).

C7 VERIFIED at f8b0fb6. The 19 tests of `test/build/auditShipped.test.ts` are each `passed` in the CI artifact `reports-static-unit-attempt-1`, `unit/tests-unit.xml` (`c6-c7-ci-unit-tests.txt`). Read against the table of section 2: each of its 11 rows has a test (rows 1 to 9, unreadable range, no usable answer), plus the dependency-only package, two versions of which one ships, one advisory with two ranges, the installed pre-release, and the changed-version row with a moderate and a high advisory (`for (const severity of ["moderate", "high"])`). `judge` in `scripts/audit-shipped.mjs` uses `semver.satisfies` with `includePrerelease` and `loose`, and counts only the object `via` entries.

C8 VERIFIED at f8b0fb6. `git archive HEAD` into `out/c8/`, nanoid override removed from `package.json`, `npm install --package-lock-only`, `npm ci`, `npm ls nanoid` shows `@excalidraw/excalidraw` -> `nanoid@3.3.3`; `just audit` there: exit 1, `audit of what ships: failed`, the three high advisories GHSA-28wg-ghj8-5hjv, GHSA-2v37-7h3g-55p8 and GHSA-xwg4-73v4-xw9w on `nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin` (`c8-audit-without-nanoid-override.txt`). Copy deleted afterwards. The copy had no `out/` at all, so it also shows the audit building everything from a clean tree.

C9 VERIFIED at f8b0fb6.
- Windows: `rm -rf out/bundle out/reports/shipped`, then `just audit`: exit 0, VSIX 273, embed 281, canvas 283 packages, the five recorded advisories printed, `audit of what ships: passed` (`c9-just-audit.txt`).
- Linux: CI job `static` (ubuntu-26.04) at f8b0fb6, same counts, same five records, `audit of what ships: passed` (`c9-c11-ci-static-linux.txt`).

C11 VERIFIED at f8b0fb6. `gh run view 51998280793`: `static` success, 19:38:03Z to 19:41:26Z = 3 min 23 s; audit commands 19:40:18.1 to 19:40:26.4 = about 8 s; `ci.yml` `static` `timeout-minutes: 8`, 2.4 times the job, so the limit stays. Rule 11 of `ci.guidelines.md` now records 3.1 min from run 51996360944 (the a5604ca run).

C12 VERIFIED at f8b0fb6.
- CI `static`: `requirements-lint passed (103.1 s)` and `release-tests passed (76.2 s)`, the latter holding `test/build/test_workflows.py` (`c9-c11-ci-static-linux.txt`).
- `test/build/test_embed_workflow.py` is in no CI job: carried from a5604ca: `before first push at a5604ca: pytest test/build: pass` (`gates/pytest-a5604cac.log`, `1026 passed`); since a5604ca the `audit` recipe and that test are unchanged (`git diff a5604cac HEAD`: a comment of `ci-static`, a `cwd` option, one guideline sentence).
- No existing test file is modified: the diff under `test/` only adds two files.

C13 VERIFIED at f8b0fb6. Before `just audit`: `out/bundle/zz-leftover.js` and `out/bundle/mermaid-chunks/chunk-OLDOLD00.js`, plus stale files in `out/embed/page` (with a made-up package list), `out/embed/package` and the canvas `build/`. Exit 0, same output as C9, each leftover gone after the run, `cmp` of the three lists with those of C9: identical (`c13-just-audit-leftovers.txt`).

C14 VERIFIED at f8b0fb6.
- VSIX (`vsce package`, 264 entries), embed tgz (23) and canvas `build/` (21) listed at the head (`vsix-files.txt`, `embed-tgz-files.txt`, `canvas-build-files.txt`).
- Base lists carried from 66a4949: the base was not rebuilt after the rebase; `diff` of the head's three lists with `work/evidence-base/` is empty, content-hashed chunk names included, so neither the rebase nor this CR changed a name.
- No entry matches `shipped|audit-exceptions|audit-shipped|reports/|packages.json` (0 in each).
- CI `visual`, `visual-2`, `visual-3`, `visual-4` pass at f8b0fb6; the diff holds no image and nothing under `test/visual`.

C15 VERIFIED at f8b0fb6. `git diff origin/main...HEAD -- package.json package-lock.json` (base ede76b7): one added line `"semver": "7.8.6"` in `devDependencies`, and the same line in the lock's root entry. The base lock already holds `node_modules/semver` 7.8.6, and that is the installed version. `npm ci` accepts the pair: CI `static` `just dev-ci` succeeded at f8b0fb6.

## Ids of the specification that are not claims

C1 not a claim here: left with the split (specification, "Evidence"), judged under `pins-env`.
C2 not a claim here: left with the split.
C3 not a claim here: left with the split.
C4 not a claim here: left with the split.
C10 not a claim here: left with the split.

## Also checked at f8b0fb6

- Sections 3 and 4 of the specification: five records (two `lodash-es`, two `minimatch`, one `katex`), `SwRS-MDOKFSTUDIO-DELIV-052` with markers and a `log.md` entry, the `justfile` comments, `docs/how-we-test.md`, `CONTRIBUTING.md`, `ci.guidelines.md`.
- The PR description was not judged (full pass).
