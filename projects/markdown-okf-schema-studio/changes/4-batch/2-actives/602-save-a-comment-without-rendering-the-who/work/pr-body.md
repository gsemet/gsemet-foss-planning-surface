## Summary

Saving, answering, resolving, reopening or deleting a review comment edits only the comment
text of the Markdown file, yet Studio rendered and patched the whole document again: 1.6 s on a
500 kB document and 5.7 s on a 2 MB one before the highlight showed. A comment action that changes
nothing of the page but its comments now tells the preview what changed, and the page places the
comment in place, without a render of the document.

## Deliverables

```mermaid
sequenceDiagram
  participant C as Comments controller
  participant S as Session
  participant P as Page
  C->>S: edit applied + thread-only update
  S->>P: previewThreadChange (update, threads, new revision)
  P->>P: renumber source lines, add/remove markers, place threads
  P-->>S: previewThreadChangeApplied
  Note over S,P: no render, no content patch, no page reload.<br/>No confirmation in 2 s, or a refusal: the document renders as before.
```

- A pure classifier (`src/core/comments/threadOnlyChange.ts`) decides from the edits of a comment
  action whether the page differs only by markers and shifted source lines. It says "not
  thread-only" whenever it cannot show the equality; those changes take the previous path.
- New messages: `previewThreadChange` (host to page), `previewThreadChangeApplied` and
  `previewThreadChangeRefused` (page to host).

## Changes

- `src/core/comments/`: classifier and update types (line map, markers removed and added).
- `src/session/features/threadChanges.ts`: holds the action's claim, skips the render for each
  eligible preview, records the new text as shown, waits for the page's confirmation (the 2 s of a
  content patch), falls back to a render.
- `src/page/features/threadChange.ts`: applies the update in one task (renumbers every source-line
  attribute and id, adds and removes markers, places the threads, answers) or refuses and changes
  nothing.
- Create, move and retarget: `threadCreateChange.ts` and `threadHtmlScan.ts` find where each new marker goes in the page from the placement check's rendered pages, which `inFilePlacement.ts` now keeps instead of discarding.
- The record of the shown page is marked outdated after an update (`webview.ts`, `pageDocument.ts`, `hostEvents.ts`), so the next content patch is planned from a render, never from a stale record.
- Protocol, message gates and the web host's mode classification name the three messages.
- Requirements: new SwRS-MDOKFSTUDIO-REVIEW-257; REVIEW-223, REVIEW-224, LIFE-039 and TRUST-065
  updated.

## Impacts

No visual change: the page is the page a render of the new text shows; only the time and the end of
unwanted page reloads change. Measures (`just perf-campaign`, before at the base, after at the head):
**UNVERIFIED:** to be added once measured.

## Blast radius

Grade: 2. It touches the comment path of the session and the page, shared by VS Code and the web
host. A change that is not provably thread-only, an undo, a hidden panel or
`preview.incrementalUpdates` off keep the previous path; a revert restores it.

## Test plan

- [ ] New or changed tests (they fail on the previous code): classifier, session, Chromium
      equivalence with a render, page refusal, protocol, web host, restyle limit.
- [ ] Requirements: SwRS added and updated, `just requirements-update`.
- [ ] Changelog: line under `## Unreleased`.
- [ ] Local gates: not recorded yet.
- [ ] Review
- [ ] CI green

## Autonomous decisions

- Delete and create take the update path only where equality with a render can be shown; anything
  else renders as before, to keep the page identical to a render.
- The page refuses an update while a block editor is open, and the host then renders.

## Known gaps

- At 500 kB the 500 ms target may not be met by this change alone: the placement check of a create
  still renders the document twice. **UNVERIFIED:** figures pending.
- A whole-list selection, a raw HTML table selection, an orphan move, a delete next to a list,
  quote or code block, and a stage with diagnostics or included files still render as before.
- A marker line that touches text in a list item, and block markers around a list, quote, table or code block, still render on delete.
- The page's real render is not fingerprinted against the raw render used to place a create, beyond the conf-extensions guard; the equality is shown by tests in Chromium only.
- Undo and redo of a comment action, and the inline thread chips, render as before.

## Internal references

CR-602, batch-14, performance study finding 3.
