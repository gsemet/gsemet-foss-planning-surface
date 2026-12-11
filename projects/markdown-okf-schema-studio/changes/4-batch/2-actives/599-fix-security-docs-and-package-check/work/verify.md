# CR-599 verification, full pass after the move

Head: 767f0267b24c038e3a8ebdccc91d3d07e96bd98e

Base: `origin/main` at `e6191726c8a11194947d97a99b508c07400b9da6`. PR:
https://github.com/gsemet/markdown-okf-schema-studio/pull/681 (draft). The remote branch is at the
same head (`git ls-remote origin`).

Previous judgment: `verify-fce6a264.md` (NOT VERIFIED: one claim). Logs of this pass are in
`verifier/` (`*-767f026.log`).

## The move

Judged SHA: `767f0267`.

`git range-diff 170f3d3d..fce6a264 e6191726..767f0267`: commits 1, 2 and 4 identical; commit 3
differs only in the context of `requirements/tiers/log.md`; one new commit, `767f0267` (the docs
fix). `git diff --stat fce6a264 767f0267 -- scripts test src package.json .vscodeignore justfile
.github` is empty: the 7 files that moved are Markdown (`docs/`, `requirements/`, `skills/`).

`git diff --stat 16d38c1b 767f0267`: one line of `requirements/tiers/log.md` (the restored blank
line). `git diff e6191726..HEAD -- requirements/tiers/log.md` adds the CR-599 entry only, apart
from the CR-598 entry and separated from it and from CR-591 by blank lines.

## The failed claim: the Restricted Mode bullets (point 2)

Judged SHA: `767f0267`. Fixed.

Command: `cat docs/security-evidence.md`

```
- includes and resources other than images come from the folder of the document only, never
  through a dot-segment below it (such as `.ssh/` or `.env`), and none when that folder is broad:
  the home folder, a folder that holds it or a file-system root (SwRS-MDOKFSTUDIO-TRUST-002, ...)
- images (`.png`, `.jpg`, `.jpeg`, `.gif`, `.webp` and `.svg` files) come from the folder of the
  document, even a broad one, and from the workspace folder unless that is broad, never through a
  dot-segment below the folder they come from (SwRS-MDOKFSTUDIO-TRUST-091, ...)
```

Checked against the normative text of TRUST-002 and TRUST-091 and against `evaluate` in
`src/core/security/resource-policy.ts` (lines 377 to 429: images reach all roots, other files the
document folder only; a broad root serves only the images of the document folder; dot-segments
are refused before and after links).

Command: `node scripts/node-test.mjs unit out/test/session/readOnlyImages.test.js ...` and
`... security out/test/security/readOnlyRoot.requirements.test.js ...`
(`verifier/tests-767f026.log`)

```
a restricted-reads preview of a document in the home folder shows the images of its own folder only   (pass)
a restricted-reads preview refuses an image outside the document folder when the workspace root is the home folder   (pass)
a restricted-reads preview still refuses an include in the home folder   (pass)
unit: tests 8, pass 8, fail 0 (with marketplaceReadme)
security: tests 28, pass 28, fail 0
```

## Point 1: the four dead modules are gone and the checks pass

Judged SHA: `767f0267`.

`git ls-tree -r --name-only HEAD src/node-services/build test/node-services/build` gives
`buildQueue.ts` and `buildQueue.test.ts` only; `git grep -nE "snapshotWorkspace|sourceTransforms"
HEAD` returns no line (exit 1). `just check` (compile, boundaries, unused exports, unit):
`gates/preflight-767f026.log` lines 10 to 42, `check: passed`.

## Point 2: the rest of the document

Judged SHA: `767f0267`.

```
test files named: 26, missing: 0        (git cat-file -e HEAD:<path>)
requirement ids named: 26, missing: 0   (git ls-files requirements/tiers/*/*/<id>.md)
git grep -nEi "sphinx|stag|spawn|isolated" HEAD -- docs/security-evidence.md   -> no line (exit 1)
git grep -n "security-evidence" HEAD -- .                                      -> no line (exit 1)
```

`git diff e6191726..HEAD -- docs/release-evidence.md` removes only "and the source/dependency
search recorded in `security-evidence.md`".

The other statements of the document (CSP, sanitizer, Restricted Mode settings, PlantUML,
package) carried from fce6a264: their lines, the code and the tests they cite are unchanged.

## Point 3: an extra entry is refused and named; nothing refused it before

Judged SHA: `767f0267`.

`pytest test/build/test_package_content_check.py test/build/test_package_secret_scan.py`
(`verifier/tests-767f026.log`): `15 passed`. The test file is on the `release-tests` line of the
`justfile` (line 284), and `release-tests` passed in the preflight log.

Refusal on a real VSIX, and the failure without the check (4 failed; base `170f3d3d` packaged an
extra file with exit 0): carried from fce6a264: script, allowlist, `package-extension.mjs` and
tests unchanged (empty diff above); logs `verifier/refusal-altered-vsix.log`,
`verifier/package-head-extra-file.log`, `verifier/tests-base.log`.

## Point 4: the shipped VSIX

Judged SHA: `767f0267`.

`just package`, exit 0 (`verifier/package-767f026.log`):

```
DONE  Packaged: out/reports/package/markdown-okf-schema-studio.vsix (263 files, 13.81 MB)
package secret scan: no finding in 263 files (223 rules)
package content check: 263 entries checked, all on the allowlist
```

`just security-scan` at the head (`gates/preflight-767f026.log`, lines 189 to 322):

```
package content check: 263 entries checked, all on the allowlist
security-scan: passed for commit 767f0267b24c038e3a8ebdccc91d3d07e96bd98e (blocking findings 0, failures 0)
```

## Point 5: the TRUST-092 tests pass unchanged

Judged SHA: `767f0267`.

`git diff --stat e6191726..HEAD -- test/security .vscodeignore SECURITY.md` is empty;
`builtPackage` and `package-contract` pass (in the 28 security tests above).

## Point 6: requirements

Judged SHA: `767f0267`.

`gates/preflight-767f026.log`: `check-requirement-ids: passed (1 ids added, 45 refs compared)`,
`check: requirements-lint passed (334.8 s)`. Markers carried from fce6a264: the marked files are
unchanged.

## Point 7: preflight

Judged SHA: `767f0267`.

`gates/preflight-767f026.log`, first line `767f0267b24c038e3a8ebdccc91d3d07e96bd98e`, last line
`exit=0`; run by hand (the project names no `chantier gate`, so `$CHANTIER handoff CR-599` still
shows the older log as the last gate log and its notes record this pass).

```
ci-static: passed
security-scan: passed for commit 767f0267b24c038e3a8ebdccc91d3d07e96bd98e (blocking findings 0, failures 0)
ci-security: passed
preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them
```

CI at the head (`gh pr checks 681`): `static`, `static-windows`, `security`, `visual`, `visual-2`,
`visual-3`, `visual-4`, `visual-scope`, `viewer-graph`, `report`, `checks` pass; the real VS Code
and release jobs are skipped.

## No visual change

Judged SHA: `767f0267`. No screenshot: the CR's diff on `e6191726` (17 files) changes no extension
behaviour; under `src/` it only deletes the two unused modules.

## PR description audit

Judged SHA: `767f0267`, the posted body read with `gh pr view 681 --json body,headRefOid`
(`headRefOid` is the head).

- Renders: headings, lists, check boxes and one Mermaid flowchart of valid syntax; no image.
- Matches the diff (`git diff --stat e6191726..HEAD`): check script and allowlist,
  `package-extension.mjs`, test and `justfile` line, `marketplaceReadme.test.ts`,
  `SwRS-MDOKFSTUDIO-TRUST-095`, the document rewrite, one sentence of `release-evidence.md`, the
  four deleted files, the CHANGELOG line.
- The new known gap: `package.json` (`untrustedWorkspaces.description`) and
  `docs/user/editing.md` name no broad-folder or dot-name exception, `docs/known-limitations.md`
  names them for images only; `docs/security-evidence.md` states both for both.
- The other known gaps and autonomous decisions: carried from fce6a264: `SECURITY.md`, `src/` and
  the release workflow are unchanged. The two Wording points of that pass are fixed in the body.
- "Local gates at 767f026": point 7. "CI green at 767f026": the check list above. "Review:
  approved at 767f026": `$CHANTIER log CR-599`, "move b12d39d..767f026 (conflict) inspector
  approved at 767f026...".
- No `STALE` mark, no image.

Wording: Test plan: "New or changed tests (they fail on the previous code): `test/build/test_package_content_check.py`, 4 failed without the check script" -> "New or changed tests (they fail on the previous code): `test/build/test_package_content_check.py`, 4 failed without the check script (at `fce6a26`; test, script and allowlist unchanged since)"

Wording: Test plan: "Requirements: `SwRS-MDOKFSTUDIO-TRUST-095` added, markers in code and tests, `just requirements-update`" -> "Requirements: `SwRS-MDOKFSTUDIO-TRUST-095` added, markers in code and tests, `just requirements-update`; requirements lint and id check passed at `767f026`"

VERIFIED

## Description pass, after the Wording fixes

Judged SHA: `767f0267`. The posted body alone, PR 681; the findings above are unchanged.

- `gh pr view 681 --json title,body,headRefOid,isDraft,baseRefName,state`: `headRefOid`
  `767f0267b24c038e3a8ebdccc91d3d07e96bd98e` (the worktree's `HEAD`), base `main`, open, draft.
- Renders (`gh api repos/gsemet/markdown-okf-schema-studio/pulls/681`, `body_html`): every section
  heading, the lists, seven checked task boxes and the Mermaid block (sent to GitHub's mermaid
  renderer, not opened in a browser). No image, so no image look.
- Both Wording lines above are in the posted Test plan as written.
- Matches the diff: `git diff --stat e6191726..HEAD`, 17 files, the same as audited above;
  `git diff e6191726..HEAD -- CHANGELOG.md` adds one `## Unreleased` entry.
- "4 failed without the check script (at fce6a26 ...)": `verifier/tests-base.log`, `4 failed`;
  `git diff --stat fce6a264 767f0267 -- scripts test src package.json .vscodeignore justfile
  .github` is empty.
- "requirements lint and id check passed at 767f026", "just preflight passed":
  `gates/preflight-767f026.log` (points 6 and 7 above).
- "CI green at 767f026": `gh pr checks 681`, every check run passes, the real VS Code and release
  jobs skipped.
- "Review: approved at 767f026": `$CHANTIER log CR-599`, 13:23:30Z "move b12d39d..767f026
  (conflict) inspector approved at 767f0267...".
- "Verified at 767f026": `$CHANTIER log CR-599`, 13:41:37Z `verdict result=VERIFIED
  head=767f0267...`; the full pass above.
- Known gaps and autonomous decisions as audited above; no `**UNVERIFIED:**` claim, no `STALE`
  mark, no `issue:` line in the CR folder.

No new Wording line.

VERIFIED

## Second description pass, after the first Test plan line changed

Judged SHA: `767f0267`. The posted body alone, PR 681; the findings above are unchanged.

- `git rev-parse HEAD`, `gh pr view 681 --json headRefOid,isDraft,state`, `git ls-remote origin
  <branch>`: all at `767f0267b24c038e3a8ebdccc91d3d07e96bd98e`; open, draft.
- `gh pr view 681 --json body --jq .body | diff - work/pr-body.md`: the one difference is the
  trailing blank line of the command's output.
- Renders (`gh api repos/gsemet/markdown-okf-schema-studio/pulls/681`, `body_html`): the headings,
  lists, seven checked task boxes and the Mermaid block. No image, so no image look.
- "4 failed without the check script (run before the last rebase; test, script and allowlist
  unchanged since)": `verifier/tests-base.log`, header `head fce6a264..., check script removed`,
  `4 failed`, file time 12:36Z; the log of `$CHANTIER log CR-599` puts the last rebase after it
  (13:15Z to 13:23Z). `git diff --stat fce6a264 767f0267 -- scripts test src package.json
  .vscodeignore justfile .github`: empty. The claim holds.
- The line carries its reason and names the earlier run by its place in time, not by SHA. No Wording
  line: `fce6a26` is not in the head's history and `ship` flags a body that names it
  (`$CHANTIER log CR-599`, 13:42:42Z); the SHA stays recorded here.
- The rest of the body: `git diff --stat e6191726..HEAD`, the same 17 files; `gh pr checks 681`,
  every check run passes, the real VS Code, release and gallery jobs skipped. The other claims are
  as judged in the pass above, at the same head.

VERIFIED
