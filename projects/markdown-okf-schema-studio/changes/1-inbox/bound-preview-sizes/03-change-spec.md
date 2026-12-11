# Bound the sizes read and written by the preview

## Goal

Part B of the deep analysis review follow-up (`2-backlog/P2/deep-analysis-review`), split from it
on the user's word on 2026-12-11. That item's specification (`03-change-spec.md`, already critiqued)
lists 12 points that are still open at `origin/main` `170f3d3d`. This CR takes its sections 2, 3, 4,
10 and 11, the ones on the page and its messages and on what the preview reads. When it ships:

- a schema `pattern` can no longer stall the extension host;
- a linked file is read only up to a byte cap, never whole;
- the page can no longer send an edit message of unbounded size to the host, and the user is told
  when an edit is too big to save from the preview;
- the preview page runs only the scripts the host adds with its nonce, never a script file from
  the workspace;
- a link tooltip shows a relative path, never the absolute path of the user's disk.

The other parts are separate CRs: A `deep-analysis-review` (settings and process: sections 1, 5,
9), C `narrow-frontmatter-and-watch-work` (sections 7, 8), D `fix-security-docs-and-package-check`
(sections 6, 12). This CR changes nothing of theirs.

This CR runs after the performance rework (`01-intent.md`). The line numbers below are those of
`170f3d3d`; the coder finds each place again at the head the CR starts from. A point the rework has
already closed at that head is said so in the pull request, with the file and line that close it,
and gets no change.

Adjacent work:

- CR-595 (the embeddable Studio, batch-14) adds a standalone CSP for its page and leaves VS Code's
  `createContentSecurityPolicy` unchanged. This CR runs after it and changes that VS Code function
  only; the standalone CSP of CR-595 is not touched.
- Part D rewrites `docs/security-evidence.md`, which describes the page CSP. Whichever of B and D
  lands second makes that document match the CSP of point 4.

## What changes

Order: most serious first (SEC-08, SEC-09, then the rest), as the source item's `02-answers.md`
ranks them.

### 1. SEC-08: a schema `pattern` cannot hang the extension host

Today Ajv (`src/core/frontmatter/schemaValidator.ts:6-10`, `sharedSchemaValidator`) runs the
`pattern` and `patternProperties` of workspace schemas with the native `RegExp` engine, with no time
limit, on the extension host thread (`analyzeFrontmatter`, called from
`src/session/features/rendering.ts:239`). A pattern such as `^(a+)+$` against a long value
backtracks for seconds or more.

Change:

- A schema pattern can no longer block the host for longer than a bounded time.
- The means adds no new native dependency; within that, the coder picks the way (for example a
  worker thread with a time budget, or a static refusal of patterns with nested quantifiers before
  compiling) and states the bound and the reason in the pull request.
- When the bound is hit, the field gets a validation diagnostic of severity warning that names the
  pattern and says it was not checked; the field is shown as not checked, not as an error. The rest
  of the frontmatter is still validated.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-084` (the shared validator) and a new SwRS for the bounded pattern
check (`okfreq new`).

### 2. SEC-09: a linked file is read with a byte cap

Today `linkedFileDetails` (`src/core/frontmatter/fileLinks.ts:53`) reads the whole linked target
(`files.readFile(targetPath)`, the `LinkFiles` port of `src/core/frontmatter/linkFiles.ts`) to
extract a few frontmatter fields and the marker line, whatever its size or type.

Change:

- Only the start of the target is read, up to 64 KiB, through the host's file port: a bounded read,
  like `readBoundedText` of `src/core/security/resource-policy.ts` for includes. If `LinkFiles` needs
  a bounded-read operation for this, it gains one, and the host ports and test fakes that implement
  it follow.
- A target whose frontmatter block ends inside the cap shows its fields as today.
- A target whose frontmatter block does not end inside the cap shows its fields as unavailable,
  with a reason that names the cap, as the other unreadable-target cases do.
- The marker line (`markdownMarkerLine`) is searched in the bytes read; a marker beyond the cap is
  not found, like a missing one.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-067`.

### 3. SEC-06 (rest): the page CSP allows only nonce-bearing scripts

Today `createContentSecurityPolicy` (`src/core/security/csp.ts:17`) has
`script-src ${cspSource} 'nonce-…'`, so any script file under a resource root (the workspace folder)
may run if a sanitizer gap ever lets a `<script src>` through. The sanitizer already removes every
document script (`src/core/security/html-sanitizer.ts:309`).

Change:

- `script-src` holds no host source: only the nonce, with `'strict-dynamic'` if the code-split
  Mermaid bundle needs it to load its chunks (the coder proves which, see Evidence 3). `img-src`,
  `style-src`, `font-src` and `media-src` keep `cspSource`.
- Every script the host adds (the runtime, `src/session/webview.ts:92`; the diagram bundles,
  `src/session/webviewScripts.ts`) keeps its nonce and still loads.
- `allowExternalScripts` is ignored by the sanitizer (its doc comment says so,
  `html-sanitizer.ts:43-44`): the sanitizer removes every document script whatever its value. The
  option and the `allowExternalScripts` parameter of `buildPreviewWebviewHtml`
  (`src/session/webview.ts:183`, passed on at line 254) are removed. Their callers drop the
  argument: `src/session/features/rendering.ts:275` (`!preview.restrictedReads`),
  `src/session/features/baselineDiff.ts:61` (`false`), `test/security/html-policy.test.ts:95`,
  `test/visual/renderFixtures.ts:164`, and the test callers of `buildPreviewWebviewHtml` that pass
  it positionally (under `test/page/`, `test/core/preview/`, `test/session/`, `test/probe/`,
  `test/security/trustReq.pageBuild.requirements.test.ts` and the others `grep` finds). Their
  assertions keep their intent: the html-policy test still proves a document `<script src>` is
  removed with its `blocked-script` diagnostic, and the visual fixtures of an untrusted page still
  render as before.

SwRS: `SwRS-MDOKFSTUDIO-TRUST-012`.

### 4. SEC-10 (rest): size caps on the edit messages

Today `editedText` and `originalText` (`previewEditSave`, `src/core/protocol/pageToHost.ts:274`)
and `fieldName` (`isEditRequest`, line 236) have no length bound, while other fields do
(`afterField` at most 1024 characters, line 224).

Change:

- The page message validator bounds `editedText` and `originalText` to 1 MiB each, and `fieldName`
  to 1024 characters, as `afterField` has today. The bounds are named constants of
  `src/core/protocol/` shared by the validator and the page.
- The host refuses a message over a bound like any invalid message.
- The page does not post an edit over a bound: the editor (block editor or frontmatter field
  editor) shows a message that the edit is too big to save from the preview, and stays open with
  the user's text, so nothing typed is lost.
- The page's own editors stay far below these bounds on any real document.

SwRS: `SwRS-MDOKFSTUDIO-BLOCK-259`, `SwRS-MDOKFSTUDIO-FMEDIT-016`, and a new SwRS for the message
the editor shows if neither says it.

### 5. SEC-11: link tooltips show a relative path

Today a Markdown link's hint (`applyTargets`, `src/page/modules/linkNavigation.ts:207`) shows the
path the host sends in `previewLinkTargets` (`handleDiscovery`,
`src/session/features/links.ts:214-230`): the absolute resolved path, and for a missing file the
reason `File not found: <path>`.

Change: the host sends the same relative path that frontmatter link tooltips already show
(`workspaceRelativePath`, `src/core/frontmatter/fileLinks.ts:334`: relative to the navigation root
that holds the file, else to the first root, else to the document's folder), for both the target
and the "File not found" reason. Navigation itself still uses the resolved target.

SwRS: `SwRS-MDOKFSTUDIO-TOOLBAR-085`, `SwRS-MDOKFSTUDIO-TOOLBAR-079`.

### Across the points

- Every behaviour change updates or creates its SwRS (`okfreq new`), moves the markers with the
  code, and ends with `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md` gets a line under "Unreleased" for the user-visible changes: the pattern shown as
  not checked, the linked-file cap, the too-big edit message, the relative tooltips.
- No rendered syntax changes: the writing skill is not touched.
- No new dependency.
- One pull request for this CR.

## Out of scope

- Sections 1, 5 and 9 of the source specification (part A), 7 and 8 (part C), 6 and 12 (part D).
- Every other finding of the review: fixed, obsolete or covered by the performance rework.
- The standalone CSP of CR-595.
- The sanitizer's element rules beyond removing `allowExternalScripts`.
- The caps of the other page messages, which already have bounds.
- `docs/security-evidence.md` (part D).

## Evidence

Each check fails on `170f3d3d` and passes at the head under test.

1. SEC-08: a unit test validates against `^(a+)+$` a frontmatter value that does not match: a run
   of `a` followed by `!`. Its length is sized, by a measure on `170f3d3d` written in the test's
   comment, so that the old code returns only after several seconds. The test asserts that the
   result arrives within the bound plus a margin (on `170f3d3d` it fails on that elapsed time), with
   the "not checked" diagnostic of severity warning, and that another field of the same frontmatter
   is still validated.
2. SEC-09: a unit test of the link enrichment with a target bigger than the cap asserts that at most
   64 KiB is read (a counting file port), that a target whose frontmatter ends inside the cap shows
   its fields, and that one whose frontmatter ends after it shows them unavailable with the reason
   naming the cap.
3. SEC-06: a unit test of `createContentSecurityPolicy` asserts `script-src` holds no host source;
   the integration or visual test of a page with a Mermaid diagram of a code-split diagram type
   still draws it at the head under test, which proves the bundle and its chunks still load under
   the new policy. `grep allowExternalScripts src test` finds nothing.
4. SEC-10: unit tests of the page message validator: each of `editedText`, `originalText` and
   `fieldName` at its bound is accepted, one character over is refused. A page test (`test/page/`)
   saves a block edit over the cap: no `previewEditSave` is posted, the editor shows the too-big
   message and stays open with its text; the same for a frontmatter field editor.
5. SEC-11: a session test of link discovery asserts the target and the "File not found" reason are
   relative, with no absolute prefix, for a file inside the workspace and for a standalone document.
6. `just preflight` passes (static and security stages on Windows; CI runs the rest, including the
   integration, acceptance and visual jobs with `gh workflow run ci.yml --ref <branch> -f heavy=true`
   on the branch).

## Questions for the Chief of Staff

None. Every open question of the source specification that touches this part is settled in its
`02-answers.md`: the bound without a native dependency and the warning (Q2, Q3), the caps (Q4), the
editor message (Q9), the split into four CRs (Q5).
