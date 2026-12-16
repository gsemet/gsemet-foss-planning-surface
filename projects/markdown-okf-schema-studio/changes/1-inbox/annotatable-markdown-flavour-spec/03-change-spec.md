# Collaborative Flavored Markdown (CFM): official specification

## Goal

Someone who writes a Markdown tool, or an agent that writes Markdown, can read one page that says
exactly how the Studio's Markdown is written: comment threads first, then everything else the Studio
adds to GFM. The page teaches by example, each example stands beside what the Studio displays, and
the tests prove that the Studio still renders it. The flavour has its own name, **Collaborative
Flavored Markdown (CFM)**, and its own version, **0.1**. The page is easy to share on X.

The change describes the format the Studio reads and writes today. It changes neither the format nor
the Studio.

## Facts this relies on

Read in the repository on 2026-12-16 (`main` at `06ceb671`). Other changes of batch 15 touch the same
requirements and comment code: the coder checks names and wording again at the head.

| Fact | Where |
| --- | --- |
| The site is built by `npm run site` (`test/site/buildSite.ts`), which deletes `out/site` and rebuilds all of it. A page stays online only if each build makes it again. | `main()` |
| Every `docs/**/*.md` becomes a site page, except clip sources and performance reports. | `renderedMarkdownFiles()` |
| A site page is rendered without the Studio's page script: it shows no highlight, no open thread, no frame and no drawn diagram. | `renderMarkdownBody()` |
| Social cards (Open Graph and Twitter tags, a 1200 x 630 picture drawn in Chromium) exist for the site's other pages. | `test/site/socialCard.ts`, `siteHead.ts` |
| The whole Studio runs in a plain Chromium page, without VS Code, over the web host. | `src/host-web/`, `test/host-web/studioInChromium.test.ts` |
| `npm run site` compiles but does not build the page bundles this needs (`npm run bundle`, `npm run bundle:web-host`). | `package.json` |
| The site is published at a release tag only. A pull request never builds it: the `gallery` job runs only on a dispatch with `heavy=true`. | `pages.yml`, `ci.yml` |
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
| 7, 12, 16 | One page, five modules, one change; a tool may claim one module | 1, 2 |
| 8 | Twin addresses, HTML and `.md`, announced by the page, with two buttons | 3 |
| 9 | Every example is run by the tests; no list of tolerated deviations | 5 |
| 10 | The Markdown beside what the Studio really displays, made when the site is built | 4 |
| 11 | The legacy comment formats are not mentioned | 2 |
| 13 | The format alone; nothing on how a reading tool must behave | 2 |
| 14 | The text is under CC BY 4.0; the repository stays MIT | 1 |
| 15 | `/cfm/` shows the latest version, `/cfm/0.1/` stays online for good | 3 |
| 17, 18 | Social card: picture, title and description | 6 |
| 19 | Grilled enough; next batch; a spec critic reads this | none |

Where the answers leave a point open, the text below follows the recommendation of a question at the
end and names it, such as (question 2).

## 1. The specification text

**One Markdown source per version**, committed: `docs/cfm/0.1/index.md`. The files its examples use
(pictures, diagram files, a chart's data) sit in `docs/cfm/0.1/files/`. The schema of the Properties
example sits in `docs/cfm/0.1/_schema/`, beside `index.md`: the Studio looks for `_schema` from the
document's folder up to the workspace root, never down into a subfolder such as `files/` (FM-006).
The page, its `.md` twin, the renderings and the tests all read that source; there is no second copy.

The page opens with, in this order:

1. The name, "Version 0.1, draft", and one sentence saying that the format may still change before
   1.0 and that this version is not the Studio's version.
2. A commented sentence and its rendering, so that the idea is understood before any rule.
3. What CFM is: GFM, plus five modules. A link to the GFM specification for the base.
4. How to claim support: "CFM 0.1", or one module, such as "CFM 0.1, Annotations module".
5. How to read the examples, and a table of contents.

It ends with the licence notice: CC BY 4.0, with the link to its text and how to credit
(question 8). The full licence text is committed as `docs/cfm/LICENSE`. The notice covers the
specification's text, examples and pictures; the repository's `LICENSE` does not change.

Writing rules for the text:

- Plain English, short sentences; each rule is followed by an example.
- Examples are numbered through the page ("Example 12") and each has its own link.
- No personal data in the text, examples or pictures: first names only, invented (Ada, Bob), no
  e-mail address, no user name, no path of a machine.
- The text stands alone: it names no source file, test or requirement of the repository.

## 2. The five modules

The facts below are the content to write. The requirements named are where the coder checks each
rule; they are not cited on the page.

### Annotations (defined in full)

| Subject | What the page defines |
| --- | --- |
| Plain comment | An HTML comment that is not one of the thread forms below. `<!-- TODO: text -->` is a to-do, in any case, colon optional; so is the word `TODO` in a sentence (REVIEW-024, 025). |
| Markers | `<!-- COMMENT:<id>:start -->` and `<!-- COMMENT:<id>:end -->` around the commented passage, each exactly once, in that order (REVIEW-045, 047). |
| Identifier | 1 to 64 letters, digits, `_` or `-`, for a thread and for a message. One thread block per identifier. |
| Thread block | An HTML comment of its own at the top level of the document, not in a list, a quote or a paragraph. First line `<!-- COMMENT:<id>:thread`, last line `-->`. |
| Resolution | The word `resolved` after `thread` on the first line. Without it, the thread is open. |
| Message | `<comment id="..." name="..." date="...">`, the text on the lines below, `</comment>`. The three attributes are required, once each, and no other is allowed. At most 200 messages, each of at most 10 000 UTF-16 code units, counted once the escapes are undone. |
| Author and date | `name` is free text. `date` is an ISO 8601 date and time in UTC, such as `2026-12-03T13:00:00.000Z`. |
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
| Frames of an SVG written in the document | The same with `picture="svg"` and no `src`; the units are those of the `viewBox` |
| A whole diagram | Markers around the diagram, no target |

The `<target>` comes before the first message, at most once. "Internal or external images" of the
request is read as an SVG written in the document or an image file beside it (question 1).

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

Two sentences say what 0.1 does not define: a target on an element of a diagram, and how a tool finds
a passage again once the code above it has changed. A stored position is the one at the time of
writing.

The first sentence is true at `06ceb671`. The backlog item `comments-on-an-element-of-a-diagram` will
add `<target kind="diagram">`, and no example would fail. The coder reads the sentence again at the
head: if that item is merged first, the sentence is not written, and the coder asks the Chief of Staff
what 0.1 says instead, since answer 3 was given before that target existed.

Invalid forms are shown too, a few, each with the rule it breaks (a marker missing, a message
without a date, a target after a message). The page says "this is not a valid thread" and stops
there: what a tool then displays is the Studio's behaviour, not the format (answer 13). For the same
reason the Studio's cap of 1000 threads per document and its placement limits are left out.

### Interactive elements (defined in full)

- **Radio list:** two or more consecutive items of one list, each starting with `( )` or `(x)` and a
  space, bulleted or numbered; at most one `(x)` (MDEXT-005, 006).
- **Checkbox outside a list:** `[ ]` or `[x]` in a paragraph or a table cell; where it stays text (a
  heading, code, an escaped bracket, a link) (MDEXT-002, 003).
- **Colour span:** `<span style="color: ...">`, and the background; the colour forms accepted, and
  that a span with any other form has no colour (MDEXT-004).

### Directives (supported list, from MyST)

One example each, the deviations, a link to the MyST documentation: admonitions and their fold,
version notes, cards, grids, tabs, figures, code with a caption or line numbers, `list-table` and
`csv-table`, math, labels and `{ref}`, `{kbd}`, definition lists, the table of contents marker. The
Studio's own context tags are defined in full here (MYST-005) (question 4).

### Diagrams (supported list)

One example each, the deviations, a link to each project: Mermaid, PlantUML, Vega-Lite, Vega,
Excalidraw, draw.io. Then the ways to write one, common to all: a fence, a directive with a body, a
directive with a file, an image link alone in its paragraph; and the shared options (`:alt:`,
`:width:`, `:align:`, `:caption:`, `:label:`, and `:page:` for draw.io). The `svg` fence and the raw
`<svg>` block are here too (question 4).

### Properties (supported list, from OKF)

Front matter as a YAML mapping at the top of the file; how a document's type names its schema and
where the schema is found (FM-006); the field links declared by `x-okf-link` (FM-012); a field shown
in the text with `` `= this.field` `` (question 4). Links to OKF and OKF-Schema. One example without
a schema, one with.

The example with a schema finds it in `_schema/` beside `index.md` (section 1). That folder applies to
every example of the page, so an example without a schema declares no `type`: with a type that has no
file there, the Studio shows "No schema found for type ..." (FM-006 S5).

The lists of the last three modules are taken from "What renders" in
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` and from the requirements, at the head. The
legacy comment formats appear nowhere (answer 11). The writing skill does not change: no rendered
syntax does.

## 3. The pages and their addresses

```mermaid
flowchart LR
  S["docs/cfm/0.1/index.md<br/>one source"] --> H["HTML page"]
  S --> M[".md twin"]
  S --> T["Tests: every example"]
  S --> R["Renderings made by the Studio"]
  R --> H
```

| Address, under the site's root | Content |
| --- | --- |
| `cfm/` | The latest version, HTML |
| `cfm/index.md` | Its Markdown text (question 3) |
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

- The rendering is made during the site build by the real Studio page, opened in Chromium on the
  example through the web host, then captured as a picture (question 2). Nothing is redrawn by hand
  or imitated with the site's own styles.
- The Cream theme, as everything on the site. The picture's alternative text is the sentence.
- A thread example is captured with its thread open, its highlight visible; a frames example with its
  frames drawn and its thread open.
- The capture waits for the page to report that it is ready and that its diagrams are drawn, never
  for a delay.
- An example the Studio cannot display, or a Chromium that does not start, stops the build with the
  example's number, as a missing social card does today. No page is published with a hole.
- The pictures are not committed: each build makes them again.

The build needs the page bundles. The recipes that build the site (`site-assemble`, `ci-gallery`)
therefore make them first, in the `justfile`, with no new step in a workflow file.

| Where the site is built | What is there | What is absent |
| --- | --- | --- |
| A developer's machine, `just site-assemble` | Chromium (from `just dev`); Windows, macOS or Linux | Reports of a heavy run, unless downloaded |
| CI job `gallery`, `just ci-gallery` | Ubuntu, Chromium, plantuml, graphviz, the reports | A VS Code window |
| `pages.yml`, reports reused | Ubuntu, `npm ci`, Chromium, the reports | Java PlantUML, graphviz, a display |
| `pages.yml`, fallback | The same, with plantuml, graphviz and `xvfb-run` | Nothing the build needs |

The renderings must work in all four: they use the Studio's built-in PlantUML engine, which needs no
Java, and a headless Chromium. The examples use no network.

## 5. Every example is run by the tests

A new test, `test/core/render/cfmSpecExamples.test.ts`, reads the committed
`docs/cfm/0.1/index.md` at the head under test, takes every numbered example from it and renders it
with the Studio's own pipeline (`renderPreviewDocument`), as a document of the folder `docs/cfm/0.1/`,
with the files of `files/` and the schema of `_schema/`.

Beside it, `test/core/render/cfm-spec-examples/0.1.json` holds the expected result of each example,
by number, written by hand from the rule and not copied from the output:

- for a thread: what is read back (identifier, resolved or not, authors, dates, texts, target), that
  it is anchored, and that no marker shows in the page;
- for an invalid thread: that it is not accepted;
- for the others: the elements, their nesting and their text.

The test fails, naming the example, when:

- an example gives another result than expected;
- an example has no expected result, or an expected result has no example;
- a module has no example;
- an example gives a warning or an unresolved directive that is not its subject.

There is no list of tolerated deviations. The failure message gives the two ways out: fix the code,
or change the specification and its version in the same pull request.

The tests do not see a change that breaks no example, such as a new kind of target or a new
directive. `AGENTS.md` therefore gets one line, in its list of guidelines, for **any** change to the
comment format or to a rendered syntax, whether or not an example fails: read the specification again,
what it says is not defined included, and correct in the same pull request what is no longer true. The
rule on versions (question 5) is written in `CONTRIBUTING.md`.

If CR-623 (the GFM examples as evidence) is merged first, its comparison helpers are reused. This
change does not wait for it.

**Requirements.** New SwRS under the `delivery` scope, with ids from `okfreq new`, one for each of:
the specification's examples give the stated results; the pages, their twins and their versions; the
rendering beside each example; the social card. They derive from a new StRS, "A tool author learns
the Studio's Markdown from its specification" (question 7). The example test also carries
`@tests_req` for the existing format requirements it proves. `just requirements-update` and a dated
entry in `requirements/tiers/log.md`.

An existing one changes: SwRS-MDOKFSTUDIO-DELIV-013 names the eight links of the site header, in
order, in its description, its normative text and S1, and says "eight links" in S2. It goes to the nine
links of section 3. With it go the two tests that assert the eight: `test/site/siteTheme.test.ts` (the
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
- How a reading tool must behave: finding a passage again, orphaned threads, what is displayed.
- A target on an element of a diagram.
- The legacy comment formats, even to say that they exist.
- Repeating the GFM, MyST, Mermaid, PlantUML, Vega, Excalidraw, draw.io or OKF documentation.
- Serving Markdown at the HTML address by content negotiation: GitHub Pages cannot.
- A check of npm, trademarks or domains for the name; a domain of its own; the post on X.
- Publishing: the page goes online at the next release after the merge, by the release procedure.

## Evidence

In the pull request:

1. `just preflight` passes. On Windows it does not build the site, so `just site-assemble` is also
   run and its result given.
2. The example test passes, and is shown to fail, with its message, in three cases tried and undone:
   an expected result changed, an example added without its result, a rendering rule broken in the
   code.
3. Tests on the built pages, in `test/site/`: the four addresses exist; both `.md` files equal the
   source byte for byte; the alternate link and the card tags are right; the navigation leads to
   `cfm/`; no page is made under `docs/cfm/`; every example has its picture; the source names no
   legacy format.
4. A Chromium test of the page, added to the site's browser tests (`test:viewer-graph`): **Copy raw
   text** puts the exact source in the clipboard, **Download .md** saves it, and the example layout
   holds without sideways scrolling on a wide and on a narrow screen.
5. Screenshots: the top of the page, a text thread, a code passage, image frames, one example of each
   other module, the narrow layout, and the social picture at full size and at phone size. Checked
   for personal data.
6. A dispatch of the CI on the branch with `heavy=true` builds the site in the `gallery` job. Its
   `studio-site` artifact is opened and the four addresses checked. The job's duration is compared
   with the previous one: its limit is 15 minutes and is not raised.
7. `just package` passes and the VSIX holds no file of `docs/cfm/`.

Proved only after the release, on the published site: the page at its public address, the content
type GitHub Pages gives to the `.md` file, and the card as X displays it.

## Questions for the Chief of Staff

The text above follows each recommendation. Another answer changes only the section named.

1. **External images (section 2).** The request asks for comments on "internal or external images".
   The Studio displays no image from the web, so no example of one can be rendered. Does "external"
   mean an image file beside the document? *Recommended: yes. 0.1 covers image files and SVG written
   in the document, and says that a thread on an image from the web is not defined yet.*
2. **Form of the rendering (section 4).** A picture of the real Studio page, or live content the
   reader can select and press? *Recommended: a picture. It is exactly what the Studio displays, and
   the page stays light; the text is in the Markdown beside it.*
3. **Address of the Markdown (section 3).** `/cfm/index.md` and `/cfm/0.1/index.md`, or `/cfm.md` and
   `/cfm/0.1.md`? It is kept for good. *Recommended: `index.md` in the same folder, so that the
   links to the example files work in both.*
4. **Additions no answer names (section 2).** Are these places right: context tags and the table of
   contents marker in Directives, the `svg` fence in Diagrams, `` `= this.field` `` in Properties?
   And the old bold alerts (`> **Note**` alone on its line), which the Studio still renders?
   *Recommended: yes for the places; leave the bold alerts out, as a legacy form, like the legacy
   comments.*
5. **When the version changes (section 5).** Does a wording fix need a new version? *Recommended: no.
   A new version when a rule or the result of an example changes; a typo or a clearer sentence is
   corrected in place, also in `/cfm/0.1/`.*
6. **Old versions once a later one exists (sections 3 to 5).** If 0.2 changes a rule, the Studio can
   no longer render some examples of 0.1, yet 0.1 stays online and no deviation is tolerated.
   *Recommended: the tests and the renderings then follow the latest version only, and the change
   that brings 0.2 commits the pictures of 0.1 as they were. Nothing to build now.*
7. **A new use case requirement (section 5).** A new StRS needs the owner's approval. The other way
   is to attach the new SwRS to StRS-MDOKFSTUDIO-DELIV-003, "A reviewer reads the published site and
   its requirements". *Recommended: the new StRS; a tool author is not that reviewer.*
8. **Credit line of the licence (section 1).** CC BY 4.0 asks whom to credit. *Recommended: "the
   Markdown OKF-Schema Studio project", with the page's address, and no person's name.*
