## Summary

A file made by **Export to HTML** could contact a remote server each time someone opened it: a
chart whose mouse pointer or mark colour named a remote `url(…)` was enough, so that server learned
the reader's address and the time of each opening. No script ran. An exported file now makes no
remote request when it is opened. Files exported before this change must be exported again to be
protected.

## Deliverables

The exported file is protected twice: by its own Content Security Policy, and by a last pass of
the export that removes remote references from attributes, for content pasted into another page.

```mermaid
flowchart LR
  S[page snapshot] --> G["guardAttributes<br/>drops remote references"]
  G --> B["buildHtmlExport<br/>writes the policy"]
  B --> F[exported .html]
```

```text
default-src 'none'; img-src data:; style-src 'unsafe-inline'; font-src data:; base-uri 'none'; form-action 'none'
```

| In an exported file | Before | After |
| --- | --- | --- |
| Remote `url(…)` in a chart colour or pointer | requested on opening | removed, and blocked by the policy |
| `url(#id)`, `data:` images, embedded fonts | kept | kept |
| Links the reader clicks | kept | kept |
| Animation value that is a remote address | kept | removed |

## Changes

- `src/core/security/csp.ts`: the policy of the exported file; `buildHtmlExport` writes it right
  after `<meta charset>`, before every `<style>`.
- `src/core/export/remoteReferences.ts` (new): recognises a remote reference in style and SVG
  presentation values (escapes, comments, letter case, `image-set()` and `src()` included), in
  address attributes, `srcset` and SVG animation values; `guardAttributes` drops the attribute.
- `src/core/security/html-sanitizer.ts`: as a second line of defence for the preview, SVG `fill`,
  `stroke`, `clip-path` and `mask` pass the check `marker-*` already had, and a remote `href` on an
  SVG `image` or `use` is removed.

One existing assertion changes: an SVG animation whose target value is
`https://example.com/` was expected to be kept in an export, and is now expected to lose that
address. An animation value that is a remote address is dropped, whatever it animates.

## Autonomous decisions

- Inside a CSS function that loads something (`url()`, `src()`, `image-set()`, `image()`,
  `cross-fade()`), a function the export does not know drops the attribute. A list of the functions
  that can hand over an address would miss the next one (`if()` was such a case). No value a chart
  writes is concerned.

## Impacts

No visual change is intended: the policy and the guard leave local references, embedded images and
fonts as they were. On the Markdown documents of `docs/` and of the test fixtures, the hardened
sanitizer gives the same HTML as before.

## Blast radius

Grade: **2**. The export and the preview's sanitizer are shared code: a reference wrongly taken for
remote would lose a style or an image. A `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] Verified
- [ ] CI green
