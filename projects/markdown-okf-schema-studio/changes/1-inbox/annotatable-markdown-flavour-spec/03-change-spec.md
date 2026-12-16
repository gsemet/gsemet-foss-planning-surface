# Collaborative Flavored Markdown (CFM): official specification

## Goal

Someone who writes a Markdown tool, or an agent that writes Markdown, can read one page that says
exactly how the Studio's Markdown is written: comment threads first, then everything else the Studio
adds to GFM. The page teaches by example, each example stands beside what the Studio displays, and
the tests prove that the Studio still renders it. The flavour has its own name, **Collaborative
Flavored Markdown (CFM)**, and its own version, **0.1**. The page is easy to share on X.

The change describes the format the Studio reads and writes today, the places where it differs from
GFM included. It changes neither the format nor the Studio.

## Facts this relies on

Read in the repository on 2026-12-16 (`main` at `06ceb671`; the pull request job, the web host and the
theme at `cb459a03`). Other changes of batch 15 touch the same requirements and comment code: the
coder checks names and wording again at the head.

| Fact | Where |
| --- | --- |
| The site is built by `npm run site` (`test/site/buildSite.ts`), which deletes `out/site` and rebuilds all of it. A page stays online only if each build makes it again. | `main()` |
| Every `docs/**/*.md` becomes a site page, except clip sources and performance reports. | `renderedMarkdownFiles()` |
| A site page is rendered without the Studio's page script: it shows no highlight, no open thread, no frame and no drawn diagram. | `renderMarkdownBody()` |
| Social cards (Open Graph and Twitter tags, a 1200 x 630 picture drawn in Chromium) exist for the site's other pages. | `test/site/socialCard.ts`, `siteHead.ts` |
| The whole Studio runs in a plain Chromium page, without VS Code, over the web host. A page with no stored choice shows the Cream theme. | `src/host-web/`, `test/host-web/studioInChromium.test.ts`, `src/core/state/previewTheme.ts` |
| The helper that opens the web host in the tests imports `after` from `node:test`, so the site build cannot use it as it is. | `test/host-web/hostPage.ts` |
| `npm run site` compiles but does not build the page bundles this needs: `npm run bundle`, then `npm run bundle:web-host`, which stops if the first has not run. | `package.json`, `scripts/web-host-bundle.mjs` |
| The site is published at a release tag only. A pull request never builds it: the `gallery` job runs only on a dispatch with `heavy=true`. | `pages.yml`, `ci.yml` |
| The job `viewer-graph` runs on every pull request, with no path condition, and holds the site's Chromium tests. The `visual` jobs are skipped when only `docs/` changes. | `ci.yml`, `scripts/visual-scope-paths.txt` |
| A new folder under `docs/` enters the VSIX unless `.vscodeignore` names it, and the package step then refuses it. | `.vscodeignore`, `scripts/package-content-allowlist.txt` |
| The examples of the writing skill are already rendered by a test; its helpers can be shared. | `test/core/render/writingSkill.test.ts` |

## Decisions

Each answer of `02-answers.md`, and the section that carries it.

| Answer | Decision | Section |
| --- | --- | --- |
| 1, 5 | The name is Collaborative Flavored Markdown, CFM | 1 |
| 2 | Everything the Studio adds to GFM is covered, not only annotations | 2 |
| 3 | A thread on a whole diagram is described as today; a target on an element of a diagram is announced as not defined yet | 2, Annotations |
| 4 | CFM has its own version, from a 0.1 draft whose format may still break | 1 |
| 6 | Full definitions for the Studio's inventions only; for the rest, what is supported, one example each, the deviations, a link to the source | 2 |
| 7, 12, 16 | One page, five modules, one change; a tool may claim one module. The names and contents of the modules are those of answer 24 | 1, 2 |
| 8 | Twin addresses, HTML and `.md`, announced by the page, with two buttons | 3 |
| 9 | Every example is run by the tests; no list of tolerated deviations from the specification | 5 |
| 10, 26 | The Markdown beside a capture of the real Studio page, made again at each site build | 4 |
| 11 | The legacy comment formats are not mentioned | 2 |
| 13 | The format alone; nothing on how a reading tool must behave | 2 |
| 14 | The text is under CC BY 4.0; the repository stays MIT | 1 |
| 15 | `/cfm/` shows the latest version, `/cfm/0.1/` stays online for good | 3 |
| 17, 18 | Social card: picture, title and description | 6 |
| 19 | Grilled enough; next batch; a spec critic reads this | none |
| 20, 24 | A GFM base, raw HTML included, then Annotations, Extensions, MyST, Diagrams, Properties | 2 |
| 21, 25 | CFM 0.1 declares where it differs from GFM; `close-the-gfm-gaps` closes those gaps right after | 2, GFM base |
| 22 | Every pull request displays every example in a real Chromium, in an existing job | 5 |
| 23 | Image files beside the document and SVG written in it; an image from the web is announced as not defined yet | 2, Annotations |
| 27 (1) | The Markdown is at `/cfm/index.md` and `/cfm/0.1/index.md` | 3 |
| 27 (2) | A wording fix keeps the version; a changed rule or example result changes it | 1 |
| 27 (3) | The tests follow the latest version; an older one keeps its frozen pictures | 4, 5 |
| 27 (4) | The old bold alerts (`> **Note**`) are not mentioned | 2 |
| 27 (5) | The licence credits "the Markdown OKF-Schema Studio project", no person's name | 1 |
| 27 (6) | The new StRS "A tool author learns the Studio's Markdown from its specification" is approved by the owner | 5 |

## 1. The specification text

**One Markdown source per version**, committed: `docs/cfm/0.1/index.md`. The files its examples use
(pictures, diagram files, a chart's data, included documents) sit in `docs/cfm/0.1/files/`. The schema
of the Properties example sits in `docs/cfm/0.1/_schema/`, beside `index.md`: the Studio looks for
`_schema` from the document's folder up to the workspace root, never down into a subfolder such as
`files/` (FM-006). The page, its `.md` twin, the renderings and the tests all read that source; there
is no second copy.

The page opens with, in this order:

1. The name, "Version 0.1, draft", and one sentence saying that the format may still change before
   1.0 and that this version is not the Studio's version.
2. A commented sentence and its rendering, so that the idea is understood before any rule.
3. What CFM is: a GFM base, with its declared differences, plus five modules.
4. How to claim support: "CFM 0.1", or one module, such as "CFM 0.1, Annotations module".
5. How to read the examples, and a table of contents.

It ends with the licence notice: CC BY 4.0, with the link to its text, and whom to credit: "the
Markdown OKF-Schema Studio project", with the page's address and no person's name. The full licence
text is committed as `docs/cfm/LICENSE`. The notice covers the specification's text, examples and
pictures; the repository's `LICENSE` does not change.

**When the version changes.** A typo or a clearer sentence is corrected in place and keeps the
version. A changed rule, or a changed result of an example, makes a new version. A version that has
never been published may still be changed under its number. This rule is written in `CONTRIBUTING.md`.

Writing rules for the text:

- Plain English, short sentences; each rule is followed by an example.
- Examples are numbered through the page ("Example 12") and each has its own link.
- No personal data in the text, examples or pictures: first names only, invented (Ada, Bob), no user
  name, no path of a machine. The only e-mail addresses are invented ones at `example.com`, in the
  examples that need one.
- The text stands alone: it names no source file, test or requirement of the repository.

## 2. The GFM base and the five modules

The facts below are the content to write. The requirements named are where the coder checks each
rule; they are not cited on the page.

| Part | Holds | Depth |
| --- | --- | --- |
| GFM base | GFM, raw HTML, the differences from GFM | A link to GFM; the differences in full |
| Annotations | Comments and threads | In full |
| Extensions | Radio lists, checkboxes outside lists, colour spans, GitHub alerts, table of contents markers, wikilinks, context tags, SVG | The Studio's inventions in full, the rest as a supported list |
| MyST | Directives, roles, footnotes, `{include}`, `{toctree}`, `{contents}` | Supported list |
| Diagrams | Mermaid, PlantUML, Vega-Lite, Vega, Excalidraw, draw.io | Supported list |
| Properties | Front matter and OKF schemas | Supported list |

A "supported list" gives what is supported, one example each, the deviations, and a link to the
source (answer 6).

### GFM base

The section links to the GFM specification and does not repeat it. It then says two things.

**Raw HTML.** Which elements and attributes are kept, from the allow-list (PREVIEW-012, GFM-017), with
one example each of: a centred `<div>` or `<p>`, an `<img>` with a width, a `<picture>` with a dark and
a light image, `<details>` with its `<summary>`, `<kbd>`, `<sub>` and `<sup>`, and a table with a cell
on two columns. Scripts, event handlers and everything else outside the list are removed.

**Where CFM 0.1 differs from GFM.** One table, then one numbered example per row, two for the last row.
The list is the one of answer 25:

| Written | GFM | CFM 0.1 | Checked in |
| --- | --- | --- | --- |
| A bare `ada@example.com` | A link | Text | GFM-013 S3 |
| `mailto:ada@example.com`, `xmpp:ada@example.com` | A link | Text | GFM-013 S4, by its rule |
| `~x~` | Struck | Text, tildes shown | GFM-014 S2 |
| `~~~x~~~` inside a sentence | Text, tildes shown | Struck, with one tilde left on each side | No requirement |
| `www.example.com` | Opens `http://www.example.com` | Opens `https://www.example.com` | GFM-013 S1 |
| HTML that GFM disallows, such as `<script>` | The tags shown as text | Inside a sentence, the tags are removed and their text stays; as a block of its own, the tags and their text are removed | PREVIEW-012 S7, for the block only |

- The last row names the nine tags GFM disallows: `title`, `textarea`, `style`, `xmp`, `iframe`,
  `noembed`, `noframes`, `script`, `plaintext`. Its two examples, whose results were seen for each of
  the nine at `cb459a03`:
  - inside a sentence, `a <script>T</script> b` gives `a T b`;
  - as a block, with the opening tag, `T` and the closing tag each on a line of its own and no blank
    line between them, nothing is shown.
- The page defines a block by that form. On one line, `<xmp>T</xmp>`, `<noembed>T</noembed>` and
  `<plaintext>T</plaintext>` are read as a sentence, so `T` stays, even with nothing else on the line.
- PREVIEW-012 S7 says that script, style and iframe are dropped with their content, which is not true
  inside a sentence. This gap needs no separate report: `close-the-gfm-gaps` rewrites that rule right
  after this change.
- The `~~~x~~~` example stands inside a sentence: alone at the start of a line, it opens a code block.
- These differences are rules of CFM 0.1. They have expected results like any other example, so they are
  not deviations from the specification, which answer 9 forbids.
- The page does not announce that they will go away.
- The coder checks each row at the head. CR-623, if merged, lists the same differences in
  `test/core/render/gfm-spec-examples/deviations.json`, plus one that answer 25 does not hold: the
  `<p>` inside a tight task list item, which a reader cannot see. It is not added to the page. Any
  other difference found is reported to the Chief of Staff, not added without the owner's word.

**What `close-the-gfm-gaps` does to this list.** That change comes right after this one, in the same
batch, and closes the six rows. Nothing is fixed here. In its pull request, for each gap it closes:

1. it removes the row from the table;
2. it keeps the example as a plain GFM one, or removes it, and corrects its expected result in
   `0.1.json` (section 5); the example test fails until this is done, so a closed gap cannot stay
   declared;
3. once no row is left, it removes the subsection and corrects the sentence "with its declared
   differences" of the opening.

While the page has not been published by a release, this is done in `docs/cfm/0.1/` and CFM stays 0.1.
If a release has published it, the change adds `docs/cfm/0.2/` and leaves 0.1 as it was, with its
pictures frozen (section 4).

### Annotations (defined in full)

| Subject | What the page defines |
| --- | --- |
| Plain comment | An HTML comment that is not one of the thread forms below. `<!-- TODO: text -->` is a to-do, in any case, colon optional; so is the word `TODO` in a sentence (REVIEW-024, 025). |
| Markers | `<!-- COMMENT:<id>:start -->` and `<!-- COMMENT:<id>:end -->` around the commented passage, each exactly once, in that order (REVIEW-045, 047). |
| Identifier | 1 to 64 letters, digits, `_` or `-`, for a thread and for a message. One thread block per identifier. |
| Thread block | An HTML comment of its own at the top level of the document, not in a list, a quote or a paragraph. First line `<!-- COMMENT:<id>:thread`, last line `-->`. |
| Resolution | The word `resolved` after `thread` on the first line. Without it, the thread is open. |
| Message | `<comment id="..." name="..." date="...">`, the text on the lines below, `</comment>`. The three attributes are required, once each, and no other is allowed. At most 200 messages, each of at most 10 000 UTF-16 code units, counted once the escapes are undone. |
| Author and date | `name` is free text. `date` is an ISO 8601 date and time in UTC that names a real day, such as `2026-12-03T13:00:00.000Z`. It must end in `Z`; an offset such as `+00:00` is not valid. The seconds are optional, and so is their fraction, of 1 to 9 digits (`UTC_DATE` in `src/core/comments/inFileThreads.ts`). |
| Escaping | `&`, `<` and `>` as `&amp;`, `&lt;` and `&gt;` in a text; also `"` as `&quot;` in an attribute. |
| Where markers go | Around words of a paragraph, heading, list item, quote, note, table cell or link text; just outside a code span, a role, inline math, an image or a web address; on lines of their own around a code block, a diagram, a figure or math. Where a start marker goes when the passage opens a line (REVIEW-046). |
| Where they do not count | In code, in a code span and in the front matter, the same text is only text. |

Then what a thread can be attached to, one example each:

| Attached to | Form |
| --- | --- |
| Words, a link, a table cell, a heading | The two markers, no target |
| A whole code block | Markers around the block, no target |
| A passage of a code block | Markers around the block, and `<target kind="code" block="1" start="2:12" end="2:25">` holding the passage's text: rank of the block, line and column from 1, both ends included. The counts are defined below (REVIEW-057, 058) |
| A whole image | Markers around the image, no target |
| Frames of an image file | `<target kind="image" image="1" src="...">` with 1 to 20 `<frame x="" y="" width="" height=""/>`, in the image's own pixels from its top-left corner, at most two decimals (REVIEW-065 to 067) |
| Frames of an SVG written in the document | The same with `picture="svg"` and no `src`; the units are those of the `viewBox` or, without one, of the SVG's `width` and `height` (REVIEW-067 S3) |
| A whole diagram | Markers around the diagram, no target |

The `<target>` comes before the first message, at most once. The images of 0.1 are the image files
beside the document and the SVG written in it (answer 23).

For a passage of a code block, the page says what each number counts (REVIEW-057, REVIEW-058 S4):

- **`block`:** the rank, from 1, among the code blocks between the two markers, in the order the page
  shows them, those inside a list, a quote, a note or another container included. Fenced code,
  indented code, `{code}`, `{code-block}`, `{sourcecode}` and `{code-cell}` count. A diagram, math and
  a `{literalinclude}` do not.
- **Line:** line 1 is the first line of the block's content. The fence, the option lines and the
  indentation of the container are not counted.
- **Column:** Unicode code points, so an emoji of one code point is one column
  (`src/core/comments/codeTarget.ts`).
- **Length of the text:** 1 to 10 000 UTF-16 code units, once the escapes are undone, so the same
  emoji counts for two. It is the unit of a message's limit too: both are a `text.length` in the code
  (`isCodeTarget` in `codeTarget.ts`, `readThreadBlock` in `inFileThreads.ts`).

One example holds an emoji before the passage, so that the column count is seen and tested.

Three sentences say what 0.1 does not define:

- a target on an element of a diagram;
- a thread on an image from the web;
- how a tool finds a passage again once the code above it has changed. A stored position is the one at
  the time of writing.

The first sentence is true at `06ceb671`. The backlog item `comments-on-an-element-of-a-diagram` will
add `<target kind="diagram">`, and no example would fail. The coder reads the sentence again at the
head: if that item is merged first, the sentence is not written, and the coder asks the Chief of Staff
what 0.1 says instead, since answer 3 was given before that target existed.

Invalid forms are shown too, a few, each with the rule it breaks (a marker missing, a message
without a date, a target after a message). The page says "this is not a valid thread" and stops
there: what a tool then displays is the Studio's behaviour, not the format (answer 13). For the same
reason the Studio's cap of 1000 threads per document and its placement limits are left out.

### Extensions

Defined in full, as the Studio's own:

- **Radio list:** two or more consecutive items of one list, bulleted or numbered, each starting with
  `( )`, `(x)` or `(X)`, then a space or a tab. `(x)` and `(X)` both select the option. A blank line
  between two items ends the group (MDEXT-005 S2, 006). A group has at most one selected option: two
  `(x)` in one group is not valid CFM, and the page stops there.
- **Checkbox outside a list:** `[ ]`, `[x]` or `[X]` in a paragraph, a table cell, the body of a
  directive or the title of an admonition; `[x]` and `[X]` are both checked. Where it stays text (a
  heading, code, an escaped bracket, a link) (MDEXT-002, 003).
- **Colour span:** `<span style="color: ...">`, and the background; the colour forms accepted, and
  that a span with any other form has no colour (MDEXT-004).
- **Context tags:** a lower-case tag alone on its line, with its closing tag, around Markdown; the names
  accepted, nesting, and the tags that are never context tags (MYST-005).

Supported, from elsewhere, one example each with the deviations and a link to the source:

- **GitHub alerts:** `> [!NOTE]` and the other types, and where an alert ends (GFM-015). The old bold
  form is not mentioned (answer 27).
- **Table of contents markers:** `[TOC]` and `[[_TOC_]]` (PREVIEW-013).
- **Wikilinks:** the forms accepted, and how a name finds its file (PREVIEW-004, 058).
- **SVG:** the `svg` fence and the raw `<svg>` block, and what is removed from a drawing (DIAG-024). An
  `<svg>` inside a sentence is not drawn.

### MyST (supported list)

With a link to the MyST documentation: admonitions and their fold, version notes, cards, grids, tabs,
figures, code with a caption or line numbers, `list-table` and `csv-table`, math, labels and `{ref}`,
`{kbd}`, definition lists, footnotes (GFM-019), `{include}` (PREVIEW-005, 006), `{toctree}` (MYST-014)
and `{contents}` (PREVIEW-013).

The section on `{contents}` and the `[TOC]` marker of Extensions each link to the other.

### Diagrams (supported list)

With a link to each project: Mermaid, PlantUML, Vega-Lite, Vega, Excalidraw, draw.io. Then the ways to
write one, common to all: a fence, a directive with a body, a directive with a file, an image link
alone in its paragraph; and the shared options (`:alt:`, `:width:`, `:align:`, `:caption:`, `:label:`,
and `:page:` for draw.io).

### Properties (supported list, from OKF)

Front matter as a YAML mapping at the top of the file; how a document's type names its schema and
where the schema is found (FM-006); the field links declared by `x-okf-link` (FM-012); a field shown
in the text with `` `= this.field` `` (PREVIEW-014), here because it reads the front matter. Links to
OKF and OKF-Schema. One example without a schema, one with.

The example with a schema finds it in `_schema/` beside `index.md` (section 1). That folder applies to
every example of the page, so an example without a schema declares no `type`: with a type that has no
file there, the Studio shows "No schema found for type ..." (FM-006 S5).

### Where the lists come from

The supported lists are taken from "What renders" and "Limits" in
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` and from the requirements, at the head. A
syntax found there that this section does not name goes to the module of its family; if none fits, the
coder asks the Chief of Staff. The legacy comment formats appear nowhere (answer 11). The writing skill
does not change: no rendered syntax does.

## 3. The pages and their addresses

```mermaid
flowchart LR
  S["docs/cfm/0.1/index.md<br/>one source"] --> H["HTML page"]
  S --> M[".md twin"]
  S --> T["Tests: every example"]
  S --> R["Captures of the real Studio"]
  R --> H
```

| Address, under the site's root | Content |
| --- | --- |
| `cfm/` | The latest version, HTML |
| `cfm/index.md` | Its Markdown text |
| `cfm/0.1/` | Version 0.1, HTML, kept for good |
| `cfm/0.1/index.md` | Its Markdown text |

- Each `.md` file is the committed source, byte for byte. The `files/` and `_schema/` folders are
  copied beside it, at both addresses, so its relative links work and its schema is found.
- The HTML page announces its twin in its head:
  `<link rel="alternate" type="text/markdown" href="index.md">`. One visible line at the top says the
  same to a reader or an agent: "This page as Markdown: index.md".
- Two buttons at the top: **Copy raw text** copies the whole `.md` text and then reads "Copied" (or
  "Copy failed"); **Download .md** saves it as `cfm-0.1.md`.
- A plain request to the HTML address gets HTML: the accepted limit of answer 8.
- The site's navigation gets one entry, **CFM**, that leads to `cfm/` (`test/site/siteHeader.ts`),
  between How we test and Gallery. The header then has nine links, in this order: Home, Contributing,
  How we ship, How we test, CFM, Gallery, Videos, Performance, Requirements. The requirement and the
  tests that fix the eight links of today change with it (section 5).
- The two HTML pages name each other's address, so a reader can quote the fixed one.
- The versions are the folders of `docs/cfm/`; the highest is the latest. A later version adds a
  folder and deletes none.

Code: a new module `test/site/cfmSpec.ts` builds these pages, called by `main()` of `buildSite.ts`.
`renderedMarkdownFiles()` leaves out `docs/cfm/`, so the text is not published a second time under
`docs/`. `siteHead.ts` takes the alternate link. `site-manifest.json` lists the new pages.
`.vscodeignore` gets `docs/cfm/**`: the specification is not shipped in the extension.

## 4. The rendering beside each example

On the HTML page, each example shows its Markdown on the left and what the Studio displays on the
right; on a narrow screen, one above the other. Under both, the sentence that describes the result.
In the `.md`, only the Markdown and that sentence.

- The rendering is a picture: the site build opens the example in the real Studio page, in Chromium
  through the web host, and captures it. Nothing is redrawn by hand or imitated with the site's own
  styles.
- The Cream theme, as everything on the site. The picture's alternative text is the sentence.
- A thread example is captured with its thread open, its highlight visible; a frames example with its
  frames drawn and its thread open.
- The capture waits for the page to report that it is ready and that its diagrams are drawn, never
  for a delay.
- An example the Studio cannot display, or a Chromium that does not start, stops the build with the
  example's number, as a missing social card does today. No page is published with a hole.
- The pictures of the latest version are not committed: each build makes them again.
- An older version keeps frozen pictures: the change that brings the next version commits those of the
  version it replaces, and the build copies them. There is no older version today, so nothing is
  built for this now.

**One capture function, two users.** The site build and the pull request test (section 5) open an
example with the same code, in a new module without `node:test`, `test/site/cfmCapture.ts`. The part of
`test/host-web/hostPage.ts` that serves the web host moves to a shared module; the tests that use
`hostPage.ts` keep working. The capture gives the web host the example as a document of the folder
`docs/cfm/0.1/`, with its `files/` and `_schema/`: their text, their list, the addresses of the
pictures, and `find`, which wikilinks and includes need to look beyond the document's folder
(`docs/embed/README.md`).

The build needs the page bundles. The recipes that build the site (`site-assemble`, `ci-gallery`)
therefore run `npm run bundle`, then `npm run bundle:web-host`, before the site, in the `justfile`,
with no new step in a workflow file.

| Where the examples are displayed | What is there | What is absent |
| --- | --- | --- |
| A developer's machine, `just site-assemble` and `just ci-viewer-graph` | Chromium (from `just dev`); Windows, macOS or Linux | Reports of a heavy run, unless downloaded |
| CI job `viewer-graph`, `just ci-viewer-graph`, on every pull request | Ubuntu, Chromium, plantuml, graphviz | A VS Code window, the reports of the heavy jobs; the page bundles, until this change builds them |
| CI job `gallery`, `just ci-gallery` | Ubuntu, Chromium, plantuml, graphviz, the reports | A VS Code window; the bundles, the same |
| `pages.yml`, reports reused | Ubuntu, `npm ci`, Chromium, the reports | Java PlantUML, graphviz, a display; the bundles, the same |
| `pages.yml`, fallback | The same, with plantuml, graphviz and `xvfb-run` | The bundles, the same |

The renderings must work in all five: they use the Studio's built-in PlantUML engine, which needs no
Java, and a headless Chromium. The examples use no network. Fonts differ between systems, so no test
compares a picture with a stored one.

## 5. Every example is run by the tests

Both tests below read the committed source of the latest version at the head under test, today
`docs/cfm/0.1/index.md`. An older version is no longer run.

### The example test, in `just check`

A new test, `test/core/render/cfmSpecExamples.test.ts`, takes every numbered example and renders it
with the Studio's own pipeline (`renderPreviewDocument`), as a document of the folder `docs/cfm/0.1/`,
with the files of `files/` and the schema of `_schema/`.

Beside it, `test/core/render/cfm-spec-examples/0.1.json` holds the expected result of each example,
by number, written by hand from the rule and not copied from the output:

- for a thread: what is read back (identifier, resolved or not, authors, dates, texts, target), that
  it is anchored, and that no marker shows in the page;
- for an invalid thread: that it is not accepted;
- for the others: the elements, their nesting and their text, and the address of a link.

The test fails, naming the example, when:

- an example gives another result than expected;
- an example has no expected result, or an expected result has no example;
- a module, or a row of the differences from GFM, has no example;
- an example gives a warning or an unresolved directive that is not its subject.

There is no list of tolerated deviations. The failure message gives the two ways out: fix the code,
or change the specification, and its version by the rule of section 1, in the same pull request.

### The display test, in the job `viewer-graph`

The example test does not see what the page script draws. A new Chromium test,
`test/site/cfmSpec.browser.test.ts`, therefore displays **every** example in the real Studio page, on
every pull request, with the capture function of section 4. It fails, naming the example, when:

- the page does not report that it is ready, or the capture fails;
- a thread example has no highlight or its thread does not open, or a frames example does not draw the
  stated number of frames;
- a diagram is not drawn, or an image is missing;
- the page shows an error or a warning that is not the example's subject.

It runs in the existing job `viewer-graph`, through `just ci-viewer-graph`:

- **Why this job:** it runs on every pull request with no path condition, and already has Chromium and
  the site's browser tests. The `visual` jobs would skip a pull request that changes only the
  specification.
- **What must be built there:** `npm run bundle`, then `npm run bundle:web-host`, added to the
  `ci-viewer-graph` recipe between `npm run compile` and the tests. Today it builds no bundle.
- **What else changes:** `test:viewer-graph` in `package.json` gets the new file. `ci.yml` gets no new
  job or step; only its comment on what the job holds is updated. Without the bundles the test fails
  there (`STUDIO_REQUIRE_CHROMIUM=1`), it is never skipped.
- **Time:** the job took 1 min 46 s to 2 min 30 s in four recent pull requests, for a limit of 15
  minutes, which is not raised. The job `embed` builds the same bundles and more in under 3 minutes.

The texts that say what `viewer-graph` runs are updated with it: `docs/how-we-test.md`,
`CONTRIBUTING.md` and the comment of the recipe.

### What no test sees

The tests do not see a change that breaks no example, such as a new kind of target or a new
directive. `AGENTS.md` therefore gets one line, in its list of guidelines, for **any** change to the
comment format or to a rendered syntax, whether or not an example fails: read the specification again,
what it says is not defined and the differences from GFM included, and correct in the same pull request
what is no longer true.

If CR-623 (the GFM examples as evidence) is merged first, its comparison helpers are reused. This
change does not wait for it.

### Requirements

New SwRS under the `delivery` scope, with ids from `okfreq new`, one for each of: the specification's
examples give the stated results and are displayed; the pages, their twins and their versions; the
rendering beside each example; the social card. They derive from a new StRS, "A tool author learns
the Studio's Markdown from its specification", which the owner has approved (answer 27). The tests also
carry `@tests_req` for the existing format requirements they prove. `just requirements-update` and a
dated entry in `requirements/tiers/log.md`.

**A new actor.** A StRS names one actor of a closed list, and "tool author" is not in it. The approved
title is kept, and this change adds "tool author (only in `delivery`)" to both places that hold the
list: "Actors" in `requirements/guidelines/project.guidelines.md` and the "Actors" entry of
`.agents/glossary/common.md`. The pull request names it as a rule change.

**Where the new StRS is accepted.** Its product is the published page, not the editor, and
`just check-markers` refuses an `@accepts_req` under `test/site` for any StRS it does not list. This
change adds the new id, as given by `okfreq new`, to:

- `ACCEPTANCE_OUTSIDE_VSCODE` in `scripts/check-marker-companions.mjs`, and the `accepts-placement`
  failure message that lists the exceptions;
- "Benches" and "Scenario and path markers" in `requirements/guidelines/project.guidelines.md`;
- the list of use cases whose product is not the editor in `docs/how-we-test.md` (lines 74 to 77 at
  `cb459a03`).

The test that carries its `@accepts_req <id>#S<n>` is the Chromium test of the built page in
`test/site/cfmSpec.browser.test.ts` (evidence 6), named "a tool author reads an example beside its
rendering and takes the page's Markdown".

An existing one changes: SwRS-MDOKFSTUDIO-DELIV-013 names the eight links of the site header, in
order, in its description, its normative text and S1, and says "eight links" in S2. It goes to the nine
links of section 3. S1 also lists, in its GIVEN, the pages it covers: the two CFM pages, `cfm/` and
`cfm/0.1/`, are added there. With it go the two tests that assert the eight: `test/site/siteTheme.test.ts` (the
list and the test's title) and `test/site/siteLinks.test.ts` (the requirements page's links). The other
header tests, in `siteLinks.test.ts` and `test/site/requirementsViewer/write.test.ts`, assert How we
ship then How we test, and Gallery to Requirements, side by side: the place of CFM leaves them true. The
"Site header" entry of `.agents/glossary/common.md` lists the links too and is updated. CR-624 rewrites
the same `delivery` requirements: the coder reads the text of DELIV-013 again at the head and changes
the wording found there.

## 6. The social card

Built with the site's existing card code, for both HTML pages:

- **Title:** "Collaborative Flavored Markdown (CFM)"
- **Description:** "Comment threads on text, code and images, stored in the Markdown file itself. An
  open specification, with examples."
- **Picture,** 1200 x 630: on the left, a few lines of commented Markdown; on the right, the same
  text with its highlight and its thread open, taken from the real rendering of section 4. It must be
  readable at the size X shows on a phone, so few lines and large type.
- The alternative text describes the picture. Each page's card gives that page's own address.

## Out of scope

- Any change to the format, the renderer, the comments or the extension.
- Closing a difference from GFM: `close-the-gfm-gaps`, right after.
- How a reading tool must behave: finding a passage again, orphaned threads, what is displayed.
- A target on an element of a diagram, and a thread on an image from the web.
- The legacy comment formats and the old bold alerts, even to say that they exist.
- Repeating the GFM, MyST, Mermaid, PlantUML, Vega, Excalidraw, draw.io or OKF documentation.
- Serving Markdown at the HTML address by content negotiation: GitHub Pages cannot.
- A check of npm, trademarks or domains for the name; a domain of its own; the post on X.
- Publishing: the page goes online at the next release after the merge, by the release procedure.

## Evidence

Before the push, on the coder's machine:

1. `just preflight` passes. On Windows it runs neither the site build nor the Chromium tests, so
   `just site-assemble` and `just ci-viewer-graph` are also run and their results given.
2. The example test passes, and is shown to fail, with its message, in three cases tried and undone:
   an expected result changed, an example added without its result, a rendering rule broken in the
   code.
3. The display test passes, and is shown to fail, naming the example, in two cases tried and undone: a
   diagram that cannot be drawn, and the bundles removed while Chromium is required.

In the pull request:

4. The job `viewer-graph` is green, its log shows as many examples displayed as the source holds, and
   its duration is given beside the 15 minute limit.
5. Tests on the built pages, in `test/site/cfmSpec.browser.test.ts`, in the job `viewer-graph`. A pull
   request never builds the site, so these tests build the CFM pages themselves, with
   `test/site/cfmSpec.ts`, into a temporary folder: the four addresses exist; both `.md` files equal
   the source byte for byte; the alternate link and the card tags are right; the navigation leads to
   `cfm/`; `renderedMarkdownFiles()` returns no file of `docs/cfm/`; every example has its picture; the
   source names no legacy format.
6. A Chromium test of the page, in the same browser test file and on the same temporary folder: an
   example shows its Markdown beside its rendering, **Copy raw text** puts the exact source in the
   clipboard, **Download .md** saves it, and the example layout holds without sideways scrolling on a
   wide and on a narrow screen.
7. Screenshots: the top of the page, the differences from GFM, a text thread, a code passage, image
   frames, one example of each other module, the narrow layout, and the social picture at full size and
   at phone size. Checked for personal data.
8. A dispatch of the CI on the branch with `heavy=true` builds the site in the `gallery` job. Its
   `studio-site` artifact is opened and the four addresses checked. The job's duration is compared
   with the previous one: its limit is 15 minutes and is not raised.
9. `just package` passes and the VSIX holds no file of `docs/cfm/`.

Only the first CI run can prove the display on Ubuntu, with its fonts and its Chromium, and the time the
bundles and the examples add to `viewer-graph` and `gallery`.

Proved only after the release, on the published site: the build in `pages.yml`, the page at its public
address, the content type GitHub Pages gives to the `.md` file, and the card as X displays it.

## Questions

None. Answers 20 to 27 closed the eight questions of the previous version.
