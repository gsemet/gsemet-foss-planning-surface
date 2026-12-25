# An exported HTML file makes no remote request

Short name: `export-remote`. Base: `origin/main`, read at `ab2b3c5a`. Destination: batch-16.

## Goal

Someone who opens a file made by **Export to HTML** contacts no server by opening it, whatever the document holds. Today a chart can make the file call a remote server, which then learns the address of the reader and the time of each opening. No script runs.

After this change, the file carries its own Content Security Policy, and the export removes the remote references that CSS and SVG images can hold. The page looks the same, and the links the reader clicks still work. The sentence of `SECURITY.md` ("An HTML export embeds the local images and leaves the others out") becomes true as written.

## Today

The exported document has no policy (`buildHtmlExport`, `src/core/export/htmlExport.ts`). The last guard (`guardAttributes`, `src/core/export/exportContent.ts`) looks only for script URLs and addresses of the editor.

Measured on 2026-12-25 in Chromium 159 on Windows. Each chart was drawn by `mountChart`, copied by `takeExportSnapshot`, built by `buildHtmlExport`, then opened with a local HTTP server counting the requests:

| Value in the chart | Request today | With the policy below added |
| --- | --- | --- |
| `cursor` signal (Vega) or param (Vega-Lite): `url(<server>/c.png), auto` | yes | none |
| `fill`: `url(<server>/f.svg)` | yes | none |
| `fill` (Vega) or mark `color` (Vega-Lite): `url(<server>/f.svg#a) red` | yes | none |
| `fill`: `u\72l(<server>/f.svg#a)`, a CSS escape | yes | none |
| `fill`: `url(<server>/f.svg#a)` | no: `localizeChartReferences` turns it into `url(#a)` | none |

So the request's `cursor` chart is one case among several: a mark's colour does the same.

## What changes

### 1. The file carries its own policy

`buildHtmlExport` writes one `<meta http-equiv="Content-Security-Policy">` in the head, right after `<meta charset>` and before every `<style>`. It is on every exported file:

```text
default-src 'none'; img-src data:; style-src 'unsafe-inline'; font-src data:; base-uri 'none'; form-action 'none'
```

- `data:` covers the embedded images and the math fonts.
- `'unsafe-inline'` applies to styles only. The file holds `<style>` elements, and its charts hold `style` attributes, which a nonce cannot allow. A remote `url()` in a style is still blocked, by `img-src` and `font-src`.
- No script is allowed: `default-src 'none'` covers scripts, and the export holds none.
- `base-uri` and `form-action` are written because `default-src` does not cover them.

The policy is built in `src/core/security/csp.ts`, beside the other two, which do not change.

Checked with this exact policy added by hand: a chart gradient and a formula with its embedded fonts give the same screenshot as without it, with no violation in the console.

### 2. The last guard removes remote references

`guardAttributes` also drops, whole, as it does for a script URL:

- a `style` attribute, on any element, that holds a remote `url(`;
- an SVG presentation attribute that holds one: `fill`, `stroke`, `clip-path`, `mask`, `filter`, `marker-start`, `marker-mid`, `marker-end` and `cursor`;
- a remote `href` or `xlink:href` on an SVG `image` or `use`. parse5 names `xlink:href` `href`, with a prefix.

A reference is **kept** when it is `#id` or a `data:` URI. Every other address counts as remote here, `//host/…` and relative paths included: the file is alone, so nothing beside it can be meant.

The value is read as a browser reads it: letter case, spaces, quotes, CSS escapes and comments do not hide a `url(`. The other CSS ways to name an address, such as `image-set("https://…" 1x)` and `src("https://…")`, count as a `url(`. One remote reference among several is enough to drop the attribute.

What must not change:

- `url(#id)`: the gradients and the clipping of a chart still draw.
- The `href` of an `a` element: `http`, `https`, `mailto` and in-page links stay as today, an SVG `a` included.
- Text that only mentions an address: `aria-label`, `title`, `alt` and the text of the page.

### 3. The sanitizer of the preview does the same

This is defence in depth: no document reaches it today, because the renderer rebuilds raw HTML and SVG from allow-lists first. In `rewriteNode` (`src/core/security/html-sanitizer.ts`), on an SVG element:

- `fill`, `stroke`, `clip-path` and `mask` lose a remote `url(`, by the rule of part 2. They are in `ALLOWED_ATTRIBUTES`, so today they skip the check of the other presentation attributes. `marker-*` already has that check, and `filter` and `cursor` are not allowed at all.
- `image` and `use` lose a remote `href`. The address does not stay in `data-sphinx-preview-navigation` either: neither element is a link.

Each removal records a diagnostic with an existing code. An SVG `a` keeps the link rules of `SwRS-MDOKFSTUDIO-TRUST-010`.

This part changes no rendering. **If it turns out to change one, it is left out and the pull request says so**; parts 1 and 2 still ship.

`html-sanitizer.ts` has 789 lines and the limit is 800. The rule that recognises a remote reference therefore goes in a module of its own under `src/core/security/`, used by the guard and by the sanitizer. Its time stays proportional to the length of the value.

## Tests

Each new behaviour has a test that fails on the code before this change. No existing assertion changes.

1. **The chart of the request**, in a real page: the `vega` fence with the `cursor` signal and the `vega-lite` fence with the same value in `params`, drawn, exported, and the file checked. `test/page/chartCsp.test.ts` already exports charts this way.
2. **One case per attribute family**, in `test/core/export/htmlExport.test.ts`: `style`, each presentation attribute of part 2, `href` and `xlink:href` on `image` and on `use`. Also the disguised forms (upper case, escape, comment, quotes, `image-set`, `//host`, a remote value with a fallback colour), and the values that stay (`url(#id)`, `data:`, links, an `aria-label` that holds `url(https://…)`).
3. **The policy**: present once, before the first `<style>`, with the exact text above.
4. **No request leaves**, in Chromium. The test opens an exported file from disk by its `file:` address, with a remote reference to a local HTTP server planted in the finished file, after the guard. The server counts no request. The same file without its policy makes at least one, which proves that the test can see a request.
5. **The sanitizer**, in `test/security/html-policy.test.ts`: one case per attribute of part 3, with the local values that stay.

## Requirements

All of these are `proposed`, so no owner approval is needed.

- `SwRS-MDOKFSTUDIO-PREVIEW-067`: the behaviour (body and `description`) says that the file makes no remote request when it is opened. One new scenario covers the policy, the removed references and what stays.
- `SwRS-MDOKFSTUDIO-TRUST-009`: one new scenario for part 3, only if part 3 ships.

Code and tests carry the matching markers. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Release notes and documentation

- One `fix:` line in `CHANGELOG.md` under `## Unreleased`, ending with the CR reference and the short name `export-remote`. It says that a chart could make an exported file contact a remote server when opened, that no script ran, and that files exported before must be exported again to be protected.
- `SECURITY.md` does not change.
- No Markdown syntax changes, so the writing skill and `docs/cfm/` stay as they are.

## Decisions kept from `02-answers.md`

| Answer | Where |
| --- | --- |
| 1. The file has its own policy, `data:` only, no script | Part 1 |
| 2. The guard removes a remote `url(` and a remote `href` on `image` and `use`; `url(#id)` stays | Part 2 |
| 3. Links the reader clicks stay | Part 2 |
| 4. Same hardening in the sanitizer, left out and reported if it changes a rendering | Part 3 |
| 5. Tests that fail on the old code, and one in Chromium | Tests |
| 6. `SECURITY.md` keeps its sentence; one line in the release notes | Release notes and documentation |

## Out of scope

- The policy of the live preview, of the embedded Studio and of the standalone page.
- What a chart may hold in the preview: its `cursor` and colours are not filtered there, where the policy already blocks the request.
- Files exported before this change.

## Evidence

- **C1**: The two `cursor` charts of the request, drawn, exported and opened from disk in Chromium, make no request to a local HTTP server that counts them. The same test is red on the code before this change.
- **C2**: The same for a chart whose mark colour is `url(<server>/f.svg#a) red`, and for the escaped form `u\72l(…)`.
- **C3**: The tests of the attribute families are red on the code before this change and green at the head, each family named in the output.
- **C4**: An exported file with a remote reference planted after the guard makes no request; without its policy it makes at least one. The output gives both counts and shows that the test ran and was not skipped for lack of Chromium.
- **C5**: The head of an exported file holds the policy once, before the first `<style>`, with the text of this specification.
- **C6**: A page with a local image, a formula, a Mermaid diagram, a chart with a gradient and a tab set, exported by the base and by the head and opened in Chromium, looks the same in both screenshots, and the console shows no policy violation at the head.
- **C7**: In that file, the `https`, `mailto` and in-page links keep their address, and a click on the in-page link moves to its heading.
- **C8**: The Markdown documents of `docs/` and of the test fixtures, rendered through the sanitizer with the base and with the head, give the same HTML once the random values (nonce, token) are set aside. The number of documents is given. If one differs, part 3 is absent and the pull request says why.
- **C9**: The requirements hold their new scenarios, linked to their tests, and `just requirements-lint` passes.
- **C10**: `CHANGELOG.md` has its one line, and `SECURITY.md` is unchanged in the diff.
- **C11**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head, the visual jobs included.

## Questions for the Chief of Staff

Neither blocks the work: without an answer, the specification applies as written.

1. **Should the guard also cover the other places an address can sit?** The request wants no attribute to name a remote resource; answer 2 names only `url(`, and `href` on `image` and `use`. The others are `src`, `srcset` and `poster` on media elements, `background`, `href` on `feImage`, and SMIL animation values (`to`, `from`, `by`, `values`). In hand-made exports, a `src`, `srcset`, `poster`, `background`, `feImage` `href` and SMIL `to` each made a request, and the policy of part 1 stopped them all (`from`, `by` and `values` were not tried). I found no document that reaches them. I recommend yes: it is the same rule, and it still holds if someone pastes the content into a page without the policy.
2. **May two documentation pages say it too?** `docs/security-evidence.md` (the item on the exported file) could name the policy and its test, and "Export to HTML" in `docs/user/toolbar.md` could say that opening the file contacts no server. The answers name only `SECURITY.md` and the release notes. I recommend yes for both, one sentence each.
