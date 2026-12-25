# An exported HTML file makes no remote request

Short name: `export-remote`. Base: `origin/main`, read at `ac9561e8`. Destination: batch-16.

## Goal

Someone who opens a file made by **Export to HTML** contacts no server by opening it, whatever the document holds. Today a chart can make the file call a remote server, which then learns the address of the reader and the time of each opening. No script runs.

After this change, the file carries its own Content Security Policy, and the export removes the remote references its attributes can hold. The page looks the same, and the links the reader clicks still work. The sentence of `SECURITY.md` ("An HTML export embeds the local images and leaves the others out") becomes true as written.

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

In exports written by hand, a remote `src`, `srcset`, `poster`, `background`, `href` on `feImage` and SMIL `to` each made a request too, and the policy stopped them all. No document was found that reaches them.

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

The policy is the first barrier. The guard still holds when the content is pasted into a page without the policy.

`guardAttributes` also drops an attribute, whole, as it does for a script URL, when it holds a remote reference:

| Place | Attributes |
| --- | --- |
| CSS value | `style` on any element; the SVG presentation attributes `fill`, `stroke`, `clip-path`, `mask`, `filter`, `marker-start`, `marker-mid`, `marker-end` and `cursor` |
| SVG reference | `href` and `xlink:href` on `image`, `use` and `feImage` (parse5 names `xlink:href` `href`, with a prefix) |
| Address | `src`, `srcset`, `poster`, `background`, `data`, `action` and `formaction`, on any element |
| SMIL animation value | `to`, `from`, `by` and `values`, by the narrower rule below |

**The rule, except for SMIL values.** A reference is kept when it is `#id` or a `data:` URI. Every other address counts as remote, `//host/…` and relative paths included: the file is alone, so nothing beside it can be meant. One remote reference among several is enough to drop the attribute.

**CSS values** are read as a browser reads them: letter case, spaces, quotes, CSS escapes and comments do not hide a `url(`. The other CSS ways to name an address, such as `image-set("https://…" 1x)` and `src("https://…")`, count as a `url(`.

**`srcset`** is also read as a browser reads it: a comma inside a `data:` URI does not end the address. The existing `srcsetCandidates` splits at every comma, so it would take the end of an embedded image for a relative path, and the guard would drop images that `embedImages` has just embedded.

**SMIL values** (owner's decision). The attribute is dropped, whatever element it animates, only when it holds a remote address: a scheme other than `data:`, or `//host`. The address may be the whole value, one item of the `values` list, or inside a `url(`. Leading spaces and control characters, and tabs and line breaks inside, do not hide it, as for a script URL today. Everything else stays: numbers, colours, `#id`, `data:` and relative paths (`to="1"`, `values="0;1"`).

What must not change:

- `url(#id)`: the gradients and the clipping of a chart still draw.
- The images the export embeds, in `src` and in `srcset`.
- The `href` of an `a` element: `http`, `https`, `mailto` and in-page links stay as today, an SVG `a` included.
- Text that only mentions an address: `aria-label`, `title`, `alt` and the text of the page.

The code that recognises a remote reference goes in a module of its own under `src/core/export/`. Its time stays proportional to the length of the value.

### 3. The sanitizer of the preview is hardened too

This is defence in depth: no document reaches it today, because the renderer rebuilds raw HTML and SVG from allow-lists first. The owner chose to keep it in this change.

The sanitizer follows its own existing rule, which is stricter than the one of part 2: `data:` is **not** kept here. In `rewriteNode` (`src/core/security/html-sanitizer.ts`), on an SVG element:

- **`fill`, `stroke`, `clip-path` and `mask`** pass the check that `marker-*` already has, `isSafeSvgPresentationValue` (`src/core/security/svgSanitizer.ts`). Its only accepted `url()` is `url(#id)`. It also refuses `data:`, any `://`, CSS escapes and comments, and any function outside its list. These four are in `ALLOWED_ATTRIBUTES`, so today they skip that check. An unsafe value removes the attribute, with the diagnostic `blocked-attribute`, as for `marker-*`. `filter` and `cursor` are not allowed at all, so they need nothing.
- **`href` and `xlink:href` on `image` and `use`**. Here "remote" means an address the link rules accept as external: `http`, `https`, `mailto` or `xmpp`. Today it is kept, because the sanitizer treats it as a link. It is now removed, with an existing diagnostic code, and is not copied to `data-sphinx-preview-navigation`: neither element is a link.

The other `href` values on `image` and `use` keep today's result: a valid `#id` stays, a relative address becomes `#`, and a `data:` or `//host` address is removed. An SVG `a` keeps the link rules of `SwRS-MDOKFSTUDIO-TRUST-010`.

This part changes no rendering. **If it turns out to change one, it is left out and the pull request says so**; parts 1 and 2 still ship.

`html-sanitizer.ts` has 789 lines and the limit is 800, so the change there stays small and reuses the existing check.

## Tests

Each new behaviour has a test that fails on the code before this change.

1. **The chart of the request**, in a real page: the `vega` fence with the `cursor` signal and the `vega-lite` fence with the same value in `params`, drawn, exported, and the file checked. `test/page/chartCsp.test.ts` already exports charts this way.
2. **One case per place**, in `test/core/export/htmlExport.test.ts`:
   - each attribute of the table of part 2, `data`, `action` and `formaction` included, with `href` and `xlink:href` on each of `image`, `use` and `feImage`;
   - the disguised forms: upper case, escape, comment, quotes, `image-set`, `//host`, a remote value with a fallback colour;
   - SMIL: an address dropped in each of `to`, `from`, `by` and `values`, also when it is one item of the list, `//host`, or inside a `url(`;
   - the values that stay: `url(#id)`, `data:`, a `srcset` of several embedded images, links, SMIL numbers, colours and relative paths, and an `aria-label` that holds `url(https://…)`.
3. **The policy**: present once, before the first `<style>`, with the exact text above.
4. **No request leaves**, in Chromium. The test opens an exported file from disk by its `file:` address, with a remote reference to a local HTTP server planted in the finished file, after the guard. The server counts no request. The same file without its policy makes at least one, which proves that the test can see a request.
5. **The sanitizer**, in `test/security/html-policy.test.ts`: one case per attribute of part 3, with the local values that stay.
6. **Linear time**: the guard on hostile values of 200,000 characters, each under 3,000 ms, measured with `within` of `test/shared/hostileInputs.ts`. The values include unclosed `url(` and `/*`, long runs of spaces and backslashes, and long `srcset` and `values` lists.

**One existing assertion changes**, by the owner's decision on SMIL values: `test/core/export/htmlExport.test.ts:417` expects `<animate attributeName="href" to="https://example.com/">` to be kept. It now expects the address to be gone. The pull request gives the reason. The other assertions of that test stay.

**CR-682** (batch-16, PR 807, open on 2026-12-25) touches some of the same files. It edits `test/security/html-policy.test.ts` and `test/page/chartPage.ts`, and makes `within` measure the processor time of the thread instead of the elapsed time. The new test calls `within` and writes no measure of its own. The proof C12 needs the processor-time version, so it is made on a head that holds CR-682.

## Requirements

All of these are `proposed`, so no owner approval is needed.

- `SwRS-MDOKFSTUDIO-PREVIEW-067`:
  - the behaviour (body and `description`) says that the file makes no remote request when it is opened;
  - one new scenario covers the policy, the removed references, SMIL addresses included, and what stays;
  - in scenario S4, the "kept" row says that an animation value stays when it is not an address (`values="0;1"`), and a link with an `https:` address stays. The verification notes follow.
- `SwRS-MDOKFSTUDIO-TRUST-009`: one new scenario for part 3, only if part 3 ships.

Code and tests carry the matching markers. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Release notes and documentation

- One `fix:` line in `CHANGELOG.md` under `## Unreleased`, ending with the CR reference and the short name `export-remote`. It says that a chart could make an exported file contact a remote server when opened, that no script ran, and that files exported before must be exported again to be protected.
- `docs/security-evidence.md`, in the item on the exported HTML file: one sentence that names the policy and its test.
- `docs/user/toolbar.md`, under "Export to HTML": one sentence that says what the file carries, its own security policy and no remote reference except the links the reader clicks. It promises no result for every browser.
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
| 7. The guard covers every place an address can sit, one test case per place | Part 2, test 2 |
| 8. One sentence in each of two documentation pages | Release notes and documentation |
| 9. A SMIL value is dropped only when it is an address, whatever it animates (owner, Q1) | Part 2, test 2, the changed assertion, scenario S4 |
| 10. The hardening of the sanitizer stays in this change (owner, Q2) | Part 3 |

## Out of scope

- The policy of the live preview, of the embedded Studio and of the standalone page.
- What a chart may hold in the preview: its `cursor` and colours are not filtered there, where the policy already blocks the request.
- Files exported before this change.

## Evidence

- **C1**: The two `cursor` charts of the request, drawn, exported and opened from disk in Chromium, make no request to a local HTTP server that counts them. The same test is red on the code before this change.
- **C2**: The same for a chart whose mark colour is `url(<server>/f.svg#a) red`, and for the escaped form `u\72l(…)`.
- **C3**: The test cases of the table of part 2, one per place, are red on the code before this change and green at the head, each place named in the output. The values that stay are green at the head, the `srcset` of several embedded images and the SMIL numbers included.
- **C4**: An exported file with a remote reference planted after the guard, opened in Chromium, makes no request; without its policy it makes at least one. The output gives both counts and shows that the test ran and was not skipped for lack of Chromium.
- **C5**: The head of an exported file holds the policy once, before the first `<style>`, with the text of this specification.
- **C6**: A page with a local image, a formula, a Mermaid diagram, a chart with a gradient and a tab set, exported by the base and by the head and opened in Chromium, looks the same in both screenshots, and the console shows no policy violation at the head.
- **C7**: In that file, the `https`, `mailto` and in-page links keep their address, and a click on the in-page link moves to its heading.
- **C8**: The Markdown documents of `docs/` and of the test fixtures, rendered through the sanitizer with the base and with the head, give the same HTML once the random values (nonce, token) are set aside. The number of documents is given. If one differs, part 3 is absent and the pull request says why.
- **C9**: The requirements hold their new scenarios, linked to their tests, scenario S4 of `PREVIEW-067` has its new "kept" row, and `just requirements-lint` passes.
- **C10**: `CHANGELOG.md` has its one line, and `SECURITY.md` is unchanged in the diff.
- **C11**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head, the visual jobs included.
- **C12**: The linear-time test passes, its limit being processor time, and the time of each hostile value is given. It fails when a scan that reads its input again and again is put in the guard for the proof.
- **C13**: `docs/security-evidence.md` and `docs/user/toolbar.md` each have their one sentence.
- **C14**: If part 3 ships, its test cases are red on the code before this change and green at the head, one per attribute.
- **C15**: The pull request names the changed SMIL assertion and gives its reason.

## Questions for the Chief of Staff

None.
