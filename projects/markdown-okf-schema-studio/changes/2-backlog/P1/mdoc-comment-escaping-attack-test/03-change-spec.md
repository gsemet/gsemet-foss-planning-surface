# Prove or fix the escaping of MyST comments in the fast HTML writer

## Goal

The owner asked (2026-12-19, from the read-only analysis of the closed PR #706) for a suspicion to
be settled: the fast MyST to HTML writer writes a MyST comment (a `% text` line) as `<!--` + text +
`-->` with no escaping, so a comment whose text holds `-->` could let markup out of the comment.

First an attack test, through the whole pipeline (writer, sanitizer, the page with its
Content-Security-Policy). If nothing gets out, the test stays as a regression test and the PR says
so. If something gets out, the writer is fixed so a comment's text can never close the comment, and
the change is reported as a security fix.

"Something gets out" means any markup coming from the comment's text: an element, an attribute or
a text node outside the comment, at any wall, even when the sanitizer then removes everything
active, and also text of the document swallowed after the comment.

## What the code does today (read at `e4516b2a`)

- `src/core/render/fastMystToHtml.ts`, `serializeHastNode`, the `type === "comment"` branch (lines
  214-216): `parts.push("<!--", node.value ?? "", "-->")`. No escaping. Run at `e4516b2a`,
  `% x --><b>y</b>` gives `<!--x --><b>y</b>-->`: the writer escape is real, so the fix of
  section 2 is expected to be needed.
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
  shown as text). Markup let out of a `%` comment never passes through that wall: it reaches the
  sanitizer (`src/core/security/html-sanitizer.ts`, parse5 + `ALLOWED_ELEMENTS` /
  `ALLOWED_ATTRIBUTES`, `data-okf-*` allowed on every element) directly. A script element and an
  event handler should still be removed by the sanitizer (SwRS-MDOKFSTUDIO-TRUST-005, TRUST-009),
  but elements the renderer would have refused can reach the page (`textarea`, `button`, `input`,
  forged `data-okf-*` attributes such as `data-okf-comment-end`), and a raw-text element
  (`<script>`, `<style>`, `<textarea>`, `<xmp>`, `<plaintext>`) opened there swallows the text of
  the document after the comment.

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

What it asserts, for each case, wall by wall:

- writer: the writer's HTML holds the whole comment text inside one comment: parsed with parse5,
  the comment's position holds exactly one `#comment` node and no element or text node comes from
  its text;
- after the sanitizer: no element, attribute or text from the comment text in the page; the
  paragraph after the comment is there, as text in a `p` element; no `script` element, no `on*`
  attribute, no `javascript:` URL anywhere in the page;
- chunked versus whole: the chunked page equals the whole page (SwRS-MDOKFSTUDIO-TRUST-022 S1),
  cold and warm cache. A case where the chunk path gives no chunked page and sends the document to
  the whole-page sanitizer is the TRUST-022 S3 fallback, not an escape: the test accepts it and
  records it.

In the page, with its Content-Security-Policy, two Chromium cases load the document holding the
script, event handler, iframe and swallowing cases:

- the web host: a new `test/host-web/commentEscapeInChromium.test.ts`, with `launchHost`,
  `openHostPage`, `startStudio` and `shownFrame` of `test/host-web/hostPage.ts`;
- the VS Code webview page: a new `test/page/commentEscapeInChromium.test.ts`, with `buildPage`
  and `openPage` of `test/page/chromiumPage.ts`, whose page is built by `buildPreviewWebviewHtml`
  and carries the webview's policy (`createContentSecurityPolicy`, `src/core/security/csp.ts`); the
  test asserts that the page's `Content-Security-Policy` meta is the one
  `createContentSecurityPolicy` gives.

Each asserts: no dialog opens and no page error is thrown, the content container holds no element
from the comment texts, and the paragraph after each comment is shown. Both files are added to
the `test:breakout` list of `package.json`, so the `visual` job runs them (it runs on a PR because
`test/host-web/`, `test/page/`, `src/core/` and `package.json` are in
`scripts/visual-scope-paths.txt`).

The tests are written and run against the writer as it is, before any fix, and the result is kept
(see "Evidence").

### 2. The fix

Expected needed (the writer escape is real at `e4516b2a`); the result of the test of section 1
decides.

`src/core/render/fastMystToHtml.ts`, the comment branch of `serializeHastNode`: escape the value
as the stock writer does (`hast-util-to-html`, `lib/handle/comment.js`): every match of
`/^>|^->|<!--|-->|--!>|<!-$/g` has its `<` and `>` written as the character references the stock
writer writes, so the fast writer's output stays byte-equal to the stock writer's. A small helper
in the same file, no new dependency. The branch gets `// @implements_req` for the new
PREVIEW-012 scenario (section 3).

`test/core/render/fastMystToHtml.test.ts`: `DOCUMENTS` gains a document with `%` comments holding
`-->`, `--!>`, a leading `>` and `->` and a trailing `<!-`, so the stock comparison covers the
comment branch (it fails before the fix, passes after).

If the test shows nothing gets out, no change to `src/`: the tests stay as regression tests and the
PR says so in its body.

A case still failing after the writer fix (for example the sentinel `% okf-end-of-chunk` on the
chunk path) is reported as a finding in the PR body and in the CR, and is not fixed in this CR.

### 3. Requirements

- A new scenario in SwRS-MDOKFSTUDIO-PREVIEW-012 (`requirements/tiers/swrs/preview/`), its own,
  not a row under S7: GIVEN a `%` comment whose text closes the comment and holds markup (script,
  event handler, iframe, a swallowing element), WHEN the document is rendered, THEN the comment
  text is absent from the page and the text after the comment is shown. The scenario is declared
  in the frontmatter `scenarios:` list; `@implements_req` at the writer's comment branch,
  `@tests_req SwRS-MDOKFSTUDIO-PREVIEW-012#S<n>` at each test of section 1 that checks it; the
  verification notes name the new test files.
- SwRS-MDOKFSTUDIO-TRUST-022 (formerly TRUST-104): `@tests_req SwRS-MDOKFSTUDIO-TRUST-022#S1` on
  the chunked-versus-whole case of the hostile comments.
- SwRS-MDOKFSTUDIO-WORK-015 (formerly LIFE-069), checked: the writer fix changes no patch rule; no
  change expected. The PR says it was checked.
- `just requirements-update` run, generated files committed, a dated entry in
  `requirements/tiers/log.md` naming the result (escape found and fixed, or none found).
- Overlap: the CR `gfm-gaps-leftovers` (`changes/2-backlog/P1/gfm-gaps-leftovers`) also edits
  SwRS-MDOKFSTUDIO-PREVIEW-012 (S7 and its verification notes). The second of the two to land
  rebases its PREVIEW-012 edit onto the first and re-runs `just requirements-update`.

### 4. Commit, changelog, PR

- Fix case: `fix(render): ...` per `.agents/guidelines/git-commit-message.guidelines.md`; a
  `## Unreleased` line in `CHANGELOG.md` that says it is a security fix (a MyST comment could let
  markup into the preview), with its references per "CHANGELOG line" of
  `.agents/guidelines/pull-request.guidelines.md`. The PR body says it is a security fix.
- No-escape case: a `test: ...` commit, without a scope (scopes are for `fix` and `feat` only); no
  CHANGELOG line (not a `feat` or `fix`).
- `just security-scan` stays as it is and passes.
- No rendered syntax changes, so the writing skill `skills/writing-for-markdown-okf-schema-studio/`
  is not touched.

## Out of scope

- HTML comments (`<!-- ... -->`) of the document: they are `html` nodes, turned into chips by
  `commentMarkers.ts` or dropped; they do not reach the writer's comment branch.
- Any change to the sanitizer's allow-lists or to the Content-Security-Policy.
- A fix for a case that still fails after the writer fix (reported as a finding, section 2).
- The HTML export (`src/core/export/`): it is fed by the same writer and gains the fix with it; no
  export-specific test.
- The other points of the PR #706 analysis.

## Host and default matrix

| Host | Page and policy | Test |
| --- | --- | --- |
| VS Code webview | `buildPreviewWebviewHtml`, `createContentSecurityPolicy` | `test/page/commentEscapeInChromium.test.ts` |
| Web host | `createStudio` frame, its own policy | `test/host-web/commentEscapeInChromium.test.ts` |

The writer and the sanitizer are the same code in both; no setting changes what they write.

## Evidence

1. The section 1 tests run on the unfixed writer, their result in the PR body: per case, the wall
   where it fails (writer, after the sanitizer, in the page) or "passes"; a case with no chunked
   page is named as the TRUST-022 S3 fallback, not an escape. This is the answer to "does anything
   get out".
2. Fix case: the same tests passing at the PR head; `fastMystToHtml.test.ts` failing on the comment
   document before the fix and passing after (fast output equal to stock). Any case still failing
   is listed as a finding.
3. The two Chromium cases: the proof is the PR's `visual` job, green; locally they run with
   `npm run test:breakout`.
4. `just check`, `just security-scan` and `just requirements-lint` green; `just preflight` per the
   constitution.
5. The PR body lists the requirement ids added or changed (the new PREVIEW-012 scenario, TRUST-022
   S1) with their source and test files.
