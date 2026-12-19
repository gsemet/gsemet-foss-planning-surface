## Summary

Someone who writes a Markdown tool, or an agent that writes Markdown, had no single page saying how the Studio's Markdown is written. This adds one: **Collaborative Flavored Markdown (CFM), version 0.1 (draft)**, a specification that starts with comment threads and covers everything else the Studio adds to GFM. Each example sits beside a capture of what the real Studio displays, and the tests run every example, so the page cannot drift from the renderer. The text is under CC BY 4.0; the repository stays MIT.

It describes the format the Studio reads and writes today, the places where it differs from GFM included. It changes neither the format nor the Studio.

## Deliverables

```mermaid
flowchart LR
  S["docs/cfm/0.1/index.md<br/>one source"] --> H["HTML page"]
  S --> M[".md twin"]
  S --> T["Tests: every example"]
  S --> R["Captures of the real Studio"]
  R --> H
```

- The source `docs/cfm/0.1/index.md`, with its `files/` and `_schema/`: a GFM base with its declared differences, then five modules (Annotations in full, Extensions, MyST, Diagrams, Properties).
- Four site addresses: `cfm/` (latest) and `cfm/0.1/` (kept for good), each with its Markdown twin `index.md`, byte for byte the source. Two buttons copy or download the Markdown.
- A social card for both pages, and a **CFM** entry in the site header (nine links).
- An example test in `just check` (`test/core/render/cfmSpecExamples.test.ts`), with a hand-written expected result per example.
- A display test in the job `viewer-graph` (`test/site/cfmSpec.browser.test.ts`) that opens every example in the real Studio page in Chromium.
- New requirements: one StRS for a tool author and four SwRS in the `delivery` scope, with the actor "tool author".

## Blast radius

Grade: **2**. No product code changes, but the site build, the justfile recipes behind `viewer-graph`, `site-assemble` and `ci-gallery`, and a requirement shared with the site header change. A revert removes the pages, the tests and the header link; nothing else depends on them.

## Autonomous decisions

- The spec asked for the web host server of `test/host-web/hostPage.ts` to move to a shared module; it lives in `test/host-web/hostServer.ts`, used by the tests and by the capture.
- Example 20 (a thread on a whole code block, markers and no target) is documented as the Studio shows it today: the thread is read with its message but listed among the orphaned comments, not highlighted. The test states `display: orphaned`, so it fails when the Studio highlights it and forces the sentence back.
- The capture ignores two console messages of the web host frame (the `unload` permissions-policy message, and the inline-style CSP message of the diagram engine); nothing else is tolerated.

## Known gaps

- A thread on a whole code block is not highlighted by the Studio (example 20); a follow-up change is needed.
- The two console messages above come from the Studio's web host and are filtered, not fixed.
- `test/host-web/hostBridgeInChromium.test.js` ("a preference the reader sets is still set after the application's page reloads") is intermittently red, also on `main`; it is not changed here.
- **UNVERIFIED:** the card at phone size as a separate picture, the site build of the heavy `gallery` job (still running when this was written), the display on Ubuntu (fonts, Chromium), the time the bundles and the examples add to `viewer-graph`, and the published page, the `.md` content type and the card as a social network shows it: they need CI and the release.

<details>
<summary>Details</summary>

## Changes

- `docs/cfm/`: the specification source, its files and schema, and `LICENSE` (CC BY 4.0).
- `test/site/cfmSpec.ts`, `cfmSource.ts`, `cfmCapture.ts`: the page builder (HTML, twins, buttons, cards, alternate link) and the capture of each example in the real Studio page; `buildSite.ts` calls it and no longer publishes `docs/cfm/` a second time; `siteHead.ts` takes the alternate link; `siteHeader.ts` gets the CFM entry.
- `justfile`, `package.json`, `ci.yml` comment: the bundles are built before the site and before the `viewer-graph` tests, which gain the new file.
- `.vscodeignore`: the specification is not shipped in the extension.
- `CHANGELOG.md`: one line under Unreleased.
- Requirements: StRS-MDOKFSTUDIO-DELIV-004, SwRS-MDOKFSTUDIO-DELIV-038 to 041, DELIV-013 changed to nine links, `check-marker-companions.mjs`, project guidelines, glossary, `how-we-test.md`, `CONTRIBUTING.md` (the version rule), and one line in `AGENTS.md`.

## Human decisions

- Name CFM and version 0.1 as a draft that may still break; the text under CC BY 4.0, credited to "the Markdown OKF-Schema Studio project".
- Everything the Studio adds to GFM is covered; the differences from GFM are declared, and a later change closes them.
- Examples are tested and displayed on every pull request; the new StRS was approved by the owner.

## Impacts

The published site gets the CFM pages at the next release. `viewer-graph` builds the page bundles and displays every example. No change to the extension or the Studio.

## Test plan

- [x] New or changed tests (they fail on the previous code): the example test and the display test, each shown to fail in tried-and-undone cases
- [x] Local gates: `just check` green on the last coder run; `just ci-viewer-graph` 29 tests pass; `just package` passes with no `docs/cfm` file in the VSIX; `just site-assemble` stops on the missing end-to-end review report (only CI has it), its `npm run site` step passes
- [x] Evidence: screenshots of the page, wide and narrow, and the 1200x630 social card, attached to this pull request
- [x] Review: inspector approved the last conflict move at dea1a81
- [x] Verified at dea1a81, carried over a clean rebase to 854030f
- [x] CI green at 854030f (checks list of the pull request; the heavy run's jobs green but `gallery`, which was still running)

</details>

![The CFM page, wide](https://github.com/user-attachments/assets/1a32df3f-940d-4d61-ae14-08794a9a04ac)

![The CFM page, narrow](https://github.com/user-attachments/assets/dbff702a-f6c0-4c91-8360-73f1aea266af)

![The CFM social card](https://github.com/user-attachments/assets/27148168-0e39-49c0-a8ca-117f51f3616c)
