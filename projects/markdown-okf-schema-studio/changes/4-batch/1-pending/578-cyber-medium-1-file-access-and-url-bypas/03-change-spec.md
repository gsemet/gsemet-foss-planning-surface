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

The owner answered every choice (`02-answers.md`, cyber-medium-1-Q2 to Q4, Q6 and Q7, each with
option A); the Chief of Staff decided Q5 and Q8. All findings are in this CR.

| Finding | Where | Section |
| --- | --- | --- |
| Sibling splices on `</head>`, `<body…>`, `</body>` (conditional, Q8) | `src/session/webview.ts`, `src/session/webviewScripts.ts`, `src/core/preview/previewStatus.ts` | 1 |
| `5a10dd1d` `$` replacement pattern in `setPreviewStatus` | `src/core/preview/previewStatus.ts` | 2 |
| `426006b6` disguised `javascript:` URL in the HTML export | `src/core/export/exportContent.ts` | 3 |
| `9b9265a4` gaps of the PlantUML JAR include check (Q6, Q7) | `src/core/render/plantUmlIncludes.ts` | 4 |
| `9b9265a4` fail-open limits of that check (Q2) | `src/core/render/plantUmlIncludes.ts` | 5 |
| `376e1f02` restricted reads not applied to the PlantUML JAR (Q3, Q5) | `src/core/render/renderPipeline.ts`, `plantUmlRenderer.ts`, `plantUmlIncludes.ts` | 6 |
| `09d0a977` schema `$ref` leaves the schema folder (Q4) | `src/core/frontmatter/okfFrontmatter.ts`, `schemaFiles.ts` | 7 |

Sections 1 to 3 change nothing a user can see. Sections 4 to 7 refuse some inputs that work
today; the owner chose each of these refusals (section 4: Q6; section 5: Q2; section 6: Q3, and
Q5 by the Chief of Staff; section 7: Q4). The CHANGELOG line names them (section 10).

The code was read at `main` 0269b5f0.

**PlantUML claims (Q8).** Every statement below about how PlantUML reads a diagram (the include
name cut at the last `!`, `/' … '/` block comments, `\` line joins, `!define` and `!definelong`,
`%load_json`, `!theme … from`, `<img:…>`, a lone CR as a line break) is taken from the scanner
report and is **not proved here**. The Verifier confirms each one against a real PlantUML JAR
(section "Evidence", item 6). A construct that the JAR does not confirm keeps its check (the check
only adds refusals of escaping paths), and the PR body says which ones were not confirmed.

## What changes

### 1. The page splices: replay first, fix only what is reachable (Q8)

**The suspected defect.** Every page goes through `rewriteSphinxHtml`
(`src/core/security/html-sanitizer.ts`), which serializes it with parse5, and
`injectPlantUmlDiagrams` (`src/core/render/plantUmlRenderer.ts:471`) parses and serializes it
again with parse5. The sanitizer removes every `<style>` of the document (diagnostic
`blocked-inline-style`) and keeps `<meta>` and `<title>`, with their attributes; raw HTML at the
top of a document becomes the page's head. Four splices take the first match of a regular
expression:

- `injectAccessibilityStyles` (`src/session/webview.ts:96-102`): the first `</head>`.
- `injectPreviewThemeControl` (`src/session/webview.ts:104-113`): the first `<body…>`.
- `setPreviewStatus` (`src/core/preview/previewStatus.ts:90-91`): the first `<body…>`.
- `injectRuntimeTags` (`src/session/webviewScripts.ts:9-17`): the first `</body>`, then the first
  `</html>`.

If a head attribute value or a comment could hold the text `</head>` or `<body>`, or a comment after
the body end could hold `</body>`, a splice would land there. The text spliced in holds `"`, which
would end the attribute value early and make what follows live markup. The Chief of Staff's
parse5 simulation, `<meta name="a" content="<body><img src=x>">`, left a live `<img>`.

**Reachability is not established.** The cyber-high Driver found that the serializer of parse5
8.1.1, the version in `package-lock.json`, does not leave `>` raw in an attribute value, so the
attribute vectors cannot reach a page built by the shipped pipeline; the hand-made pages of the
first reproductions do not prove otherwise. (A base checkout whose `node_modules` still holds
parse5 8.0.1 leaves `<` and `>` raw in attribute values: a result is valid only after `just dev`
or `npm ci` from the lock file.) A comment is serialized raw by parse5 in every version, so the
comment vectors depend on whether the sanitizer keeps comments.

**Step 1: replay every vector (Evidence 0).** Before any change to these splices, the Driver
replays each vector through the shipped pipeline: `renderPreviewDocument`
(`src/core/render/renderPipeline.ts`), then `buildPreviewWebviewHtml` with the scroll context on
(so the theme control is injected), then `setPreviewStatus`, and parses the result with parse5.
The vectors, each written as the first line of a Markdown file:

- a `<meta>` whose `content` holds `</head><img src=x>`;
- a `<meta>` whose `content` holds `<body><img src=x>`;
- a `<meta>` whose `content` holds `</body><img src=x>`;
- a comment in the head that holds `</head><img src=x>`, and one that holds `<body><img src=x>`;
- a comment as the last line of the document (a trailing comment) that holds `</body><img src=x>`.

A vector "reaches the page" when the parsed result has an `img` element, or when one of the four
host insertions (accessibility style, toolbar, status, runtime scripts) is not at its place (last
element of the head; first children of the body; last elements of the body).

**Step 2a: no vector reaches the page.** Do not add `htmlTagScan.ts` and do not change the four
splices. Keep the end-to-end tests of section 9 (`trustReq.pageBuild.requirements.test.ts`) and
the TRUST-011 scenario of section 8, which then guard against a future change of parse5 or of the
sanitizer. The PR body says so, with the replay's result per vector.

**Step 2b: a vector reaches the page.** Fix it as follows. Add `src/core/security/htmlTagScan.ts`,
a module that finds the real tag in serialized HTML with one forward scan and no parse. It holds
only the functions that a reaching vector needs, among:

- **`findHeadEnd(html): number | undefined`**: the index of the first real `</head>` end tag, or
  `undefined`.
- **`findBodyStart(html): { start: number; end: number } | undefined`**: the span of the first real
  `<body>` start tag, with or without attributes, or `undefined`.
- **`findBodyEnd(html): number | undefined`**: the index of the last real `</body>` end tag, that
  is, the last one that is not inside a comment or an attribute value, or `undefined`.

The scan reads the markup the way the HTML tokenizer does:

- A comment (`<!--` … `-->`) and a doctype (`<!` … `>`) are skipped whole.
- A start tag is read through its attributes, up to its closing `>`. An attribute value is skipped
  whole, and a `>` inside a quoted value does not end the tag. Every page that reaches these
  splices was last serialized by parse5, which writes `name="value"`; the scan also accepts the
  single-quoted and unquoted forms, at no cost, as a guard.
- After the start tag of a raw-text element (`script`, `style`, `xmp`, `iframe`, `noembed`,
  `noframes`, `noscript`, `plaintext`), the scan skips to its end tag, ignoring case. The host's
  own `<style>` and `<script>` elements are raw text.
- Text is skipped.

`findHeadEnd` and `findBodyStart` start at index 0 and stop at the first match, so their cost grows
with the head, not the body. `findBodyEnd` follows the same comment rule: a trailing comment can
hold `</body>`, so the last `</body>` of the text is not always the real one. It may scan forward
from `findBodyStart(html).end`, or use any other method that gives the same answer as that scan;
the cost stays one pass over a string already in memory, with no parse.

Each reached splice then uses these functions:

- **`injectAccessibilityStyles`**: inserts the style at `findHeadEnd(html)`; with no head end, the
  HTML comes back unchanged, as today.
- **`injectPreviewThemeControl`**: inserts the toolbar and the sticky headings right after
  `findBodyStart(html).end`; with no body start, unchanged, as today.
- **`setPreviewStatus`**: inserts the status markup right after `findBodyStart(withoutStatus).end`;
  with no body start, the markup is appended, as today.
- **`injectRuntimeTags`**: inserts the tag at `findBodyEnd(html)`; with none, before the last
  `</html>`; with neither, it appends, as today.

**Why nothing changes for the user.** On a page with no fake tag in an attribute value or a
comment, the real tag is the one the regular expression finds today, so each insertion lands at
the same index and the output is byte-for-byte the same. **Why performance holds.** There is no
new parse.

With step 2b, add the module's JSDoc: it finds tags in serialized page HTML without being fooled
by attribute values, comments or raw text, and it never parses. Keep the existing
`@implements_req` markers of each function it changes. Add
`// @implements_req SwRS-MDOKFSTUDIO-TRUST-011` above each function of the module.

### 2. `setPreviewStatus`: the `$` replacement pattern (`5a10dd1d`)

`withoutStatus.replace(/(<body(?:\s[^>]*)?>)/iu, `$1${markup}`)` reads `$'`, `` $` `` and `$&` in
`markup` as replacement patterns. `escapeHtml` leaves `$` as it is. So a diagnostic message such
as `Notebook output #tbl:$' …`, made from `![x](#tbl:$')`, copies the rest of the page into the
status. That copy includes the nonced scripts, and the page grows by the page size for each
token, which is quadratic.

This fix is needed whatever step 1 of section 1 finds. `setPreviewStatus` builds its result as
`withoutStatus.slice(0, end) + markup + withoutStatus.slice(end)`, where `end` is the end of the
body start tag (from `findBodyStart` under step 2b, or from the current regular expression's
match, `match.index + match[0].length`, under step 2a). A `$` in `markup` then stays plain text.
The removal of the old status `aside`, at `previewStatus.ts:86-89`, is unchanged.

Audit the other `replace` calls of `src/core/preview/` and `src/session/` whose replacement string
holds text taken from a document. Each one found is turned into a replacer callback, and the PR
body lists them. `injectPropertiesTable` (`src/session/webview.ts:126`) already uses a callback.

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

### 4. PlantUML JAR include check: the gaps (`9b9265a4`; Q6, Q7)

`findEscapingPlantUmlInclude` (`src/core/render/plantUmlIncludes.ts:142-205`) runs before any
PlantUML JAR process starts. The fixes below make the check see every include and file read
that PlantUML acts on (per the report; see "PlantUML claims"). An include inside the workspace is
still passed through. This section has **visible refusals** (Q6): the `!define` forms below that
the check cannot follow refuse a diagram that renders today.

- **Line breaks.** Split on `/\r\n|\r|\n/u`, so a lone CR is a line break, as Java's `readLine`
  reads it.
- **Comments and continuations.** PlantUML's preprocessor removes block comments (`/'` … `'/`,
  on one line or across several) and joins a line that ends with `\` to the next. Each text is
  checked twice: once as written, as today, and once with the block comments removed and the
  continuation lines joined. A refusal in either pass refuses the diagram. This pass only adds
  refusals of escaping paths.
- **Selectors.** `includeFile` cuts the name at the first `!` or `#`, but PlantUML cuts it only
  at the last `!`. Check both forms of the name: the current one, and the one cut at the last
  `!` only. If either form leaves the workspace, the diagram is refused. Example:
  `!include dummy#1/../../secret.puml` resolves out of the workspace in the second form.
- **`!define` macros (Q6, Q7).** The check collects the `!define` and `!definelong` lines as it
  reads the diagram, and **the definitions carry across the whole include tree, in reading
  order** (Q7): a definition applies to every line read after it, in the same file, in the files
  it includes after that line, and in the including file after the include. In an include
  argument, each word defined by one object-like `!define NAME value` is replaced, and the result
  is checked. **Refused** (Q6), with the existing "computed and cannot be checked" message, is an
  include whose argument uses a word that is:
  - defined by a `!define` with parameters (`!define NAME(x) …`);
  - defined by a `!definelong`;
  - defined more than once in the tree (a redefined word).

  A diagram whose object-like macro builds a path that stays inside the workspace still renders.
  SwRS-MDOKFSTUDIO-DIAG-084 already refuses an include that a function or variable computes; a
  `!define` macro is one more way to compute it.
- **File reads that are not `!include`.** Check these the same way as an include. A literal path
  is resolved from the workspace root and from the including file, and must stay inside. A
  computed argument gets the "computed" message. A URL is passed through.
  - **`%load_json("path")`** (also with single quotes): the file is checked but not read further.
  - **`!theme NAME from DIR`**: the file `DIR/puml-theme-NAME.puml` is checked and read further
    like an include.
  - **`<img:path>` and `<img:path{…}>`** in a diagram line: the image file is checked but not read
    further.

  The refusal message names the path, with the existing wording, for example
  `PlantUML include "../x.json" is outside the workspace folder and was not read.`

The JSDoc of `findEscapingPlantUmlInclude` lists the constructs it checks and the `!define` forms
it refuses. Keep the marker `// @implements_req SwRS-MDOKFSTUDIO-DIAG-084`.

The cost is a few more scans of a diagram's text, only for JAR diagrams, before the process
starts.

### 5. PlantUML JAR include check: the limits fail closed (`9b9265a4`, Q2: A)

Today, in `findEscapingPlantUmlInclude`, the check stops reading when an include chain reaches
`MAX_JAR_INCLUDE_DEPTH` (8) or `MAX_JAR_INCLUDED_FILES` (64), and when an included file is too
large or unreadable (the comment "Missing, too large or unreadable: left to the JAR to report").
It then lets the JAR render, and the JAR reads what the check did not see.

The fix: the diagram is refused, before any process starts, when:

- an include would be read at a depth of 8 or more (`depth >= MAX_JAR_INCLUDE_DEPTH`);
- an include names a new file once 64 files have been read (`visited.size >= MAX_JAR_INCLUDED_FILES`);
- `readBoundedText` answers `too-large` (over the 5 MiB of `MAX_INCLUDED_FILE_BYTES`) or
  `unreadable`.

The limits stay at 8 and 64. A file already read (`visited.has(read.path)`) is still skipped
without a refusal, as today. A **missing** file (`missing-resource`) is still left to the JAR to
report, as today: it reads nothing.

The refusal message is:
`PlantUML include "<name>" could not be checked (too many, too deep or too large); the diagram was not drawn.`
It is shown in place of the picture and reported as a warning, like the other refusals of this
check.

### 6. PlantUML JAR under restricted reads (`376e1f02`, Q3: A; Q5)

**The defect.** A standalone file in a trusted window, opened outside any workspace folder, has
restricted reads (`src/session/sessionFactory.ts:79-80`: `restrictedReads` is true, and the
render's `workspaceRoot` is the document's folder). The JAR still runs there, with the document's
folder, which can be the home folder, as its allowlist and working folder. Its include check
builds the unrestricted policy (`createPreviewResourcePolicy(files, root)` in
`findEscapingPlantUmlInclude`), so it allows a broad folder and dot-folders such as `.aws`. A
relative `plantuml.jarPath` (`resolvedJarPath`) or an `executablePath` with a separator
(`resolveExecutablePath`, `plantUmlRenderer.ts:257`) is resolved against that folder, so a JAR
placed next to a downloaded file could run. On Windows, a bare `java` or `plantuml` is started by
Node's `spawn(..., { shell: false })` (`src/node-services/processRunner.ts:17-20`), which searches
the working folder (the document's folder) before the `PATH`.

**The fix: under restricted reads, the JAR gets the rules of the built-in engine.**

- **Pass the flag down.** `PlantUmlRenderOptions` (`src/core/render/plantUmlRenderer.ts`) gains
  `restrictedReads?: boolean`. `renderPreviewDocument` (`src/core/render/renderPipeline.ts`, the
  `renderPlantUmlDiagrams` call near line 345) passes `options.restrictedReads === true`.
  `findEscapingPlantUmlInclude` gains a fourth parameter, `restrictedReads = false`, and
  `renderPlantUmlDiagrams` passes it.
- **The include check uses the restricted policy.** With `restrictedReads`, the check builds
  `createPreviewResourcePolicy(files, root, undefined, true)`, the same rules as
  `resolvePlantUmlInclude` for the built-in engine: the document's folder and below, no
  dot-folder, nothing from a broad folder (the home folder, a file-system root). The two refusals
  this policy adds, `restricted-root` and `hidden-path`, refuse the diagram with the text of
  `describeDiagramFileRefusal("PlantUML", name, refusal)` (`src/core/render/diagramRefusal.ts`),
  as the built-in engine words them. Without restricted reads the policy and the messages are
  unchanged.
- **No relative program path.** With `restrictedReads`, a `jarPath` that is not absolute after
  `trim()`, or an `executablePath` that holds `/` or `\` and is not absolute, is refused before
  any process starts. Every PlantUML diagram of the page shows, and reports as a warning:
  `The PlantUML JAR path "<path>" is relative; a file outside a workspace folder needs an absolute markdownOkfSchemaStudio.plantuml.jarPath.`
  (for `executablePath`: `The PlantUML executable path "<path>" is relative; a file outside a workspace folder needs an absolute path.`).
  This follows the shape of the existing `validateJarPath` refusal.
- **A bare command name is looked up on the `PATH` only (Q5).** With `restrictedReads` on Windows,
  a bare command name (`java` returned by `resolveJavaCommand` when `JAVA_HOME` gives none, or a
  bare `plantuml` or other `executablePath` with no separator) is resolved to an absolute path
  before the process starts, and that absolute path is what the runner starts. The lookup
  resolves only what the runner's shell-less spawn would start from the `PATH` today:
  - each entry of `PATH`, in order, with surrounding quotes removed; an empty or relative entry is
    skipped (it would be resolved against the document's folder);
  - in each entry, the name as written when it has an extension, then the name with `.com`, then
    with `.exe`, as libuv tries them; the first that is a file wins;
  - the document's folder is never searched.

  Every other `PATH` content (a `plantuml.cmd` or `.bat`, which the shell-less spawn cannot start
  today, or a name found nowhere) keeps today's message, from `missingExecutableMessage`:
  `PlantUML executable "<name>" was not found on PATH. …`. The lookup takes the environment, the
  platform and the file check as injected parameters (as `resolveJavaCommand` does), so a unit
  test proves it on any OS. On other platforms and without restricted reads, a bare name is
  passed to the runner as today.
- **Unchanged.** A diagram with no include still renders through the JAR, with the document's
  folder as its working folder and allowlist path. A workspace folder (no restricted reads) sees
  no change: relative `jarPath` resolved from the workspace folder (DIAG-084 S3), bare names left
  to the runner.

The program refusals and the `PATH` lookup sit in `plantUmlRenderer.ts`, next to
`validateJarPath`; the extra policy in `plantUmlIncludes.ts`. Keep
`// @implements_req SwRS-MDOKFSTUDIO-DIAG-084` on the functions that carry it, and add it to the
new lookup function.

### 7. Schema `$ref` stays in the schema folder (`09d0a977`, Q4: A)

**The defect.** `refTargetExists` (`src/core/frontmatter/okfFrontmatter.ts:193-207`) resolves a
`$ref` with `path.resolve(schemaDir, …)` and no containment check. An absolute path, a `../` path
or a symbolic link in `_schema` can therefore inline any file the user can read. Only a trusted
workspace reaches this code (`allowSchemaResolution: !preview.restrictedReads`). FMSCHEMA-023 and
FMSCHEMA-024 list it as a known issue.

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

Each new scenario goes into the frontmatter `scenarios:` list (one entry per heading,
`requirements/guidelines/project.guidelines.md`) and into `### Verification notes`.

- **SwRS-MDOKFSTUDIO-TRUST-011**
  (`requirements/tiers/swrs/trust-security/SwRS-MDOKFSTUDIO-TRUST-011.md`), whatever section 1
  finds:
  - Normative text: add "The host's own insertions (the accessibility style, the toolbar, the
    status and the runtime scripts) SHALL sit at their place in the page (the end of the head, the
    start of the body, the end of the body); an attribute value or a comment of the document
    SHALL NOT move them or carry markup out of its element."
  - Add `S3 (boundary): An attribute value or a comment cannot carry markup out`. For each vector
    of section 1 step 1, the browser's document has no element from the attribute or the comment,
    one accessibility style as the last element of the head, the toolbar as the first child of the
    body and the runtime scripts as the last elements of the body.
  - Add `src/session/webview.ts` and the test file to the file lists through
    `just requirements-update` (from the markers).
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
  - `S9 (refusal): An escaping read hidden from a plain line check`. Rows: an include behind a
    block comment, behind a line continuation, after a lone CR; an object-like `!define` path,
    defined in the same file and defined in an included file read earlier; a `#` in a folder
    name; `%load_json`; `!theme … from`; `<img:…>`. Each one leaving the workspace is refused
    before any process starts, and the same construct inside the workspace renders. Further rows
    (Q6): an include whose argument uses a `!define` with parameters, a `!definelong` or a word
    defined twice is refused with the "computed" message, even when it would stay inside.
  - `S10 (refusal): An include tree the check cannot read whole`. Rows: a chain 9 includes deep;
    65 distinct included files; an included file over 5 MiB; an included file that cannot be read.
    Each one refuses the diagram with the "could not be checked" message and starts no process. A
    chain 8 deep and 64 files render; a missing include is still left to the JAR.
  - `S11 (refusal): The JAR for a file outside a workspace folder`. Rows, for a document with
    restricted reads in a trusted window: an include in a dot-folder of the document's folder, and
    any include when the document's folder is the home folder, are refused with the built-in
    engine's message; a relative `jarPath` and a relative `executablePath` with a separator are
    refused with the "is relative" message and start no process; on Windows, a bare `java` or
    `plantuml` is started from its absolute path on the `PATH`, never from the document's folder,
    and a name found only there gives "was not found on PATH"; an absolute `jarPath` with a plain
    diagram renders.

  Normative text and description: change "an include directive" to "an include directive, a
  `%load_json`, a `!theme … from` or an `<img:…>`", and add "comments, line continuations and
  `!define` macros included, the definitions carrying across the include tree in reading order".
  Add: "It SHALL refuse an include that uses a `!define` with parameters, a `!definelong` or a
  word defined more than once. It SHALL also refuse a diagram whose includes cannot all be read for
  the check (deeper than 8, more than 64 files, a file over 5 MiB or unreadable). For a document
  with restricted reads, it SHALL apply the include rules of the built-in engine, refuse a relative
  jarPath or executablePath, and on Windows start a bare java or plantuml only from an absolute
  path found on the PATH, never from the document's folder." The S3 row "Relative jarPath
  tools/plantuml.jar with a workspace folder" is unchanged.
- **SwRS-MDOKFSTUDIO-DIAG-088**
  (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-088.md`, superseded by DIAG-084): add
  to its normative text "except for a document with restricted reads (a file outside any workspace
  folder), where a relative jarPath is refused (SwRS-MDOKFSTUDIO-DIAG-084)", so the superseded text
  does not contradict the rule in force. Its status and supersession are unchanged.
- **SwRS-MDOKFSTUDIO-FMSCHEMA-023**
  (`requirements/tiers/swrs/frontmatter-schema/SwRS-MDOKFSTUDIO-FMSCHEMA-023.md`): add
  `S11 (refusal): A reference that leaves the schema folder`. Rows: `$ref: ../../x.yaml`; an
  absolute path; a symbolic link in the schema folder that points outside it. Each node becomes a
  reference to the schema root, the file is not read, and one warning row
  `Schema reference "<ref>" leaves the schema folder and was not read.` is shown. A reference to a
  file in a subfolder of the schema folder is inlined. Remove the known issue "a reference such as
  `../../x.yaml` is read even when it leaves the schema folder" (line 139). The normative text
  ("other files of the schema folder") already says this and is unchanged.
- **SwRS-MDOKFSTUDIO-FMSCHEMA-024**
  (`requirements/tiers/swrs/frontmatter-schema/SwRS-MDOKFSTUDIO-FMSCHEMA-024.md`): remove the same
  known issue (line 74).

Then:

- Run `just requirements-update` and commit its generated files.
- Add a dated entry to `requirements/tiers/log.md`: "Added TRUST-011 S3 and its normative
  sentence, LIFE-059 S7, TOOLBAR-136 S4, DIAG-084 S9 to S11 and FMSCHEMA-023 S11; DIAG-088 notes
  the restricted-reads exception; removed the FMSCHEMA-023 and FMSCHEMA-024 known issue on
  references leaving the schema folder (cyber findings 5a10dd1d, 426006b6, 9b9265a4, 376e1f02,
  09d0a977 and the page splices)".

### 9. Tests

Every new test carries the `// @tests_req` of its scenario.

- **`test/security/trustReq.pageBuild.requirements.test.ts`** (new, `TRUST-011#S3`), always: one
  test per vector of section 1 step 1, built through the shipped pipeline as step 1 says, checking
  that the parsed page has no `img` element, the accessibility style is the last element of the
  head, the toolbar is the first child of the body, and the `preview.js` script is among the last
  elements of the body. One more test, a normal Markdown file, checks that each insertion is at
  the same place as before: the style just before `</head>`, the toolbar right after `<body>`, the
  scripts just before `</body>`.
- **`test/security/htmlTagScan.test.ts`** (new, `TRUST-011#S3`), only with step 2b: each function
  of the module skips its tag inside a double-quoted, single-quoted or unquoted attribute value,
  inside a comment (a trailing comment for `findBodyEnd`), and inside a `<style>` or `<script>`;
  finds the real tag in any case; returns `undefined` when the tag is absent.
- **`test/core/preview/previewStatus.test.ts`** (new, `LIFE-059#S7`): `setPreviewStatus` on a full
  page with diagnostics holding `$'`, `` $` ``, `$&` and `$1`: each diagnostic's text is shown as
  written; the page has one `script` element per original script; the result's length is the
  input's length plus the status markup's.
- **`test/core/export/htmlExport.test.ts`** (`TOOLBAR-136#S4`): an export of the report's snapshot
  (the tab, the C0 control and the SMIL `set`), plus an `animate` with
  `values="0;javascript:alert(1)"`: the file holds no `javascript` text in any form, and
  `https:` links and `values="0;1"` are kept.
- **`test/core/render/plantUmlJarIncludes.test.ts`**, with the temporary folders and
  `createNodeFileSystem` of the existing tests:
  - `DIAG-084#S9`: one test per row. Each escaping form returns a refusal; the same form pointing
    inside the workspace returns `undefined`; a `!define` from an included file read earlier
    applies to a later include of the including file (Q7); a `!define` with parameters, a
    `!definelong` and a redefined word used in an include return the "computed" message (Q6).
  - `DIAG-084#S10`: one test per row, and the two rows at the limit (8 deep, 64 files) return
    `undefined`. The unreadable row uses a `PolicyFiles` (`src/core/security/resource-policy.ts`)
    whose `readFile` throws for that file and delegates the rest to the real file system.
  - `DIAG-084#S11`, include rows: `findEscapingPlantUmlInclude(files, source, root, true)` refuses
    a dot-folder include and an include when the root is a broad folder (set up as
    `test/security/readOnlyRoot.requirements.test.ts` does for `restricted-root`); the same calls
    without the fourth argument return what they return today.
- **`test/core/render/plantUmlRenderer.test.ts`** (`DIAG-084#S11`, program rows): with
  `restrictedReads: true`, a relative `jarPath` and a relative `executablePath` with a separator
  give the "is relative" message for every diagram and the fake runner is never called; an
  absolute `jarPath` with a plain diagram renders; without `restrictedReads` the relative
  `jarPath` row of S3 still resolves inside the workspace folder. The `PATH` lookup (Q5), with an
  injected environment, platform `win32` and file check: the document's folder holds `java.exe`
  and `plantuml.exe` and the lookup ignores them; a `java.exe` in an absolute `PATH` entry is
  returned as its absolute path; a relative `PATH` entry is skipped; a `plantuml.cmd` alone gives
  "was not found on PATH"; the fake runner receives the absolute path. With platform `linux`, or
  without `restrictedReads`, the bare name reaches the runner unchanged. One test in
  `test/core/render/diagReq.jar.requirements.test.ts` (or the render pipeline's tests) shows that
  `renderPreviewDocument` passes `restrictedReads` to `renderPlantUmlDiagrams`.
- **`test/core/frontmatter/schemaRefBoundary.test.ts`** (new, `FMSCHEMA-023#S11`; not in
  `okfFrontmatter.test.ts`, which has 1,378 of its 1,500 lines), in a temporary folder with
  `nodeSchemaFiles`: `../../x.yaml`, an absolute path and an outside-pointing link (under
  `needsSymlinks`) each give a reference to the schema root, one warning row with the reference,
  and the outside file's content appears nowhere in the resolved schema; a subfolder reference is
  inlined; a second analysis of the same document still shows the row (the cache).
- **`test/node-services/schemaFiles.test.ts`**: `nodeSchemaFiles.realpath` returns the real path
  of a file and of a link, and `undefined` for a missing path.

### 10. CHANGELOG

Add the `## Unreleased` line of the fix to `CHANGELOG.md`, with its `(CR-…, PR #…)` references,
as required by `pull-request.guidelines.md` ("CHANGELOG line") and step 2 of
`release-process.guidelines.md`. The line names the refusals a user can meet: a PlantUML JAR
include that uses a `!define` with parameters, a `!definelong` or a redefined word (Q6); a JAR
diagram whose includes cannot all be checked; for a file outside a workspace folder, a relative
JAR or executable path and a bare `java` or `plantuml` found only in the document's folder on
Windows; and a schema reference leaving the schema folder.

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
  `webviewScripts.ts` and `injectPreviewThemeControl` are in this CR's scope, with the same kind of
  fix (the tree, or a splice that cannot be fooled). This spec picks the splice, because it costs
  no second parse; Q8 makes it conditional.
- **cyber-medium-1-Q1.** The destination is the running batch batch-13, at once.
- **cyber-medium-1-Q2 (`9b9265a4` limits): A.** Refuse a diagram past the limits (depth 8, 64
  files, an included file over 5 MiB or unreadable), keeping the limits at 8 and 64 (section 5).
- **cyber-medium-1-Q3 (`376e1f02`): A.** For a file outside any workspace folder, the JAR gets the
  restricted rules of the built-in engine, and a relative `jarPath` or `executablePath` is refused
  (section 6).
- **cyber-medium-1-Q4 (`09d0a977`): A.** The schema folder only, by real path; `realpath` joins the
  `SchemaFiles` port; the known issue leaves FMSCHEMA-023 (and FMSCHEMA-024, per the critic fix)
  (section 7).
- **cyber-medium-1-Q5 (Chief of Staff).** Under restricted reads on Windows, a bare `java` or
  `plantuml` is resolved on the `PATH` only; no effect for a user with the program on the `PATH`
  (section 6, DIAG-084 S11).
- **cyber-medium-1-Q6: A (owner).** The refusals of a `!define` with parameters, a `!definelong` and
  a redefined word are accepted; section 4 has visible refusals and the CHANGELOG line names them.
- **cyber-medium-1-Q7: A (owner).** `!define` definitions carry across the whole include tree of
  the diagram, in reading order (section 4).
- **cyber-medium-1-Q8 (Chief of Staff).** Section 1 is conditional on the replay of Evidence 0; the
  PlantUML claims are "per the report, not proved here" and the Verifier confirms each against a
  real JAR.
- **Spec critic:** yes (security fixes of shared code).

## Out of scope

- **The policy's `script-src`.** It allows the webview source, so a script element that escaped
  the sanitizer could still load a workspace file. This CR closes the known escapes. Narrowing
  `script-src` is the leftover risk recorded in the `cyber-analysis` umbrella.
- **`injectContentSecurityPolicy`** (`src/core/security/html-sanitizer.ts`). CR 576 changes it, in
  the same batch. This CR does not touch that file.
- **`injectPropertiesTable` and the removal of the status `aside`.** Their regular expressions
  need a literal `"`, which a serialized attribute value cannot hold.
- **The other MEDIUM and LOW findings.** They are in their own CRs (`cyber-medium-2`, `-3`, `-4`,
  `cyber-low`).
- **The preview sanitizer's own URL check.** The preview page does not keep `set` or `animate`,
  and its policy blocks `javascript:` navigation.
- **Higher PlantUML limits** (option B of the first draft) and **turning the JAR off under
  restricted reads** (options B and C): not chosen. Options (b) and (c) of Q5: not taken.
- **A `PATH` lookup on other platforms**, where a shell-less spawn does not search the working
  folder.
- **The other FMSCHEMA-023 known issues** (shared inlined set, JSON pointer with a leading slash,
  sibling keywords): unchanged.
- **Release notes.** The release CR writes them.

## Evidence

0. **Replay of the splice vectors (section 1, step 1), first.** Run after `just dev` (parse5 8.1.1
   from the lock file). The Driver records, per vector, whether it reaches the page, and so whether
   step 2a or 2b applies. The PR body carries the table.
1. **New tests fail before the fix and pass after it.** At the parent commit: the `$'` diagnostic
   copies the scripts, the disguised URLs reach the export, the S9 and S10 rows return
   `undefined`, the S11 rows start a process or the bare name from the document's folder, and the
   outside schema file is inlined. Under step 2b, the reaching vectors leave an `img` or move an
   insertion. Under step 2a, the TRUST-011#S3 tests pass at the parent commit too, as guards; the
   PR says so. The Inspector or the Verifier reruns them at the parent commit.
2. **Existing tests pass unchanged**: those of `test/security/`, `test/core/preview/`,
   `test/core/export/`, `test/core/render/plantUmlJarIncludes.test.ts`,
   `test/core/render/plantUmlRenderer.test.ts` and `test/core/frontmatter/`, plus the "normal page"
   test of section 9.
3. **Windows `PATH` behaviour (Q5).** The Driver confirms on the Windows CI shard, or locally on
   Windows, that Node's shell-less spawn does search the working folder before the `PATH`, and
   records the result in the PR; if it does not, the code stays (cheap) and the PR says so.
4. **Performance.** No new parse; the extra PlantUML scans run only for JAR diagrams; the schema
   check adds one `realpath` per inlined file, inside the cached resolution; the `PATH` lookup runs
   only under restricted reads on Windows. The `perf` job (`just ci-perf enforce`, on the push to
   `main`) holds the KPI maximums; before the merge, a heavy run on the branch
   (`gh workflow run ci.yml --ref <branch> -f heavy=true`) or `just perf-kpi` locally.
5. **Static checks.** `just check` passes (types, import boundaries, unused exports, markers, unit
   and security tests); `just requirements-lint` and the CI okfreq check pass.
6. **PlantUML claims against a real JAR (Q8).** The Verifier runs, with a real PlantUML JAR, one
   diagram per construct of section 4 (include name with `#` cut at the last `!`, block comment,
   `\` join, lone CR, object-like `!define`, `!define` with parameters, `!definelong`,
   `%load_json`, `!theme … from`, `<img:…>`) that reads a marker file, and records whether the JAR
   reads it. A construct not confirmed keeps its check; the PR body lists it.
7. **Completion gate.** `just preflight` passes. On Windows it runs the static and security
   stages, and CI runs the rest.
8. **Commits.** `fix(render): find the page head and body past attribute values` (only with step
   2b), `fix(render): keep a dollar sign in a status message as text`,
   `fix(render): drop disguised script URLs from the HTML export`,
   `fix(render): check every file a PlantUML JAR diagram reads`,
   `fix(render): refuse a JAR diagram whose includes cannot be checked`,
   `fix(render): apply restricted reads to the PlantUML JAR` and
   `fix(frontmatter): keep schema references inside the schema folder`; with step 2a, the
   TRUST-011#S3 tests go in `test(render): guard the page insertions against attribute values`.

## Questions for the Chief of Staff

None. Every point is decided in `02-answers.md`.
