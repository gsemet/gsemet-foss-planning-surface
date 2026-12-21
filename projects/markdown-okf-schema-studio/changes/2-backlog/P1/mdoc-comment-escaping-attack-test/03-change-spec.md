# Prove or fix the escaping of MyST comments in the fast HTML writer

## Goal

The owner asked (2026-12-19, from the read-only analysis of the closed PR #706) for a suspicion to
be settled: the fast MyST to HTML writer writes a MyST comment (a `% text` line) as `<!--` + text +
`-->` with no escaping, so a comment whose text holds `-->` could let markup out of the comment.

First an attack test, through the whole pipeline (writer, sanitizer, the page with its
Content-Security-Policy). If nothing gets out, the test stays as a regression test and the PR says
so. If something gets out, the writer is fixed so a comment's text can never close the comment, and
the change is reported as a security fix.

## What the code does today (read at `e4516b2a`)

- `src/core/render/fastMystToHtml.ts`, `serializeHastNode`, the `type === "comment"` branch (lines
  214-216): `parts.push("<!--", node.value ?? "", "-->")`. No escaping.
- Where a comment node comes from: `myst-parser` turns a `% text` line into a `comment` node whose
  value is the trimmed line text (`node_modules/myst-parser/dist/tokensToMyst.js`,
  `myst_line_comment`); `myst-to-html` maps it to a HAST comment (`schema.js`, `comment`). The
  Studio's own comment stages do not touch it: `src/core/render/commentMarkers.ts` converts HTML
  comments (`html` nodes) into chips and skips `comment` nodes; `src/core/render/mystTables.ts`
  drops `#comment` nodes of raw tables. So a `%` line is the one path to this branch.
- The stock writer that the fast writer replaces escapes comments:
  `node_modules/hast-util-to-html/lib/handle/comment.js` replaces `^>`, `^->`, `<!--`, `-->`,
  `--!>` and `<!-$` in the value with `<` and `>` written as character references. The fast
  writer's header promises the same output as the stock writer, and
  `test/core/render/fastMystToHtml.test.ts` ("the fast writer writes what the stock myst-to-html
  writer writes", `@tests_req SwRS-MDOKFSTUDIO-PREVIEW-002#S1`) checks it, but none of its
  documents holds a `%` comment.
- The first wall against raw HTML is in the renderer (`src/core/render/mystRawHtml.ts`, an
  allow-list of tags and attributes per tag; `src/core/render/disallowedHtml.ts`, the nine tags
  shown as text, SwRS-MDOKFSTUDIO-PREVIEW-012). Markup let out of a `%` comment never passes
  through that wall: it reaches the sanitizer (`src/core/security/html-sanitizer.ts`, parse5 +
  `ALLOWED_ELEMENTS` / `ALLOWED_ATTRIBUTES`, `data-okf-*` allowed on every element) directly.

Expected from reading (the test decides): parse5 ends the comment at the first `-->` and reads the
rest as markup. A script element and an event handler should still be removed by the sanitizer
(SwRS-MDOKFSTUDIO-TRUST-005, TRUST-009), but elements the renderer would have refused or shown as
text can reach the page (`textarea`, `button`, `input`, `form` parts, forged `data-okf-*` attributes
such as `data-okf-comment-end`), and a raw-text element (`<script>`, `<style>`, `<textarea>`,
`<xmp>`, `<plaintext>`) opened there swallows the text of the document after the comment. That is
"something gets through" in the sense of the request.

## What changes

### 1. The attack test first (always delivered)

A new test file `test/security/mystCommentEscape.test.ts` (run by `npm run test:security`, part of
`just check`). For each hostile `%` line below, placed between two paragraphs of a small document
and also in the middle of a document long enough to be cut in chunks
(`documentOf(sections(120))` of `test/core/render/incrementalCorpus.ts`), it renders the document
with `renderMyst` (`src/core/render/mystRenderer.ts`) and sanitizes it whole
(`rewriteSphinxHtml`) and in chunks (`rewriteSphinxHtmlChunks`,
`src/core/security/incrementalSanitize.ts`, with `sanitizeBothWays` / `assertSamePage` of
`test/core/security/incrementalSanitizeSupport.ts`).

Hostile comment texts (one case each):

| Case | `%` line |
| --- | --- |
| script | `% x --><script>alert(1)</script>` |
| event handler | `% x --><img src="pic.png" onerror="alert(1)" alt="a">` |
| iframe | `% x --><iframe src="https://evil.example"></iframe>` |
| javascript link | `% x --><a href="javascript:alert(1)">y</a>` |
| forged Studio attribute | `% x --><span hidden data-okf-comment-end="t1"></span>` |
| swallowing element | `% x --><textarea>` and `% x --><plaintext>` |
| other closers | `% x --!><b>y</b>`, `% ->`, `% >`, `% x <!-` and `% a <!-- b` |
| sentinel | `% okf-end-of-chunk` and `% okf-end-of-chunk--><div>` (the chunk sentinel of `src/core/security/fragmentDepth.ts`) |

What it asserts, for each case:

- the writer's HTML holds the whole comment text inside one comment: parsed with parse5, the
  comment's position holds exactly one `#comment` node and no element or text node comes from its
  text;
- after the sanitizer: no element, attribute or text from the comment text in the page; the
  paragraph after the comment is there, as text in a `p` element;
- the chunked page equals the whole page (SwRS-MDOKFSTUDIO-TRUST-022 S1), cold and warm cache;
- no `script` element, no `on*` attribute, no `javascript:` URL anywhere in the page.

A second check, in the page as the Studio shows it with its Content-Security-Policy: a new case in
`test/host-web/` (for example `test/host-web/commentEscapeInChromium.test.ts`, with `launchHost`,
`openHostPage`, `startStudio` and `shownFrame` of `test/host-web/hostPage.ts`), added to the
`test:breakout` list of `package.json` so the `visual` job runs it (`just ci-visual 1`; the job
runs on a PR because `test/host-web/`, `src/core/` and `package.json` are in
`scripts/visual-scope-paths.txt`). It loads the document holding the script, event handler, iframe
and swallowing cases, and asserts: no dialog opens and no page error is thrown, the frame's content
container holds no element from the comment texts, and the paragraph after each comment is shown.

The test is written and run against the writer as it is, before any fix, and its result is kept
(see "Evidence").

### 2. The fix, only when the test shows something gets out

`src/core/render/fastMystToHtml.ts`, the comment branch of `serializeHastNode`: escape the value
as the stock writer does (`hast-util-to-html`, `lib/handle/comment.js`): every match of
`/^>|^->|<!--|-->|--!>|<!-$/g` has its `<` and `>` written as the character references the stock
writer writes, so the fast writer's output stays byte-equal to the stock writer's. A small helper
in the same file, no new dependency. The branch gets `// @implements_req` markers for the
requirement chosen in Q1.

`test/core/render/fastMystToHtml.test.ts`: `DOCUMENTS` gains a document with `%` comments holding
`-->`, `--!>`, a leading `>` and `->` and a trailing `<!-`, so the stock comparison covers the
comment branch (it fails before the fix, passes after).

If the test shows nothing gets out, no change to `src/`: the tests stay as regression tests and the
PR says so in its body.

### 3. Requirements

- The request named "TRUST-104" and "LIFE-069": these are the former ids of
  SwRS-MDOKFSTUDIO-TRUST-022 ("A document sanitized in chunks gives the same page as whole") and
  SwRS-MDOKFSTUDIO-WORK-015 ("A render of the loaded document updates the page in place")
  (`requirements/id-mapping-2026-12.md`).
- TRUST-022: a row in S1 (or its attack corpus) for a hostile `%` comment, chunked equals whole;
  `@tests_req SwRS-MDOKFSTUDIO-TRUST-022#S1` on that case.
- WORK-015, checked: the writer fix changes no patch rule; no change expected. The PR says it was
  checked; if the chunk path refuses a delta because of the comment, that is a finding to report.
- The behaviour "a `%` comment's text never becomes markup, and the text after it stays" needs a
  home in a SwRS: see Q1. Whichever is chosen gets the new row or scenario, the
  `@implements_req` at the writer's comment branch (fix case) and `@tests_req` at each test that
  checks it.
- `just requirements-update` run, generated files committed, a dated entry in
  `requirements/tiers/log.md` naming the result (escape found and fixed, or none found).

### 4. Commit, changelog, PR

- Fix case: `fix(render): ...` per `.agents/guidelines/git-commit-message.guidelines.md`; a
  `## Unreleased` line in `CHANGELOG.md` that says it is a security fix (a MyST comment could let
  markup into the preview), with its references per "CHANGELOG line" of
  `.agents/guidelines/pull-request.guidelines.md`. The PR body says it is a security fix.
- No-escape case: `test(...)` commit only, no CHANGELOG line (not a `feat` or `fix`).
- `just security-scan` stays as it is and passes.
- No rendered syntax changes, so the writing skill `skills/writing-for-markdown-okf-schema-studio/`
  is not touched.

## Out of scope

- HTML comments (`<!-- ... -->`) of the document: they are `html` nodes, turned into chips by
  `commentMarkers.ts` or dropped; they do not reach the writer's comment branch.
- Any change to the sanitizer's allow-lists or to the Content-Security-Policy.
- The HTML export (`src/core/export/`): it is fed by the same writer and gains the fix with it; no
  export-specific test.
- The other points of the PR #706 analysis.

## Host and default matrix

None: the writer is the same code in the VS Code webview and in the web host; no setting changes
what it writes.

## Evidence

1. The new security test run on the unfixed writer, its output kept in the PR body (the failing
   cases, or "all pass"): this is the answer to "does anything get out".
2. Fix case: the same test passing at the PR head; `fastMystToHtml.test.ts` failing on the comment
   document before the fix and passing after (fast output equal to stock).
3. The Chromium case passing in the `visual` job of the PR (`just ci-visual 1` locally on
   Windows when Chromium is installed).
4. `just check`, `just security-scan` and `just requirements-lint` green; `just preflight` per the
   constitution.
5. The PR body lists the requirement ids added or changed with their source and test files.

## Decisions of the Chief of Staff (2026-12-21)

- Q0. Written from the request alone, as intended: the owner asked to note the point for the next
  batch and to run it tonight (2026-12-21); there is no behaviour choice to grill.
- Q1. A new row in S7 "Nothing active survives" of SwRS-MDOKFSTUDIO-PREVIEW-012: the escape bypasses
  the renderer's first wall, so the renderer's requirement states it. TRUST-009 keeps its scope.
- Q2. Yes: any markup out of a comment (an inert element, a forged `data-okf-*` attribute, swallowed
  text) is "something gets through": fix and report as a security fix.
