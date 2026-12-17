## Summary

A writer who knows GitHub Flavored Markdown (GFM 0.29) now sees in the Studio what the specification says, and finds in the palette and the `/` menu what was missing to write it. Bare e-mail, `mailto:` and `xmpp:` addresses are links, `~x~` is struck while `~~~x~~~` in a sentence is not, a bare `www.` address opens as `http://`, and the nine HTML tags GFM disallows are shown as text and never run.

## Deliverables

- **Links:** `ana@example.com` links to `mailto:ana@example.com`; `mailto:` and `xmpp:` addresses (with the optional `/resource`) are links; `www.example.com` opens as `http://www.example.com`. A text such as `lodash@4.17.21` is not a link (an address must end in a letter). Nothing is linked in code, existing links, images, math, roles or raw HTML attributes. `xmpp` joins `http`, `https` and `mailto` in every list of allowed link schemes; every other scheme is still refused before the operating system.
- **Comments:** a comment marker never lands inside an e-mail, `mailto:` or `xmpp:` address.
- **Strikethrough:** one or two matching tildes strike; three or more never do; both parser paths agree. The Strikethrough button removes single tildes on `~x~`.
- **Disallowed HTML:** `title`, `textarea`, `style`, `xmp`, `iframe`, `noembed`, `noframes`, `script` and `plaintext` tags are shown as escaped text, also in raw HTML table cells, `<details>` bodies and included files. They never create an element; the sanitizer is unchanged and stays the second barrier. Every other refused element or attribute is still removed.
- **Palette and `/` menu:** Heading 6 (`/h6`), an Inline code action (button, `/` entry, Ctrl+E / Cmd+E, text blocks and table cells), buttons for the bulleted and numbered lists, and one icon per GitHub alert type.
- **Documentation:** the Collaborative Flavored Markdown 0.1 page and its examples no longer declare the closed differences; the GFM examples list of known differences is reduced accordingly; user documentation, the writing skill and the changelog follow.

Screenshots, taken by the Verifier in the real preview and palette:

![Addresses, tildes and disallowed tags in the Studio page](./gfm-rendering.png)
![The same rules on the final sanitized page, more cases](./gfm-probe-rendering.png)
![Edit palette with Inline code, the list buttons and Heading 6](./palette-buttons-h6.png)
![Close-up of the Inline code icon](./palette-icon-crop.png)
![The / menu filtered on h6](./slash-h6.png)
![The / menu filtered on inline](./slash-inline-code.png)
![The / menu filtered on alert: one icon per alert type](./slash-alert-icons.png)

## Blast radius

Grade: 2. The change touches shared rendering code (inline transforms, raw HTML, strikethrough through a build-time patch of the Markdown parser), the link-scheme lists and the palette. A revert restores the previous behaviour; documents written with a `<style>` or `<script>` tag, or with `www.` links, render differently while it is in.

## Autonomous decisions

- Example 657 of the GFM specification stays in the list of known differences: an unclosed strong or emphasis ends with its paragraph in the Studio, while the specification lets it run on. This is a different cause from the one this change closes.
- SwRS GFM-013 (scenario S7) is reworded: the 1 s bound for 100 000 characters of `a`, `@` and `a@` now covers the address scan alone, not the whole render. The test already times the scan alone and asserts 1 s (it first allowed 3 s); the scan takes 1 to 9 ms. The whole render takes 0.5 to 2.7 s on these inputs because of the third-party MyST citation rule, so the old wording was not true. The one SHALL is unchanged.
- The visual checks now expect `http://www.example.org/guide` and the three new palette buttons (inline code, bulleted list, numbered list). The `change the frontmatter` case of the visual-4 equality test is a known divergence marked `todo`, present on main and unchanged by this change.

## Known gaps

- The MyST citation rule, a third-party dependency, is quadratic on very long runs of `a@`; the address scanner itself is linear.
- The `<p>` inside a tight task list item remains a known difference from the GFM examples, as agreed.

<details>
<summary>Details</summary>

## Changes

- New address scanner shared by the renderer and the comment code; `xmpp` added to the scheme lists of navigation, resource policy, the host and the page.
- A fourth in-memory patch of the Markdown parser's strikethrough rule (`scripts/myst-patches.mjs`) so both parser paths follow the same rule.
- One list of the nine tags and one scanner shared by raw HTML and raw HTML tables.
- Palette data and handlers, a new inline code icon and action, `menuOnly` removed.
- Requirements, CFM page, documentation, skill, changelog.

## Impacts

Existing documents: `www.` links open as `http://`, and a written `<style>` or `<script>` now shows as text instead of vanishing.

## Test plan

- [x] New or changed tests (they fail on the previous code); each changed assertion is explained in the pull request thread
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: lines under `## Unreleased`
- [x] Local gates: the type check passes; `just check`'s `unit` step hangs on the browser tests of this machine only (a local limit); CI runs it and passes, `static` at `8ec8f4e`
- [x] Evidence: tests and the GFM and CFM example tests, and the screenshots above
- [x] Review: approved at `51495a1c` (committed as `8ec8f4e`)
- [x] Verified at `8ec8f4e`
- [x] CI green at `8ec8f4e`

</details>

## Internal references

CR-635, batch-15.
