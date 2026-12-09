## Summary

A security scan reported that `injectContentSecurityPolicy` finds the end of the `<head>` tag, and of an existing policy `<meta>`, with the first `>` of the text. A `>` inside an attribute value could, in theory, move the preview's Content Security Policy out of the head or leave live markup in it. This PR checks the claim against the shipped pipeline: it cannot happen, because the renderer drops a raw `<head>` or `<meta>` from a Markdown document and the serializer writes `>` as `&gt;` inside attribute values. The PR adds a guard-rail test so it stays that way. `injectContentSecurityPolicy` does not change.

## Deliverables

The two reported vectors, and a page that mentions `http-equiv`, now run through the real pipeline in a test:

```mermaid
flowchart LR
  A[Markdown with the vector] --> B[renderPreviewDocument]
  B --> C[sanitizer + serializer]
  C --> D[buildPreviewWebviewHtml]
  D --> E[parse5 of the page]
  E --> F{one policy meta first in head,\nno unnonced script}
```

## Changes

- `test/security/trustReq.pageBuild.requirements.test.ts`: two tests on the shipped pipeline (each vector as Markdown and as a page string; a page with and without the text `http-equiv`). They check one policy meta, first child of the head, starting with `default-src 'none'`, and no script that lacks the page nonce, besides the JSON runtime context.
- Requirements: scenario S6 added to SwRS-MDOKFSTUDIO-TRUST-012, with a log entry.
- `CHANGELOG.md`: one test-only line.
- No change to `src/`. A fix that parses the page a second time was measured at about +135% on a 590 KB page and was dropped.

## Impacts

No visual change and no behaviour change: tests, requirements text and a changelog line only.

## Blast radius

Grade: **1**. Tests and documentation only; a plain `git revert` restores the previous state.

## Test plan

- [x] New or changed tests: they pass on the existing code, by design: the vectors cannot reach the page, and the tests keep it so.
- [x] Requirements: SwRS-MDOKFSTUDIO-TRUST-012 scenario S6, markers in the tests, `just requirements-update`
- [x] Changelog: one test-only line under `## Unreleased`
- [x] Local gates: `just check` pass at 9d03fea (the later commit changes one changelog line)
- [x] Review: inspector approved at 9d03fea; the only later commit (2b558e0) changes one changelog line
- [x] CI green: `gh pr checks 655` at 2b558e0, simulated jobs pass, heavy jobs skipped by scope

## Internal references

CR-576, cyber-analysis finding c7a4533f (CWE-79).
