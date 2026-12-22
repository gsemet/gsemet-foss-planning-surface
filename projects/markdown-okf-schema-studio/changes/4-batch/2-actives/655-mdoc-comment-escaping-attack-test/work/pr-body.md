## Summary

The fast Markdown-to-HTML writer wrote a Markdown comment line (`% text`) as `<!--` + text + `-->` with no escaping. A comment whose text held `-->` ended early and let markup from its text into the preview. An attack test through the whole pipeline (writer, sanitizer, the page with its Content-Security-Policy) proved the escape is real, so this is a **security fix**. No script ran: the sanitizer and the page policy still removed scripts, iframes and event handlers. But elements the renderer refuses (a `textarea`, an `img`) reached the page, and a `textarea` or `plaintext` swallowed the paragraphs after the comment.

## Deliverables

- An attack test, `test/security/mystCommentEscape.test.ts`: 14 hostile `%` lines (script, event handler, iframe, `javascript:` link, forged `data-okf-*` attribute, swallowing elements, other comment closers, the chunk sentinel), each in a small document and in the middle of a long chunked one. It checks wall by wall: the writer's HTML, the sanitized page, and the chunked page against the whole page.
- Two Chromium tests, run by the `visual` job through `test:breakout`: the web host (`test/host-web/commentEscapeInChromium.test.ts`) and the VS Code webview page with its Content-Security-Policy (`test/page/commentEscapeInChromium.test.ts`).
- The fix, in `src/core/render/fastMystToHtml.ts`: the comment text is escaped as the stock `hast-util-to-html` writer does, so the fast writer's output stays byte-equal to it. `fastMystToHtml.test.ts` gained a document with `%` comments, which fails without the fix.

Result of the attack test on the unfixed writer (before the fix):

| Case | Writer | After sanitizer | Chunked vs whole |
| --- | --- | --- | --- |
| event handler, iframe, `javascript:` link, forged `data-okf-comment-end`, `--!>`, `->`, `>` | fails | fails | same |
| script | fails | fails | same (whole-page sanitizer fallback) |
| textarea, plaintext | fails | fails | same (whole-page sanitizer fallback) |
| `okf-end-of-chunk--><div>` | fails | fails | same (whole-page sanitizer fallback) |
| trailing `<!-`, inner `<!--`, plain `okf-end-of-chunk` | passes | passes | same |

In Chromium on the unfixed writer, a `textarea` and an `img` from the comments reached the page and the paragraphs after the `textarea` and `plaintext` comments were not shown. No dialog opened and no page error was thrown. With the fix, all cases pass in all walls.

## Changes

- `src/core/render/fastMystToHtml.ts`: `escapeCommentValue` writes `<` and `>` of every sequence that could close or open a comment (`^>`, `^->`, `<!--`, `-->`, `--!>`, `<!-$`) as character references.
- Requirements: new scenario S8 of SwRS-MDOKFSTUDIO-PREVIEW-012 (its own, not a row under S7), `@implements_req` at the writer's comment branch, `@tests_req` at the tests; `@tests_req SwRS-MDOKFSTUDIO-TRUST-022#S1` on the chunked-versus-whole case. SwRS-MDOKFSTUDIO-WORK-015 was checked: no patch rule changes.
- `package.json` (`test:breakout`) and `test/build/test_workflows.py` list the two new Chromium tests.

## Impacts

A comment line can no longer put markup into the preview or the HTML export (same writer). No other visual change.

## Blast radius

Grade: **1**. One helper on the writer's comment branch, equal to what the stock writer does; a plain `git revert` restores the previous behaviour.

## Known gaps

- A `%` line holding an unclosed tag (`<textarea>`, `<plaintext>`) or `<!--` stops the chunk cuts after it, so that document takes the whole render. This is a performance cost only, it happens with the fix too, and the test records it without failing. Not fixed here.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests (they fail on the previous code): the writer wall and the sanitizer wall of the security test fail on the unfixed writer; `fastMystToHtml.test.ts` fails on the comment document without the fix.
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update` and `just requirements-lint` run.
- [x] Changelog: one security-fix line under `## Unreleased`.
- [x] Local gates at `906aae2`: security test (28 cases), `fastMystToHtml.test.ts`, the two Chromium tests and `just requirements-lint` passed; the pull request's CI runs the rest
- [x] Review: approved at `ac904d2` (committed as `906aae2`), changelog line approved at `906aae2` (committed as `1676eb2`)
- [x] Verified at `1676eb2`
- [x] CI green at `1676eb2`

</details>

## Internal references

CR-655, batch-16.
