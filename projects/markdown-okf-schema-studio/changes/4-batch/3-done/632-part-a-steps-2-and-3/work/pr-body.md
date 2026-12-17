## Summary

When someone changes one word of a large document, the extension host worked on the whole page: it parsed
both pages, built the whole page text and planned a full patch before it looked for the changed chunk. After
a comment it also posted the whole content for the next edit. The host now works on the chunk that holds the
word, and this also holds right after a comment. The preview shows what a full render would show. This
change claims no gain in speed or memory: it makes counters fall to zero, and the figures stay for a later
campaign.

One visible defect is fixed on the way: after a comment, an edit that brings a block back to its former
lines could leave a wrong line number on that block, and a later edit then wrote at that line.

## Deliverables

- The chunk delta is planned first. The full patch plan runs only when there is no delta.
- The delta checks every part (kept and changed chunks, properties table, blank runs) for `nonce=`,
  `<script` and the 20 MiB limit, and compares the shells by their key.
- The host's record of the page keeps its parts. The whole text is built only when something reads it.
- The frontmatter refresh finds the properties table from the record's description: no parse.
- The baseline of the side-by-side diff is built from the render's parts.
- The record follows a comment with no render (create, reply, resolve, reopen, move, retarget, delete), so the
  edit that follows is a delta. A recreated webview and a settings change still show the comment.
- The page records what a comment changed, so the next delta is accepted.

Counters, on documents of 250 and 1,000 blocks rendered by chunks (red outputs on the previous code are in
the evidence folder of the change; **no measured campaign**):

| Counter | Before | After |
| --- | --- | --- |
| Page parses per keystroke | 1 | 0 |
| Page parses per frontmatter refresh | 1 | 0 |
| Whole-page texts built per keystroke | 1 | 0 |
| Full plans run per keystroke | 1 | 0 |
| Characters of `previewContentPatch` after a thread-only change | grows with the document | equal within 10 % |

The parse counter did not count the frontmatter refresh before this change, and the two new counts did not
exist. Their red runs use the previous code with the counting added and nothing else changed: an exception to
"each test fails on the code before its step".

## Changes

- `src/session/features/rendering.ts`, `src/core/preview/contentPatchDelta.ts`: delta first, shell key, per-part
  content check kept per chunk.
- `src/core/preview/pageParts.ts`, `src/session/webview.ts`: the record keeps parts and builds the text on demand.
- `src/session/features/threadChanges.ts` and `src/core/comments/`: the record follows a comment update.
- `src/page/modules/contentMorph.ts`, `src/page/features/threadChange.ts`: the page records what a comment changed.
- `src/session/features/baselineDiff.ts`, `src/session/features/frontmatter.ts`, `src/core/preview/pageParseCounter.ts`.

## Impacts

No visual change. The Studio shows the same pages; only the work done per edit changes.

## Blast radius

Grade: 2. Shared rendering and comment code; a plain revert restores the previous behaviour. An update that
cannot be applied exactly to the record leaves it marked outdated and the previous paths apply.

## Test plan

- [x] New or changed tests (they fail on the previous code): red outputs on the previous code in the evidence folder; the new tests pass at c1ae903
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (`just requirements-lint` passes at c1ae903)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passes at c1ae903; `just preflight` runs only its static stage on Windows, the other stages ran in CI
- [x] Review: approved at c1ae903 (the code was approved before the rebase onto the merged stack; the rebase was reviewed on its own)
- [x] CI green at c1ae903: pull request run and the heavy run (`workflow_dispatch`, `heavy=true`) both pass; the `static` job of the heavy run passed on its second attempt after a failure in the security step that the first run's identical job did not show

## Known gaps

- **UNVERIFIED:** the 20 % margins of the performance campaign on `keyToPreview`, document `2m`. Command for an
  idle machine: `just perf-campaign --document 500k,2m --journey open,type,live`.
- The source text posted after each render is a known limit and still whole.
- Where the chunks are cut is a known limit: in a long stretch without headings, lines added by a comment move
  later cuts, and more of the content is posted at the next edit.
- Pages with a PlantUML JAR diagram have no description and keep the whole-text path.

## Internal references

Change request CR-632, batch 15.
