# Close the file-access and URL bypasses of cyber group 1 (MEDIUM)

## Goal

This CR covers the MEDIUM findings of group (1) in the cyber-analysis scanner report
(`2-backlog/P2/cyber-analysis/report.md`), plus the sibling string splices the Chief of Staff added
on 2026-12-09. The goal, in the owner's words: a document opened in the Studio must not be able
to read a file it should not reach, or put live markup or a script URL into a page.

The owner's rules for the fix are in `cyber-analysis/01-request.md` and in the owner's words of
2026-12-09:

- no cost to performance, maintenance or complexity;
- nothing the user can notice, and no behaviour change;
- no new vulnerability;
- a fix with strictly no impact on behaviour, on the user's cases or on performance is done at
  once;
- a fix that needs a choice (a limit, a behaviour, a compromise) goes to the owner as a
  question and does not block the others.

Each finding is classed below as **done here** or **held for a question**.

| Finding | Where | Class |
| --- | --- | --- |
| `5a10dd1d` `$` replacement pattern in `setPreviewStatus` | `src/core/preview/previewStatus.ts` | done here |
| Sibling splices on `</head>`, `<body…>`, `</body>` | `src/session/webview.ts`, `src/session/webviewScripts.ts` | done here |
| `426006b6` disguised `javascript:` URL in the HTML export | `src/core/export/exportContent.ts` | done here |
| `9b9265a4` gaps of the PlantUML JAR include check | `src/core/render/plantUmlIncludes.ts` | done here, except the fail-open limits (Q1) |
| `376e1f02` restricted reads not applied to the PlantUML JAR | `src/core/render/renderPipeline.ts`, `plantUmlRenderer.ts` | held (Q2) |
| `09d0a977` schema `$ref` leaves the schema folder | `src/core/frontmatter/okfFrontmatter.ts` | held (Q3) |

The code was read at `main` 970f3d09.

## What changes

### 1. A tag finder that attribute values cannot fool (new: `src/core/security/htmlTagScan.ts`)

**The defect.** Every page goes through `rewriteSphinxHtml`, which serializes the page with
parse5. parse5 leaves `<` and `>` unescaped inside a double-quoted attribute value. The sanitizer
keeps `<meta>`, `<title>` and `<style>`, and their attributes. Raw HTML at the top of a document
becomes the page's head. So a head attribute can hold the text `</head>` or `<body>`, and four
splices that look for the first match of a regular expression can land inside that attribute:

- `injectAccessibilityStyles` (`src/session/webview.ts:96-102`): the first `</head>`.
- `injectPreviewThemeControl` (`src/session/webview.ts:104-113`): the first `<body…>`.
- `setPreviewStatus` (`src/core/preview/previewStatus.ts:90-91`): the first `<body…>`.
- `injectRuntimeTags` (`src/session/webviewScripts.ts:9-17`): the first `</body>`, then the first
  `</html>`.

The text spliced in holds `"`. That ends the attribute value early, and whatever the attribute
held after it becomes live markup. Example: `<meta name="a" content="<body><img src=x>">` leaves a
live `<img>` in the page after the theme control is spliced in. The Chief of Staff simulated this
with parse5.

**The fix.** Add a small module, `src/core/security/htmlTagScan.ts`, that finds the real tag in
serialized HTML with one forward scan and no second parse. It has two functions:

- **`findHeadEnd(html): number | undefined`.** It returns the index of the first real `</head>`
  end tag, or `undefined` when there is none.
- **`findBodyStart(html): { start: number; end: number } | undefined`.** It returns the span of
  the first real `<body>` start tag, with or without attributes.

Both functions scan from index 0 and stop at the first match, so their cost grows with the size
of the head, not the body. They read the markup the way the HTML tokenizer does:

- A comment (`<!--` … `-->`) and a doctype (`<!` … `>`) are skipped whole.
- A start tag is read through its attributes, up to its closing `>`. An attribute value is skipped
  whole, whether it is double-quoted, single-quoted or unquoted, and a `>` inside a quoted value
  does not end the tag. The parse5 serializer always writes `name="value"`, but the scan also
  accepts the other two forms, because the PlantUML diagrams are spliced in before some of these
  injections.
- After the start tag of a raw-text element (`script`, `style`, `xmp`, `iframe`, `noembed`,
  `noframes`, `noscript`, `plaintext`), the scan skips to its end tag, ignoring case.
- Text is skipped. A real `<` in text is always serialized as `&lt;`.

Each splice then uses these functions:

- **`injectAccessibilityStyles`.** It inserts the style at `findHeadEnd(html)`. When there is no
  head end, the HTML comes back unchanged, as today.
- **`injectPreviewThemeControl`.** It inserts the toolbar and the sticky headings right after
  `findBodyStart(html).end`. When there is no body start, the HTML comes back unchanged, as today.
- **`setPreviewStatus`.** It inserts the status markup right after `findBodyStart(withoutStatus).end`,
  by string concatenation. The status markup is no longer the replacement string of `replace`
  (see section 2). When there is no body start, the markup is appended, as today.
- **`injectRuntimeTags`.** It inserts the tag before the **last** `</body>`, found with a
  case-insensitive `lastIndexOf`. When there is none, it uses the last `</html>`. When there is
  neither, it appends, as today. Nothing follows the real body end in a serialized page but
  `</html>`, so the last `</body>` is always the real one. On a page with a single `</body>`, the
  first and the last are the same, so nothing changes.

**Why nothing changes for the user.** On a page whose attributes hold no `</head>` and no `<body`,
the first real tag is the first regex match. Each splice puts its text at the same index as
today, so the output is byte-for-byte the same. **Why performance holds.** There is no new parse.
The head scan is linear and stops at the head end, and the body end is one `lastIndexOf`.

Add the JSDoc of the module. It says the module finds tags in serialized page HTML without being
fooled by attribute values, comments or raw text, and that it never parses. Keep the existing
`@implements_req` markers of each function it changes. Add
`// @implements_req SwRS-MDOKFSTUDIO-TRUST-011` above `findHeadEnd` and `findBodyStart`.

### 2. `setPreviewStatus`: the `$` replacement pattern (`5a10dd1d`)

`withoutStatus.replace(/(<body…>)/iu, `$1${markup}`)` reads `$'`, `` $` `` and `$&` in `markup`
as replacement patterns. `escapeHtml` leaves `$` as it is. So a diagnostic message such as
`Notebook output #tbl:$' …`, made from `![x](#tbl:$')`, copies the rest of the page into the
status. That copy includes the nonced scripts, and the page grows by the page size for each
token, which is quadratic.

Section 1 already removes the replacement string. `setPreviewStatus` builds its result as
`withoutStatus.slice(0, end) + markup + withoutStatus.slice(end)`, so a `$` in `markup` stays
plain text. The removal of the old status `aside`, at `previewStatus.ts:86-89`, is unchanged.

Audit the other `replace` calls of `src/core/preview/` and `src/session/` whose replacement
string holds text taken from a document. Each one found is turned into a replacer callback, and
the PR body lists them. `injectPropertiesTable` (`src/session/webview.ts:126`) already uses a
callback.

### 3. HTML export: disguised script URLs (`426006b6`)

In `guardAttributes` (`src/core/export/exportContent.ts:280-288`), the check
`/^\s*javascript:|vscode-(?:webview|resource|cdn)/iu` misses three cases:

- `java\tscript:`: a browser removes every tab, LF and CR from a URL before it reads the scheme.
- `\x01javascript:`: a browser trims leading C0 controls and spaces.
- `<set attributeName="href" to="javascript:…">`: the SMIL attributes `to`, `from`, `values` and
  `by` are not in `URL_ATTRIBUTES`.

The fix:

- **A scheme test that matches the browser.** Add a function `isScriptUrl(value)`. It removes
  every U+0009, U+000A and U+000D, trims leading and trailing U+0000–U+0020 and whitespace, and
  then tests `/^javascript:/iu`. `guardAttributes` drops a URL attribute when `isScriptUrl` is
  true, or when the raw value matches `vscode-(?:webview|resource|cdn)`, as today.
- **The SMIL animation values.** An attribute named `to`, `from` or `by` is dropped when
  `isScriptUrl(value)` is true. An attribute named `values` is split on `;`, and it is dropped
  when any item is a script URL.

Every value that is not a script URL keeps its attribute, so the export of a normal page does
not change. `URL_ATTRIBUTES` stays as it is.

### 4. PlantUML JAR include check (`9b9265a4`, without the limits held in Q1)

`findEscapingPlantUmlInclude` (`src/core/render/plantUmlIncludes.ts:142-205`) runs before any
PlantUML JAR process starts. The fixes below make the check see every include and file read
that PlantUML acts on. An include inside the workspace is still passed through, so a diagram
that renders today still renders.

- **Line breaks.** Split on `/\r\n|\r|\n/u`, so a lone CR is a line break. Java's `readLine`
  treats it as one.
- **Comments and continuations.** PlantUML's preprocessor removes block comments (`/'` … `'/`,
  on one line or across several) and joins a line that ends with `\` to the next. Each text is
  checked twice: once as written, as today, and once with the block comments removed and the
  continuation lines joined. A refusal in either pass refuses the diagram. The check only adds
  refusals, so it never accepts less than today.
- **Selectors.** `includeFile` cuts the name at the first `!` or `#`, but PlantUML cuts it only
  at the last `!`. Check both forms of the name: the current one, and the one cut at the last
  `!` only. If either form leaves the workspace, the diagram is refused. Example:
  `!include dummy#1/../../secret.puml` resolves out of the workspace in the second form.
- **`!define` macros.** Collect the `!define` and `!definelong` lines of the text being checked.
  In an include argument, replace each word that an object-like `!define NAME value` defines, and
  check the result. When a word in the argument is defined in any other way (a macro with
  parameters, a `!definelong`, or several definitions), the include is refused with the existing
  "computed and cannot be checked" message. A diagram whose macro builds a path that stays
  inside the workspace still renders.

  SwRS-MDOKFSTUDIO-DIAG-084 already refuses an include that a function or variable computes. A
  `!define` macro is one more way to compute it, which the check missed until now.
- **File reads that are not `!include`.** Check these the same way as an include. A literal path
  is resolved from the workspace root and from the including file, and must stay inside. A
  computed argument gets the "computed" message. A URL is passed through.
  - **`%load_json("path")`** (also with single quotes): the file is checked but not read
    further.
  - **`!theme NAME from DIR`**: the file `DIR/puml-theme-NAME.puml` is checked and read further
    like an include.
  - **`<img:path>` and `<img:path{…}>`** in a diagram line: the image file is checked but not
    read further.

  The refusal message names the path, with the existing wording, for example
  `PlantUML include "../x.json" is outside the workspace folder and was not read.`

The depth limit (8), the file limit (64), and the handling of an included file that is too
large or unreadable do not change here; see Q1.

The JSDoc of `findEscapingPlantUmlInclude` must list the constructs it checks. Keep the marker
`// @implements_req SwRS-MDOKFSTUDIO-DIAG-084`.

The cost is a few more scans of a diagram's text. They run only for JAR diagrams, before the
process starts, so performance holds.

### 5. Requirements (`requirements/`)

Add a scenario to each of these four SwRS. Each new scenario goes into the frontmatter
`scenarios:` list (one entry per heading, `project.guidelines.md`) and into `### Verification notes`.

- **SwRS-MDOKFSTUDIO-TRUST-011**
  (`requirements/tiers/swrs/trust-security/SwRS-MDOKFSTUDIO-TRUST-011.md`): add
  `S3 (boundary): An attribute value cannot carry markup out of the page head`. In a page built
  from a document whose head attributes hold `</head>`, `<body>` or `</body>` followed by `<img src=x>`,
  the browser's document has:
  - no element from that attribute;
  - one accessibility style, as the last element of the head;
  - one toolbar, as the first child of the body;
  - the runtime scripts as the last elements of the body.
- **SwRS-MDOKFSTUDIO-LIFE-059**
  (`requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-059.md`): add
  `S7 (boundary): A dollar sign in a diagnostic stays text`. A diagnostic whose text holds `$'`,
  `` $` `` or `$&` shows those characters as written. The page keeps one copy of its scripts, and
  its length grows only by the status markup.
- **SwRS-MDOKFSTUDIO-TOOLBAR-136**
  (`requirements/tiers/swrs/toolbar-navigation/SwRS-MDOKFSTUDIO-TOOLBAR-136.md`): add
  `S4 (refusal): A disguised script URL is dropped`. The cases are `java&#x09;script:`, a leading
  `&#x01;`, and an SVG `set` or `animate` whose `to`, `from`, `by` or a `values` item is a
  `javascript:` URL. None of them reaches the exported file. An ordinary `https:` link and a
  `values="0;1"` are kept.
- **SwRS-MDOKFSTUDIO-DIAG-084**
  (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-084.md`): add
  `S9 (refusal): An escaping read hidden from a plain line check`. Its rows cover an include
  behind a block comment, behind a line continuation or after a lone CR; a `!define` path; a
  `#` in a folder name; `%load_json`; `!theme … from`; and `<img:…>`. Each one leaving the
  workspace is refused before any process starts, and the same construct inside the workspace
  renders.

  In the second sentence of the description and the normative text, change "an include
  directive" to "an include directive, a `%load_json`, a `!theme … from` or an `<img:…>`". Also
  add "comments, line continuations and `!define` macros included" to that sentence.

Then:

- Run `just requirements-update` and commit its generated files.
- Add a dated entry to `requirements/tiers/log.md`: "Added TRUST-011 S3, LIFE-059 S7,
  TOOLBAR-136 S4 and DIAG-084 S9 (cyber findings 5a10dd1d, 426006b6, 9b9265a4 and the page
  splices)".

### 6. Tests

Every new test carries the `// @tests_req` of its scenario.

- **`test/security/htmlTagScan.test.ts`** (new, `TRUST-011#S3`):
  - `findHeadEnd` and `findBodyStart` skip a `</head>` or a `<body>` inside a double-quoted,
    single-quoted or unquoted attribute value, inside a comment, and inside a `<style>` or
    `<script>`.
  - Both find the real tag, in any case.
  - Both return `undefined` when the tag is absent.
- **`test/security/trustReq.pageBuild.requirements.test.ts`** (`TRUST-011#S3`): write each vector
  as the first line of a Markdown file. The vectors are a `<meta>` whose `content` holds
  `<body><img src=x>`, `</head><img src=x>`, or `</body><img src=x>`. For each one, render it with
  `renderPreviewDocument`, build the page with `buildPreviewWebviewHtml` with the scroll context
  on (so the theme control is injected), then call `setPreviewStatus`, and parse the result with
  parse5. Check that:
  - the document has no `img` element;
  - the accessibility style is the last element of the head;
  - the toolbar is the first child of the body;
  - the `preview.js` script is among the last elements of the body.
- **Same file, normal page** (`TRUST-011#S3`): a normal Markdown file still gets each injected
  piece at the same place: the style just before `</head>`, the toolbar right after `<body>`, the
  scripts just before `</body>`. The existing tests of `test/security/` and `test/core/preview/`
  pass unchanged.
- **`test/core/preview/previewStatus.test.ts`** (new, `LIFE-059#S7`): call `setPreviewStatus` on a
  full page with diagnostics holding `$'`, `` $` ``, `$&` and `$1`. Check that:
  - each diagnostic's text is shown as written;
  - the page has one `script` element per original script;
  - the result's length is the input's length plus the status markup's.
- **`test/core/export/htmlExport.test.ts`** (`TOOLBAR-136#S4`): build an export from the report's
  snapshot (the tab, the C0 control and the SMIL `set`), plus an `animate` with
  `values="0;javascript:alert(1)"`. Check that the file holds no `javascript` text in any form,
  and that `https:` links and `values="0;1"` are kept.
- **`test/core/render/plantUmlJarIncludes.test.ts`** (`DIAG-084#S9`): one test per row of S9,
  using the fake files of the existing tests.
  - Each escaping form returns a refusal.
  - The same form pointing inside the workspace returns `undefined`.
  - A `!define` with parameters used in an include returns the "computed" message.

### 7. CHANGELOG

Add the `## Unreleased` line of the fix to `CHANGELOG.md`, with its `(CR-…, PR #…)` references, as
required by `pull-request.guidelines.md` ("CHANGELOG line") and step 2 of
`release-process.guidelines.md`.

### 8. Writing skill, settings, UI

No change. No rendered syntax, setting, message or card changes; the refusal messages reuse the
existing wording. `skills/writing-for-markdown-okf-schema-studio/` is not touched.

## Decisions (from `02-answers.md` and the umbrella `cyber-analysis/02-answers.md`)

- **cyber-fix-Q2.** Group (1) is the HIGH finding (CR 576) plus the file-access and URL bypasses.
  This CR holds the MEDIUM findings of group (1).
- **cyber-fix-Q3.** A fix that needs a compromise is classed "not without compromise", with the
  reason. Then either the owner chooses (see the questions below) or the Chief of Staff files it
  as its own CR. It never blocks the other findings.
- **Owner's rule (2026-12-09).** A fix with strictly no impact on behaviour, on the user's cases
  or on performance is done at once. A fix that needs a choice is put to the owner by
  AskUserQuestion, through the Chief of Staff, and does not block the others.
- **Chief of Staff (2026-12-09).** The sibling splices `injectAccessibilityStyles`, the helper of
  `webviewScripts.ts` and `injectPreviewThemeControl` are in this CR's scope, with the same kind
  of fix (the tree, or a splice that cannot be fooled). This spec picks the splice, because it
  costs no second parse.
- **cyber-medium-1-Q1.** The destination is the running batch batch-13, at once.
- **Spec critic:** yes (security fixes of shared code).

## Out of scope

- **The held findings**, `376e1f02` (Q2), `09d0a977` (Q3) and the PlantUML limits (Q1). They join
  this CR only on the owner's answer; otherwise each becomes its own CR.
- **The policy's `script-src`.** It allows the webview source, so a script element that escaped
  the sanitizer could still load a workspace file. This CR closes the known escapes. Narrowing
  `script-src` is not part of it; that is the leftover risk recorded in the `cyber-analysis`
  umbrella.
- **`injectContentSecurityPolicy`** (`src/core/security/html-sanitizer.ts`). CR 576 changes it, in
  the same batch. This CR does not touch that file, so the two do not conflict. CR 576 could use
  `htmlTagScan.ts` later.
- **`injectPropertiesTable` and the removal of the status `aside`.** Their regular expressions
  need a literal `"`, which a serialized attribute value cannot hold. A match inside a `<style>`
  only puts text into CSS, which is not an escape.
- **The other MEDIUM and LOW findings.** They are in their own CRs (`cyber-medium-2`, `-3`, `-4`,
  `cyber-low`).
- **The preview sanitizer's own URL check.** The preview page does not keep `set` or `animate`,
  and its policy blocks `javascript:` navigation.
- **Release notes.** The release CR writes them.

## Evidence

- **New tests fail before the fix and pass after it.** The new tests of section 6 fail at the
  parent commit: the `img` vectors leave an `img`, the `$'` diagnostic copies the scripts, the
  disguised URLs reach the export, and the S9 rows return `undefined`. They pass after the fix.
  The Inspector or the Verifier reruns them at the parent commit.
- **Existing tests pass unchanged.** These are the existing tests of `test/security/`,
  `test/core/preview/`, `test/core/export/` and `test/core/render/plantUmlJarIncludes.test.ts`,
  plus the "normal page" test of section 6, which shows that the output is the same where the
  input holds no fake tag.
- **Performance.** No new parse is added. The `perf` job (`just ci-perf enforce`, on the push to
  `main`) holds the KPI maximums. Before the merge, the evidence is a heavy run on the branch
  (`gh workflow run ci.yml --ref <branch> -f heavy=true`), or `just perf-kpi` locally.
- **Static checks.** `just check` passes: types, import boundaries (the new module is in
  `src/core/security`, and `src/session` imports from it), unused exports, markers, and the unit
  and security tests. `just requirements-lint` and the CI okfreq check pass.
- **Completion gate.** `just preflight` passes. On Windows it runs the static and security
  stages, and CI runs the rest.
- **Commits.** `fix(render): find the page head and body without being fooled by attribute values`,
  `fix(render): keep a dollar sign in a status message as text`,
  `fix(render): drop disguised script URLs from the HTML export` and
  `fix(render): check every file a PlantUML JAR diagram reads`.

## Questions for the Chief of Staff (to put to the owner)

**Q1 (`9b9265a4`, the fail-open limits of the JAR include check).** Today the check stops when
an include chain is deeper than 8 or reaches 64 files, or when an included file is over 5 MiB or
unreadable. It then lets the JAR render, and the JAR reads what the check did not see. Making
this fail closed refuses a diagram that renders today, which is a behaviour change for very
large include trees. The options:

- **(a) Recommended.** Refuse the diagram when a limit is reached, or when an included file is too
  large or unreadable, with the message "PlantUML include "X" could not be checked (too many,
  too deep or too large); the diagram was not drawn." Keep the limits at 8 and 64. A diagram past
  these limits is very rare; the local C4 library stays well below them.
- **(b)** Same as (a), with higher limits (for example a depth of 16 and 256 files).
- **(c)** Keep the fail-open behaviour, and record it as a known issue in DIAG-084.

**Q2 (`376e1f02`, restricted reads and the PlantUML JAR).** A standalone file opened outside any
workspace folder has restricted reads, but the JAR still runs. Its allowlist and working folder
are then the document's folder, which can be the home folder. Its include check also uses the
unrestricted policy: it allows a broad root and dot-folders such as `.aws`. A relative
`plantuml.jarPath` or `executablePath` is also resolved against that folder, so a JAR placed next
to a downloaded file could run. Every fix changes what a JAR user sees on a standalone file. The
options:

- **(a) Recommended.** Under restricted reads, give the JAR the built-in engine's rules. The
  include check uses the restricted policy (`createPreviewResourcePolicy(files, root, undefined,
  true)`): no broad root and no dot-folder. A relative `jarPath` or `executablePath` is refused
  with a message asking for an absolute path. A plain diagram still renders through the JAR.
- **(b)** Under restricted reads, use the built-in engine for every PlantUML diagram, whatever
  `useJar` says.
- **(c)** Under restricted reads, show "PlantUML JAR rendering is off for a file outside a
  workspace folder" in place of the diagram.

**Q3 (`09d0a977`, the schema `$ref` boundary).** `refTargetExists` resolves a `$ref` with
`path.resolve`, with no containment check. An absolute path, a `../` path or a symbolic link in
`_schema` can therefore inline any file the user can read. This is already listed as a known
issue in SwRS-MDOKFSTUDIO-FMSCHEMA-023 (normative text: "other files of the schema folder"). Only a
trusted workspace reaches this code. Any boundary refuses some `$ref` that works today. The
options:

- **(a) Recommended.** Allow only the schema folder, by real path. An absolute path, a `../`
  leaving the folder, and a symbolic link resolving outside it leave the node as an unresolved
  reference to the schema root, the same as a missing target. A warning row names the reference.
  The `SchemaFiles` port gains a `realpath`. The known issue is removed from FMSCHEMA-023.
- **(b)** Allow the whole workspace folder, by real path. Shared schemas in a sibling folder keep
  working.
- **(c)** Allow the schema folder lexically, and keep following symbolic links. This is lighter,
  but a symbolic link committed in a repository still escapes.

Each answer either joins this CR (the Chief of Staff amends this spec before the first round) or
becomes its own CR, by cyber-fix-Q3. The findings marked "done here" do not wait for them.
