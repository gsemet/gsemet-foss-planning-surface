# Close the CSP bypass of injectContentSecurityPolicy (cyber HIGH)

## Goal

A Markdown document must not be able to remove or move the preview's Content Security Policy,
or put live markup into the page's head, through a `>` in an attribute value. This is the one
HIGH finding of the cyber-analysis scanner report: `c7a4533f`, CWE-79, confidence 100%, in
`2-backlog/P2/cyber-analysis/report.md`. The owner's rules for the fix
(`cyber-analysis/01-request.md`) are:

- no cost to performance, maintenance or complexity;
- nothing the user can notice;
- no new vulnerability;
- no behaviour change.

## The defect, reproduced

`injectContentSecurityPolicy` (`src/core/security/html-sanitizer.ts`, around line 591) puts the
policy into the head with string splicing, using two regular expressions:

- `HEAD_OPENING = /<head(?:\s[^>]*)?>/iu`
- `CSP_META = /<meta\s[^>]*?\bhttp-equiv\s*=\s*["']?content-security-policy["']?[^>]*>/giu`

Both treat the first `>` as the end of the tag. But `parse5.serialize`, which writes the
sanitized page in `rewriteSphinxHtml`, leaves `<` and `>` unescaped inside a double-quoted
attribute value. The sanitizer keeps `<head>` and `<meta>` (`ALLOWED_ELEMENTS`) and keeps
attributes such as `title`, `class`, `name` and `content` (`ALLOWED_ATTRIBUTES`). The renderer
emits a fragment with no head of its own, so raw HTML at the top of a document becomes the
page's head.

Both vectors were reproduced by the spec-writer on 2026-12-09. The test ran on the compiled
`rewriteSphinxHtml` followed by `injectContentSecurityPolicy`, at `main` 970f3d09:

1. **Vector 1.** The input is `<head title=">" class="><script>alert(1)</script>">` followed
   by a paragraph. The policy meta is spliced after `<head title=">`, and the browser then reads
   the meta as attributes of `<head>`. Result: **0** policy metas in the head and **1** live
   `<script>` element in the document.
2. **Vector 2.** The input is
   `<meta name="author" content="http-equiv=content-security-policy" title="><script src=x></script>">`.
   `CSP_META` deletes up to the `>` inside `title`, which leaves a raw `<script src=x></script>`
   in the head. The policy is still there, but its `script-src` allows the webview source, so a
   script element whose `src` is a webview resource is not blocked by it.

A plain page (`<p>plain</p>`) gets exactly one policy and no script. That is the behaviour to
keep.

## What changes

### `src/core/security/html-sanitizer.ts`: `injectContentSecurityPolicy`

Use the string splice only when it cannot be fooled. Otherwise take the tree path that already
exists, `injectContentSecurityPolicyInTree`, which parses the page with parse5 the way the
browser does.

The splice stays only when all three of these hold:

- everything before the head is the serializer's own prefix (`SERIALIZED_PREFIX`, as today);
- the head start tag is exactly `<head>`, with no attribute;
- the page holds no `http-equiv` text anywhere (a case-insensitive test).

When all three hold, the splice only inserts the policy meta right after `<head>`. It removes
nothing and needs no regular expression over tag contents.

- When the head has attributes, or the page contains `http-equiv`, the tree path does the work.
  It puts the policy as the first child of the head and drops any policy meta of the head, as
  it does today for a page without a head.
- `CSP_META` and `HEAD_CLOSING` are then unused. Remove them, along with the regex-based removal
  of a policy meta from the head text. `just check` runs the unused-export check, and it must
  stay clean.
- Rewrite the JSDoc above the function. It should say: the splice is used only for a bare
  `<head>` written by the serializer on a page with no `http-equiv`; any other page goes through
  the tree. The comment in the function body about the root element's attributes stays.
- Keep the `// @implements_req SwRS-MDOKFSTUDIO-TRUST-012` marker on the function.

**Why this keeps performance.** A preview page never has `http-equiv` unless the user wrote
those characters:

- the sanitizer drops the `http-equiv` attribute, because it is not in `ALLOWED_ATTRIBUTES`;
- the extension's injectors between the sanitizer and the policy add none. A grep of `src/`
  finds `http-equiv` only in the sanitizer and in the status page of `src/session/webview.ts`
  (line 75), which builds its own policy and does not call this function.

A normal page has a bare `<head>`, so it keeps the one-parse splice (the perf commit 7c738cca,
"single parse5 pass per page build"). The new cost is one linear text scan. Only a document
that puts attributes on a raw `<head>`, or contains the text `http-equiv`, pays the second
parse, which is today's fallback.

**Why this changes no behaviour.** On the pages the splice still takes, its output is
byte-for-byte what it is today: the policy first, the rest of the page untouched. On the pages
that move to the tree, the policy is the first child of the head and any head policy is
dropped, which is what SwRS-MDOKFSTUDIO-TRUST-012 already requires. The tree may serialize the
rest of the page differently (for example `>` in text becomes `&gt;`), but the browser builds
the same document from it.

### `src/session/webview.ts`

No change. `buildPreviewWebviewHtml` still calls `injectContentSecurityPolicy(withFrontmatter, csp)`
last.

### Requirements (`requirements/`)

Add a scenario to SwRS-MDOKFSTUDIO-TRUST-012
(`requirements/tiers/swrs/trust-security/SwRS-MDOKFSTUDIO-TRUST-012.md`):
`S6 (boundary): An attribute value cannot move or remove the policy`, with these rows:

| Input | Outcome |
| --- | --- |
| A head start tag whose attributes hold `>` and a script tag (vector 1) | One policy meta, the extension's, is the first child of the head; no script element of the document comes from the attribute |
| A meta in the head whose attributes hold the text `http-equiv=content-security-policy` and a `>` followed by a script tag (vector 2) | One policy meta, the extension's, is the first child of the head; no script element is left in the head |
| A page whose text mentions `http-equiv` | One policy meta, the extension's, is the first child of the head |

Further changes to the same file:

- In `### Verification notes`, change the `cspInjection.test.ts` line: the splice is used only
  for a bare `<head>` written by the serializer on a page with no `http-equiv`; every other page
  goes through the tree. List the new tests.
- In the frontmatter `scenarios:` list add `- id: S6` with `title: An attribute value cannot move or remove the policy` (one entry per heading, `project.guidelines.md`).
- Leave the `description` and the normative text unchanged: they already require the policy to
  be the first meta of the head in place of any policy of the document. This CR makes the code
  meet them.
- Run `just requirements-update` and commit its generated files.
- Add a dated entry to `requirements/tiers/log.md`: "Added scenario S6 to
  SwRS-MDOKFSTUDIO-TRUST-012 (cyber finding c7a4533f)".

### Tests

All new tests go into the existing files, and each one carries
`// @tests_req SwRS-MDOKFSTUDIO-TRUST-012#S6`.

`test/security/cspInjection.test.ts` gets four unit tests. Each one parses the output with
parse5, like the existing root-attribute test, and checks the document the browser builds:

- **Vector 1.** Input: the sanitizer's serialized output of vector 1,
  `<html><head title=">" class="><script>alert(1)</script>"></head><body><p>x</p></body></html>`.
  Checks:
  - the head's first element child is the policy meta, with the given policy;
  - the head has exactly one policy meta;
  - the document has no `script` element.
- **Vector 2.** Input: `<html><head>` followed by the vector 2 meta, then
  `</head><body><p>x</p></body></html>`. Checks:
  - one policy meta, the first child of the head;
  - no `script` element in the document.
- **Text mentioning `http-equiv`.** Input: `<html><head></head><body><p>about http-equiv</p></body></html>`.
  Checks: exactly one policy meta, the first child of the head.
- **Head attribute with no `>`.** Input: `<html><head class="a"><title>t</title></head>…`.
  Checks: one policy meta, the first child of the head; the title is kept.

The existing tests must pass unchanged. In particular:

- "the policy is spliced into the head and the rest of the page is left as written" proves the
  splice is still taken on a normal page: its `a --> b` text would come back as `a --&gt; b`
  from the tree.
- "a weaker policy meta in the head is dropped, in any case and quoting" now goes through the
  tree, and its assertions still hold.

`test/security/trustReq.pageBuild.requirements.test.ts` gets one test of the real path, written
like "the Mermaid and PlantUML scripts and the maths style carry the page nonce":

1. Write each vector as the first line of a Markdown file in a temporary folder.
2. Render it with `renderPreviewDocument`.
3. Build the page with `buildPreviewWebviewHtml`.
4. Parse the result with parse5.

Checks:

- the head's first element child is the one policy meta, and it starts with `default-src 'none'`;
- every `script` element of the page carries the page nonce, except the
  `type="application/json"` runtime context.

A second end-to-end test builds a page with `buildPreviewWebviewHtml` containing maths and a diagram,
once with and once without an `http-equiv` text mention, and asserts that both parse to the same document
apart from that text (proof that the tree path changes nothing the browser builds).

This test proves the shipped pipeline (renderer, sanitizer, injectors, policy) end to end, not a
hand-made page.

### CHANGELOG

Add the `## Unreleased` line of the fix to `CHANGELOG.md`, with its `(CR-…, PR #…)` references, as
`pull-request.guidelines.md` ("CHANGELOG line") and `release-process.guidelines.md` step 2 require.

### Writing skill, settings, UI

No change. No rendered syntax, setting, message or card changes. `skills/writing-for-markdown-okf-schema-studio/`
is not touched.

## Decisions (from `02-answers.md` and the umbrella `cyber-analysis/02-answers.md`)

- cyber-fix-Q1: this CR fixes the HIGH finding only. The MEDIUM and LOW findings are other CRs
  and are not touched here.
- cyber-fix-Q2: the HIGH finding is its own CR. The other XSS, CSP and file-access findings of
  group (1) are the first MEDIUM CR.
- cyber-fix-Q3: a fix that needs a compromise goes to its own CR, with the reason. This fix
  needs none: the splice stays for every normal page, the tree path already exists, no
  user-visible change, and the code gets smaller (two regular expressions go).
- The expected behaviour is "no behaviour change, no bypass". There is no behaviour question
  open.
- cyber-high-Q1: the destination is the running batch batch-13, at once, on the user's word
  (2026-12-09).
- Spec critic: yes (a security fix of a shared sanitizer).

## Out of scope

- The 25 MEDIUM and 27 LOW findings of the report. This includes `426006b6` (the `javascript:`
  bypass in `guardAttributes` of the export) and `5a10dd1d` (the `replace` dollar pattern in
  `setPreviewStatus`). They have their own CRs.
- The other string splices that run between the sanitizer and the policy, on `</head>` and
  `</body>`: `injectAccessibilityStyles` (`src/session/webview.ts:99`) and the helper of
  `src/session/webviewScripts.ts:11`. They are not part of finding `c7a4533f`, and `injectPreviewThemeControl`; they are in `cyber-medium-1`.
- `src/core/export/htmlExport.ts` and the status page of `src/session/webview.ts`. They build
  their own head and do not call `injectContentSecurityPolicy`.
- Release notes: the release CR writes them, by `release-process.guidelines.md`. The CHANGELOG line is in scope (see "CHANGELOG" above).

## Evidence

- The four new unit tests and the end-to-end test above. They fail on `main` 970f3d09, before
  the fix: vector 1 gives 0 policy metas and 1 script, and vector 2 leaves 1 script in the head.
  They pass after the fix. The Inspector or Verifier reruns the new tests at the parent commit
  to show they fail there.
- The existing `test/security/cspInjection.test.ts`, `test/security/html-policy.test.ts`,
  `test/security/trustReq.requirements.test.ts` and
  `test/security/trustReq.pageBuild.requirements.test.ts` pass unchanged.
- Performance: the existing splice test above shows a normal page keeps the one-parse path. In
  CI, the `perf` job (`just ci-perf enforce`, on the push to `main`) holds the KPI maximums.
  Before the merge, the performance evidence is a heavy run on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`) or `just perf-kpi` locally; `just preflight` on Windows runs only the static and security stages.
- `just check` passes: types, unused exports (with `CSP_META` and `HEAD_CLOSING` gone), markers
  and unit and security tests. `just requirements-lint` and the CI okfreq check
  (`okfreq validate --check-links --project-root .` plus coverage) pass.
- `just preflight` passes (the completion gate). On Windows it runs the static and security
  stages; CI runs the rest.
- Commit: `fix(render): keep the preview policy first when an attribute holds ">"`.

## Decided by the Chief of Staff (2026-12-09)

- Sibling splices (`injectAccessibilityStyles`, the helper of `webviewScripts.ts`,
  `injectPreviewThemeControl` at `src/session/webview.ts:105-112`) are not fixed here. They are in the
  scope of `cyber-medium-1-file-access-and-url-bypas` (P1).
- The leftover risk (the policy's `script-src` allows the webview source) is recorded in the
  `cyber-analysis` umbrella and in `cyber-medium-1`.
- Cost of the second parse (critic point 1): accepted. Only a document that puts attributes on a raw
  `<head>` or contains the text `http-equiv` pays it; a normal page keeps the single parse. The Driver
  measures the cost on a large page and writes the figure in the PR; if it is more than a few percent of the
  page build on such a page, it stops and reports instead of merging.
