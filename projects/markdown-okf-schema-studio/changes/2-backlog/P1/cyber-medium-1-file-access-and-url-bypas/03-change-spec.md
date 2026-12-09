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

The owner answered the three choices of the first draft on 2026-12-09 (`02-answers.md`,
cyber-medium-1-Q2 to Q4), each with option A. All six findings are now in this CR.

| Finding | Where | Section |
| --- | --- | --- |
| `5a10dd1d` `$` replacement pattern in `setPreviewStatus` | `src/core/preview/previewStatus.ts` | 2 |
| Sibling splices on `</head>`, `<body…>`, `</body>` | `src/session/webview.ts`, `src/session/webviewScripts.ts` | 1 |
| `426006b6` disguised `javascript:` URL in the HTML export | `src/core/export/exportContent.ts` | 3 |
| `9b9265a4` gaps of the PlantUML JAR include check | `src/core/render/plantUmlIncludes.ts` | 4 |
| `9b9265a4` fail-open limits of that check (owner: A) | `src/core/render/plantUmlIncludes.ts` | 5 |
| `376e1f02` restricted reads not applied to the PlantUML JAR (owner: A) | `src/core/render/renderPipeline.ts`, `plantUmlRenderer.ts`, `plantUmlIncludes.ts` | 6 |
| `09d0a977` schema `$ref` leaves the schema folder (owner: A) | `src/core/frontmatter/okfFrontmatter.ts`, `schemaFiles.ts` | 7 |

Sections 1 to 4 change nothing a user can see. Sections 5 to 7 refuse some inputs that work
today; the owner chose these refusals.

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

### 4. PlantUML JAR include check: the gaps (`9b9265a4`)

`findEscapingPlantUmlInclude` (`src/core/render/plantUmlIncludes.ts:142-205`) runs before any
PlantUML JAR process starts. The fixes below make the check see every include and file read
that PlantUML acts on. An include inside the workspace is still passed through, so a diagram
that renders today still renders (except under sections 5 and 6).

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

The JSDoc of `findEscapingPlantUmlInclude` must list the constructs it checks. Keep the marker
`// @implements_req SwRS-MDOKFSTUDIO-DIAG-084`.

The cost is a few more scans of a diagram's text. They run only for JAR diagrams, before the
process starts, so performance holds.

### 5. PlantUML JAR include check: the limits fail closed (`9b9265a4`, owner's answer cyber-medium-1-Q2: A)

Today, in `findEscapingPlantUmlInclude`, the check stops reading when an include chain reaches
`MAX_JAR_INCLUDE_DEPTH` (8) or `MAX_JAR_INCLUDED_FILES` (64), and when an included file is too
large or unreadable (the comment "Missing, too large or unreadable: left to the JAR to report").
It then lets the JAR render, and the JAR reads what the check did not see.

The fix: the diagram is refused, before any process starts, when:

- an include would be read at a depth of 8 or more (`depth >= MAX_JAR_INCLUDE_DEPTH`);
- an include names a new file once 64 files have been read (`visited.size >= MAX_JAR_INCLUDED_FILES`);
- `readBoundedText` answers `too-large` (the file is over the 5 MiB limit of
  `MAX_INCLUDED_FILE_BYTES`) or `unreadable`.

The limits stay at 8 and 64. A file already read (`visited.has(read.path)`) is still skipped
without a refusal, as today; it is not a limit. A **missing** file (`missing-resource`) is still
left to the JAR to report, as today: it reads nothing.

The refusal message is:
`PlantUML include "<name>" could not be checked (too many, too deep or too large); the diagram was not drawn.`
It is shown in place of the picture and reported as a warning, like the other refusals of this
check.

### 6. PlantUML JAR under restricted reads (`376e1f02`, owner's answer cyber-medium-1-Q3: A)

**The defect.** A standalone file in a trusted window, opened outside any workspace folder, has
restricted reads (`src/session/sessionFactory.ts:79-80`: `restrictedReads` is true, and the
render's `workspaceRoot` is the document's folder). The JAR still runs there. Its allowlist and
working folder are then the document's folder, which can be the home folder. Its include check
builds the unrestricted policy (`createPreviewResourcePolicy(files, root)` in
`findEscapingPlantUmlInclude`), so it allows a broad folder and dot-folders such as `.aws`. A
relative `plantuml.jarPath` (`resolvedJarPath`) or `executablePath` with a separator
(`resolveExecutablePath`) is also resolved against that folder, so a JAR placed next to a
downloaded file could run.

**The fix: under restricted reads, the JAR gets the rules of the built-in engine.**

- **Pass the flag down.** `PlantUmlRenderOptions` (`src/core/render/plantUmlRenderer.ts`) gains
  `restrictedReads?: boolean`. `renderPreviewDocument` (`src/core/render/renderPipeline.ts`,
  the `renderPlantUmlDiagrams` call near line 345) passes `options.restrictedReads === true`.
  `findEscapingPlantUmlInclude` gains a fourth parameter, `restrictedReads = false`, and
  `renderPlantUmlDiagrams` passes it.
- **The include check uses the restricted policy.** With `restrictedReads`, the check builds
  `createPreviewResourcePolicy(files, root, undefined, true)`, the same rules as
  `resolvePlantUmlInclude` for the built-in engine: the document's folder and below, no
  dot-folder, and nothing from a broad folder (the home folder, a file-system root). The two
  refusals this policy adds, `restricted-root` and `hidden-path`, refuse the diagram, with the
  text of `describeDiagramFileRefusal("PlantUML", name, refusal)` (`src/core/render/diagramRefusal.ts`),
  as the built-in engine words them. Without restricted reads the policy and the messages are
  unchanged.
- **No relative program path.** With `restrictedReads`, a `jarPath` that is not absolute after
  `trim()`, or an `executablePath` that holds `/` or `\` and is not absolute, is refused before
  any process starts. Every PlantUML diagram of the page shows, and reports as a warning:
  `The PlantUML JAR path "<path>" is relative; a file outside a workspace folder needs an absolute markdownOkfSchemaStudio.plantuml.jarPath.`
  (for `executablePath`: `The PlantUML executable path "<path>" is relative; a file outside a workspace folder needs an absolute path.`).
  This follows the shape of the existing `validateJarPath` refusal. A bare command name such as
  `plantuml` (no separator) is not a relative path and is unchanged.
- **Unchanged.** A diagram with no include still renders through the JAR, with the document's
  folder as its working folder and allowlist path. A workspace folder (no restricted reads) sees
  no change.

The two refusals sit in `plantUmlRenderer.ts`, next to `validateJarPath`; the extra policy in
`plantUmlIncludes.ts`. Keep `// @implements_req SwRS-MDOKFSTUDIO-DIAG-084` on both functions.

### 7. Schema `$ref` stays in the schema folder (`09d0a977`, owner's answer cyber-medium-1-Q4: A)

**The defect.** `refTargetExists` (`src/core/frontmatter/okfFrontmatter.ts:193-207`) resolves a
`$ref` with `path.resolve(schemaDir, …)` and no containment check. An absolute path, a `../` path
or a symbolic link in `_schema` can therefore inline any file the user can read. Only a trusted
workspace reaches this code (`allowSchemaResolution: !preview.restrictedReads`). SwRS
FMSCHEMA-023 lists it as a known issue.

**The fix: the schema folder only, by real path.**

- **The port.** `SchemaFiles` (`src/core/frontmatter/schemaFiles.ts`) gains
  `realpath(path: string): string | undefined`: the real path of `path` (symbolic links
  followed), or `undefined` when it cannot be resolved. `nodeSchemaFiles`
  (`src/node-services/schemaFiles.ts`) implements it with `fs.realpathSync.native`, catching every
  error. Update the port's JSDoc (every method answers "no" or empty for a path it cannot read,
  except `readText`, which throws).
- **The check.** In `refTargetExists`, a `$ref` whose base is an absolute path is refused. For
  each candidate that exists, compare `files.realpath(candidate)` with `files.realpath(schemaDir)`
  by path segments (`path.relative`, the result neither `..`, nor starting with `..` and a
  separator, nor absolute), never by a string prefix. A candidate outside is refused. The
  dependency recorded in `activeDependencies` also covers the real path, so moving a link is seen
  by the schema cache.
- **What a refused reference becomes.** The node becomes a reference to the schema root (the
  fragment alone is kept when the reference has one), the same as a missing target today. The
  file is never read.
- **A warning row.** Each refused reference adds one warning row to the properties table:
  `Schema reference "<ref>" leaves the schema folder and was not read.` The refused references
  are found during the resolution, which `getResolvedSchema` caches; they are cached with the
  resolved schema, so the row is shown at every analysis, not only the first.
- **Unchanged.** A relative reference inside the schema folder, its subfolders included, is
  inlined as today, with the same extension fallback.

The JSDoc of `resolveSchemaRefs` says the references are confined to the schema folder by real
path. Keep `// @implements_req SwRS-MDOKFSTUDIO-FMSCHEMA-023` where the markers are today.

### 8. Requirements (`requirements/`)

Add a scenario to each SwRS below. Each new scenario goes into the frontmatter `scenarios:` list
(one entry per heading, `project.guidelines.md`) and into `### Verification notes`.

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
  (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-084.md`), three scenarios:
  - `S9 (refusal): An escaping read hidden from a plain line check`. Its rows cover an include
    behind a block comment, behind a line continuation or after a lone CR; a `!define` path; a
    `#` in a folder name; `%load_json`; `!theme … from`; and `<img:…>`. Each one leaving the
    workspace is refused before any process starts, and the same construct inside the workspace
    renders.
  - `S10 (refusal): An include tree the check cannot read whole`. Rows: a chain 9 includes deep;
    65 distinct included files; an included file over 5 MiB; an included file that cannot be read.
    Each one refuses the diagram with the "could not be checked" message and starts no process. A
    chain 8 deep and 64 files render; a missing include is still left to the JAR.
  - `S11 (refusal): The JAR for a file outside a workspace folder`. Rows, for a document with
    restricted reads in a trusted window: an include in a dot-folder of the document's folder, and
    any include when the document's folder is the home folder, are refused with the built-in
    engine's message; a relative `jarPath` and a relative `executablePath` with a separator are
    refused with the "is relative" message and start no process; an absolute `jarPath` with a
    plain diagram renders.

  In the normative text and the description: change "an include directive" to "an include
  directive, a `%load_json`, a `!theme … from` or an `<img:…>`", and add "comments, line
  continuations and `!define` macros included" to that sentence. Add a sentence: "It SHALL also
  refuse a diagram whose includes cannot all be read for the check (deeper than 8, more than 64
  files, a file over 5 MiB or unreadable). For a document with restricted reads, it SHALL apply
  the include rules of the built-in engine and refuse a relative jarPath or executablePath."
  The S3 row "Relative jarPath tools/plantuml.jar with a workspace folder" is unchanged.
- **SwRS-MDOKFSTUDIO-FMSCHEMA-023**
  (`requirements/tiers/swrs/frontmatter-schema/SwRS-MDOKFSTUDIO-FMSCHEMA-023.md`): add
  `S11 (refusal): A reference that leaves the schema folder`. Rows: `$ref: ../../x.yaml`; an
  absolute path; a symbolic link in the schema folder that points outside it. Each node becomes a
  reference to the schema root, the file is not read, and one warning row
  `Schema reference "<ref>" leaves the schema folder and was not read.` is shown. A reference to a
  file in a subfolder of the schema folder is inlined. Remove the known issue "a reference such
  as `../../x.yaml` is read even when it leaves the schema folder". The normative text ("other
  files of the schema folder") already says this and is unchanged.

Then:

- Run `just requirements-update` and commit its generated files.
- Add a dated entry to `requirements/tiers/log.md`: "Added TRUST-011 S3, LIFE-059 S7,
  TOOLBAR-136 S4, DIAG-084 S9 to S11 and FMSCHEMA-023 S11; removed the FMSCHEMA-023 known issue on
  references leaving the schema folder (cyber findings 5a10dd1d, 426006b6, 9b9265a4, 376e1f02,
  09d0a977 and the page splices)".

### 9. Tests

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
- **`test/core/render/plantUmlJarIncludes.test.ts`**, with the temporary folders and
  `createNodeFileSystem` of the existing tests:
  - `DIAG-084#S9`: one test per row. Each escaping form returns a refusal; the same form pointing
    inside the workspace returns `undefined`; a `!define` with parameters used in an include
    returns the "computed" message.
  - `DIAG-084#S10`: one test per row, and the two rows at the limit (8 deep, 64 files) return
    `undefined`. The unreadable row may use a folder named like a file, or be skipped where the
    platform cannot make one, as `needsSymlinks` does for links.
  - `DIAG-084#S11`, include rows: `findEscapingPlantUmlInclude(files, source, root, true)` refuses
    a dot-folder include and an include when the root is a broad folder (set up as
    `test/security/readOnlyRoot.requirements.test.ts` does for `restricted-root`); the same calls without the fourth argument
    return what they return today.
- **`test/core/render/plantUmlRenderer.test.ts`** (`DIAG-084#S11`, program rows): with
  `restrictedReads: true`, a relative `jarPath` and a relative `executablePath` with a separator
  give the "is relative" message for every diagram and the fake runner is never called; an
  absolute `jarPath` with a plain diagram renders; without `restrictedReads` the relative
  `jarPath` row of S3 still resolves inside the workspace folder. One test in
  `test/core/render/diagReq.jar.requirements.test.ts` (or the render pipeline's tests) shows that
  `renderPreviewDocument` passes `restrictedReads` to `renderPlantUmlDiagrams`.
- **`test/core/frontmatter/okfFrontmatter.test.ts`** (`FMSCHEMA-023#S11`), in a temporary
  folder with `nodeSchemaFiles`: `../../x.yaml`, an absolute path and an outside-pointing link
  (under `needsSymlinks`) each give a reference to the schema root, one warning row with the
  reference, and the outside file's content appears nowhere in the resolved schema; a subfolder
  reference is inlined. A second analysis of the same document still shows the row (the cache).
- **`test/node-services/schemaFiles.test.ts`**: `nodeSchemaFiles.realpath` returns the real path
  of a file and of a link, and `undefined` for a missing path.

### 10. CHANGELOG

Add the `## Unreleased` line of the fix to `CHANGELOG.md`, with its `(CR-…, PR #…)` references, as
required by `pull-request.guidelines.md` ("CHANGELOG line") and step 2 of
`release-process.guidelines.md`. The line names the three refusals a user can meet: a PlantUML
JAR diagram whose includes cannot all be checked, a relative JAR path for a file outside a
workspace folder, and a schema reference leaving the schema folder.

### 11. Writing skill, settings, UI

No rendered syntax and no setting changes. `skills/writing-for-markdown-okf-schema-studio/` is
not touched. The new messages are the four of sections 5, 6 and 7; the other refusals reuse the
existing wording.

## Decisions (from `02-answers.md` and the umbrella `cyber-analysis/02-answers.md`)

- **cyber-fix-Q2.** Group (1) is the HIGH finding (CR 576) plus the file-access and URL bypasses.
  This CR holds the MEDIUM findings of group (1).
- **cyber-fix-Q3.** A fix that needs a compromise is classed "not without compromise", with the
  reason. Then either the owner chooses or the Chief of Staff files it as its own CR. It never
  blocks the other findings.
- **Owner's rule (2026-12-09).** A fix with strictly no impact on behaviour, on the user's cases
  or on performance is done at once. A fix that needs a choice is put to the owner by
  AskUserQuestion, through the Chief of Staff, and does not block the others.
- **Chief of Staff (2026-12-09).** The sibling splices `injectAccessibilityStyles`, the helper of
  `webviewScripts.ts` and `injectPreviewThemeControl` are in this CR's scope, with the same kind
  of fix (the tree, or a splice that cannot be fooled). This spec picks the splice, because it
  costs no second parse.
- **cyber-medium-1-Q1.** The destination is the running batch batch-13, at once.
- **cyber-medium-1-Q2 (`9b9265a4` limits): A.** Refuse a diagram past the limits (depth 8, 64
  files, an included file over 5 MiB or unreadable), keeping the limits at 8 and 64. Joins this
  CR (section 5).
- **cyber-medium-1-Q3 (`376e1f02`): A.** For a file outside any workspace folder, the JAR gets the
  restricted rules of the built-in engine, and a relative `jarPath` or `executablePath` is
  refused. Joins this CR (section 6).
- **cyber-medium-1-Q4 (`09d0a977`): A.** The schema folder only, by real path; `realpath` joins
  the `SchemaFiles` port; the known issue leaves FMSCHEMA-023. Joins this CR (section 7).
- **Spec critic:** yes (security fixes of shared code).

## Out of scope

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
- **Higher PlantUML limits** (option B of the first draft) and **turning the JAR off under
  restricted reads** (options B and C): not chosen.
- **The other FMSCHEMA-023 known issues** (shared inlined set, JSON pointer with a leading slash,
  sibling keywords): unchanged.
- **Release notes.** The release CR writes them.

## Evidence

- **New tests fail before the fix and pass after it.** The new tests of section 9 fail at the
  parent commit: the `img` vectors leave an `img`, the `$'` diagnostic copies the scripts, the
  disguised URLs reach the export, the S9 and S10 rows return `undefined`, the S11 rows start a
  process, and the outside schema file is inlined. They pass after the fix. The Inspector or the
  Verifier reruns them at the parent commit.
- **Existing tests pass unchanged.** These are the existing tests of `test/security/`,
  `test/core/preview/`, `test/core/export/`, `test/core/render/plantUmlJarIncludes.test.ts`,
  `test/core/render/plantUmlRenderer.test.ts` and `test/core/frontmatter/`, plus the "normal page"
  test of section 9, which shows that the output is the same where the input holds no fake tag.
- **Performance.** No new parse is added; the extra PlantUML scans run only for JAR diagrams; the
  schema check adds one `realpath` per inlined file, inside the cached resolution. The `perf` job
  (`just ci-perf enforce`, on the push to `main`) holds the KPI maximums. Before the merge, the
  evidence is a heavy run on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`),
  or `just perf-kpi` locally.
- **Static checks.** `just check` passes: types, import boundaries (the new module is in
  `src/core/security`, and `src/session` imports from it), unused exports, markers, and the unit
  and security tests. `just requirements-lint` and the CI okfreq check pass.
- **Completion gate.** `just preflight` passes. On Windows it runs the static and security
  stages, and CI runs the rest.
- **Commits.** `fix(render): find the page head and body past attribute values`,
  `fix(render): keep a dollar sign in a status message as text`,
  `fix(render): drop disguised script URLs from the HTML export`,
  `fix(render): check every file a PlantUML JAR diagram reads`,
  `fix(render): refuse a JAR diagram whose includes cannot be checked`,
  `fix(render): apply restricted reads to the PlantUML JAR` and
  `fix(frontmatter): keep schema references inside the schema folder`.

## Questions for the Chief of Staff

**Q1 (found while reading `376e1f02`; not in the report, not decided by the answers).** Under
restricted reads, the JAR's working folder stays the document's folder (section 6 keeps it). The
command is `java` (when `JAVA_HOME` gives none, `resolveJavaCommand`) or the bare `plantuml`,
started with that folder as `cwd`. On Windows, Node's process start (libuv) looks a bare command
name up in the working folder before the `PATH`, as far as this writer knows; a test should
confirm it. A `java.exe` or `plantuml.exe` placed next to a downloaded file could then run. The
options:

- **(a) Recommended.** Under restricted reads on Windows, resolve the bare name against the `PATH`
  only (an absolute path to the program) before starting it, and report the existing "was not
  found on PATH" message when there is none. Nothing changes for a user whose `java` is on the
  `PATH`.
- **(b)** Under restricted reads, start the process with a working folder outside the document's
  folder (for example the extension's storage folder); the allowlist path stays the document's
  folder.
- **(c)** Leave it, and record it as the leftover risk of `376e1f02` in the `cyber-analysis`
  umbrella; or file it as its own CR.

The answer either joins this CR before the first round or becomes its own CR, by cyber-fix-Q3.
Sections 1 to 7 do not wait for it.
