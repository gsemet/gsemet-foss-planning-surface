# CR-599 verification, full pass

Head: fce6a26415d0af9e9d182c0ce48bb4a1399c24ce

Base: `170f3d3d7b088c82eb21a7023def3e3a4933ba70`. PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/681 (draft).

Runs were made in a detached worktree of the head (set up with `just dev-ci security` and
`uv sync --group docs --group release --group requirements --inexact`, both exit 0), except where a
claim cites the preflight log or CI. Logs are in `verifier/`.

## Summary

One claim fails: the Restricted Mode section of `docs/security-evidence.md` says something false
about images. Everything else of evidence points 1 to 7 is proven.

## Failed claim: the Restricted Mode statement of the security evidence (point 2)

Judged SHA: `fce6a264`.

Command: `sed -n 73,82p docs/security-evidence.md`

```
What the preview reads and runs is narrowed:

- includes and other resources come from the folder of the document, never below a dot-directory,
  and none when that folder is the home folder, a folder that holds it or a file-system root
  (SwRS-MDOKFSTUDIO-TRUST-002, `test/security/readOnlyRoot.requirements.test.ts`);
- images also come from the workspace folder, unless that folder is broad
  (SwRS-MDOKFSTUDIO-TRUST-091, `test/session/readOnlyImages.test.ts`);
```

The two bullets say images are among the "resources" of the first one ("images also come from the
workspace folder"), so that a document in the home folder loads none. That is false, and the two
requirements the bullets cite say otherwise.

Command: `grep -n SHALL requirements/tiers/swrs/trust-security/SwRS-MDOKFSTUDIO-TRUST-002.md .../SwRS-MDOKFSTUDIO-TRUST-091.md`

```
TRUST-002: ... SHALL read includes and resources other than images from the folder of the document
  only, and none of them when that folder is the home folder of the user, a folder that contains it
  or a file-system root ... The images of such a preview are SwRS-MDOKFSTUDIO-TRUST-091.
TRUST-091: ... the extension SHALL load it from the folder of the document, even when that folder is
  broad, and from the workspace folder unless that is broad ... and SHALL grant the webview those
  folders as local resource roots.
```

Command: `node --test` on the compiled `test/session/readOnlyImages.test.ts`
(`verifier/readonly-images-head.log`)

```
a restricted-reads preview of a document in the home folder shows the images of its own folder only  (pass)
a restricted-reads preview still refuses an include in the home folder  (pass)
tests 7, pass 7, fail 0
```

The document therefore states a stronger restriction than the code has: from a document in the
home folder the webview is granted that folder for images. A fix that matches both requirements:
"includes and resources other than images come from the folder of the document, ... and none when
that folder is the home folder, ...;" then "images come from the folder of the document, even a
broad one, and from the workspace folder unless that is broad".

## Point 1: the four dead modules are gone and the checks pass

Judged SHA: `fce6a264`.

Command: `git ls-tree -r --name-only HEAD src/node-services/build test/node-services/build`

```
src/node-services/build/buildQueue.ts
test/node-services/build/buildQueue.test.ts
```

Command: `git grep -nE "snapshotWorkspace|sourceTransforms" HEAD -- .` returned no line (exit 1).
At the base, `git grep -nE "implements_req|tests_req" 170f3d3d -- <the four files>` returned no line
(exit 1), and the only imports found in `src`, `test`, `scripts`, `*.json`, `*.mjs` and the
`justfile` are inside those four files.

`just check` (TypeScript, boundaries, unused exports, unit): `gates/preflight-fce6a26.log`

```
check: compile passed (11.2 s)
check: check-boundaries passed (16.1 s)
check: check-exports passed (3.8 s)
check: unit passed (145.6 s)
check: passed
```

## Point 2: the rest of the document

Judged SHA: `fce6a264`. All claims other than the failed one above.

Commands: extract every `test/...` path and every requirement id from
`docs/security-evidence.md`, then `git cat-file -e HEAD:<path>` and
`git ls-files requirements/tiers/*/<id>.md`.

```
test files named: 26, missing: 0
requirement ids named: 26, missing: 0
```

Command: `git grep -nEi "sphinx|stag|spawn|isolated" HEAD -- docs/security-evidence.md` returned no
line (exit 1).

Command: `git grep -n "security-evidence" HEAD -- .` returned no line (exit 1): nothing points at a
section the rewrite removed. `git diff 170f3d3d..HEAD -- docs/release-evidence.md` changes one
sentence only:

```
-the focused mapping test's no-preview HTML comparison and the source/dependency search recorded
-in `security-evidence.md`.
+the focused mapping test's no-preview HTML comparison.
```

Read against the code at the head: the CSP directives match `src/core/security/csp.ts`; the
`limited` support and the five restricted settings match `package.json`; the PlantUML variables,
Java lookup and restricted lookup match `src/core/render/plantUmlRenderer.ts`; no shell is used
(`src/node-services/processRunner.ts`). The tests the document names that need a real VS Code
window (`test/integration/untrusted-suite.ts`) were checked to exist, not run.

## Point 3: an extra entry is refused and named; nothing refused it before

Judged SHA: `fce6a264`.

The real VSIX of the head with one added entry, then unaltered, then a missing file
(`uv run --no-sync python scripts/package_content_check.py --vsix <file>`,
`verifier/refusal-altered-vsix.log`):

```
package content check: unexpected entry extension/verifier-extra/draft.md
package content check: 1 of 264 entries on no pattern of package-content-allowlist.txt
exit=1
package content check: 263 entries checked, all on the allowlist
exit=0
package content check: cannot read out\nothing.vsix: [Errno 2] No such file or directory
exit=2
```

The real `just package` with a new file `verifier-extra/draft.md` in the worktree, removed after
(`verifier/package-head-extra-file.log`):

```
DONE  Packaged: out/reports/package/markdown-okf-schema-studio.vsix (264 files, 13.81 MB)
package secret scan: no finding in 264 files (223 rules)
package content check: unexpected entry extension/verifier-extra/draft.md
package content check: 1 of 264 entries on no pattern of package-content-allowlist.txt
error: recipe `package` failed on line 855 with exit code 1
```

The same check refused my own two log files the first time, when they sat under `out/`
(`verifier/package-head-own-logs-refused.log`).

Tests at the head (`pytest test/build/test_package_content_check.py
test/build/test_package_secret_scan.py`, `verifier/tests-head.log`): `15 passed`.
`marketplaceReadme.test.ts`: `pass 1, fail 0`.

They fail without the change (`verifier/tests-base.log`):

```
head, check script removed: 4 failed in 0.33s
base 170f3d3d with the head's test files: collection error, package-content-allowlist.txt not found;
  marketplaceReadme.test.js: fail 1 (ENOENT content-arguments.txt)
base 170f3d3d, `just package` with verifier-extra/draft.md: 264 files, secret scan no finding, exit=0
```

The new test is on the `justfile` line (`git diff 170f3d3d..HEAD -- justfile` adds
`test/build/test_package_content_check.py` to `release-tests`).

## Point 4: the shipped VSIX

Judged SHA: `fce6a264`.

`just package`, exit 0 (`verifier/package-head.log`; listing in `verifier/evidence/vsix-listing-head.txt`):

```
DONE  Packaged: out/reports/package/markdown-okf-schema-studio.vsix (263 files, 13.81 MB)
package secret scan: no finding in 263 files (223 rules)
package content check: 263 entries checked, all on the allowlist
```

`just security-scan`, exit 0 (`verifier/security-scan-head.log`):

```
package secret scan: no finding in 263 files (223 rules)
package content check: 263 entries checked, all on the allowlist
security-scan: passed for commit fce6a26415d0af9e9d182c0ce48bb4a1399c24ce (blocking findings 0, failures 0)
```

## Point 5: the TRUST-092 tests pass unchanged

Judged SHA: `fce6a264`.

`git diff --stat 170f3d3d..HEAD -- test/security .vscodeignore` is empty; `builtPackage` and
`package-contract` tests: `tests 18, pass 18, fail 0` (`verifier/tests-head.log`).

## Point 6: requirements

Judged SHA: `fce6a264`.

`just requirements-lint`, exit 0 (`verifier/requirements-head.log`):

```
0 files would change
main paths: 101 StRS checked, 679 SwRS citations, all valid
```

`just requirements-ids-check`, exit 0: `check-requirement-ids: passed (1 ids added, 45 refs compared)`.

Markers (`grep -n "implements_req\|tests_req"`): `scripts/package_content_check.py:38` and
`scripts/package-extension.mjs:32` carry `@implements_req SwRS-MDOKFSTUDIO-TRUST-095`;
`test/build/test_package_content_check.py` carries `@tests_req` for S1, S2 and S3.

## Point 7: preflight

Judged SHA: `fce6a264`.

Gate log `gates/preflight-fce6a26.log`, first line `fce6a26415d0af9e9d182c0ce48bb4a1399c24ce`;
`$CHANTIER handoff CR-599` shows the same head and this log as the last gate log.

```
ci-static: passed
security-scan: passed for commit fce6a26415d0af9e9d182c0ce48bb4a1399c24ce (blocking findings 0, failures 0)
ci-security: passed
preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them
```

CI at the head (`gh pr checks 681`): `static`, `static-windows`, `security`, `visual`, `visual-2`,
`visual-3`, `visual-4`, `visual-scope`, `viewer-graph`, `report`, `checks` pass; `integration`,
`acceptance`, `perf`, `stress` and the release jobs are skipped on a pull request.

## No visual change

Judged SHA: `fce6a264`. No screenshot taken: `git diff --stat 170f3d3d..HEAD` (17 files) touches
no extension behaviour. Under `src/` it only deletes the two unused modules; the rest is
packaging, tests, requirements, documentation and the changelog.

## PR description audit

Judged SHA: `fce6a264`, the posted body read with `gh pr view 681 --json body,headRefOid`.

- Renders: the sections are there, one Mermaid flowchart with valid syntax, no image.
- Matches the diff: check script and allowlist, `package-extension.mjs`, test and `justfile` line,
  `marketplaceReadme.test.ts`, `SwRS-MDOKFSTUDIO-TRUST-095`, the document rewrite, the one
  sentence of `release-evidence.md`, the four deleted files.
- "Both package checks always run": `package-extension.mjs` runs both and sets
  `process.exitCode = scan || content` (`git diff 170f3d3d..HEAD -- scripts/package-extension.mjs`).
- "4 failed without the check script": `verifier/tests-base.log`.
- `release-notes.md` on the allowlist: `.github/workflows/release.yml` lines 86 to 108 write and
  read `release-notes.md`; allowlist line 18.
- `.python-version` and `tsconfig.vscode-min.json` ship today: lines 3 and 9 of the VSIX listing.
- Known gaps: `SECURITY.md:51-52` ("allows it no address"); `processRunner.ts:19`
  (`{ ...process.env, ...options.env }`); `grep -c env test/node-services/processRunner.test.ts`
  gives 0; `sessionFactory.ts:80` (document folder under restricted reads). One bullet is out of
  date since `fce6a264` (first Wording line below; `pr-body.md` of this folder already holds the
  new sentence, the posted body does not).
- Review box: the record holds "r2 approved at 170f3d3, committed as aca2aad7", then "r3 inspector
  approved at aca2aad" and the push of `fce6a264` (`$CHANTIER log CR-599`). The box names the
  older commit (second Wording line).
- "Local gates" and "CI green" are unchecked, to be completed after this pass with points 7 above.

Wording: Known gaps: "For a file outside any workspace, PlantUML runs in and allows the folder of the document, where the requirement and the evidence document say "workspace folder"." -> "For a file outside any workspace, PlantUML runs in and allows the folder of the document, where the requirement says "workspace folder" and the evidence document names the folder only for a document of a workspace folder."

Wording: Test plan: "Review: approved, committed as `aca2aad`" -> "Review: approved, committed as `fce6a264`"

NOT VERIFIED
