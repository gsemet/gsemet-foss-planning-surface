## Summary

Saving, answering, resolving, reopening or deleting a review comment edits only the comment
text of the Markdown file, yet Studio rendered and patched the whole document again: 1.6 s on a
500 kB document and 5.7 s on a 2 MB one before the highlight showed. A comment action that changes
nothing of the page but its comments, on a document with included files or without them, now tells
the preview what changed, and the page places the comment in place, without a render of the
document. A new comment on a document governed by a `conf.py` that enables MyST extensions still
renders (see Known gaps).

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
unwanted page reloads change. Save to highlight, median of 15 saves over 3 launches
(`just perf-campaign --journey comment`, before at the base, after at the head, in this repository,
whose `sphinx/conf.py` enables MyST extensions): 500 kB mix 1579.6 ms before, 850.1 ms after; 2 MB
mix 5382.2 ms before, 3678.2 ms after; 2 MB comments variant 3952.5 ms before, 2884.2 ms after.
With that `conf.py` hidden during the run, no save renders (0 content patches for 5 saves in 9
launches) and the medians are 419.9 ms, 1520.1 ms and 1151.9 ms. Page document assignments during
the journey: 0 before, 0 after.

## Blast radius

Grade: 2. It touches the comment path of the session and the page, shared by VS Code and the web
host. A change that is not provably thread-only, an undo, a hidden panel or
`preview.incrementalUpdates` off keep the previous path; a revert restores it.

## Test plan

- [x] New or changed tests (they fail on the previous code): classifier, session, Chromium
      equivalence with a render, page refusal, protocol, web host, restyle limit.
- [x] Requirements: SwRS added and updated, `just requirements-update`.
- [x] Changelog: line under `## Unreleased`, with the pull request number and the figures.
- [x] Local gates: `just check` passed on the round 4 tree (cef236c).
- [x] Review: inspector approved round 4, committed as cef236c
- [x] CI green at cef236c

## Autonomous decisions

- Delete and create take the update path only where equality with a render can be shown; anything
  else renders as before, to keep the page identical to a render.
- The page refuses an update while a block editor is open, and the host then renders.
- A stage with included files takes the update path (their lines are shifted like any other); a
  diagnostic above the first changed line stays, a diagnostic on or below it renders as before.

## Known gaps

- The 500 ms target is not met in this repository: 850.1 ms median at 500 kB, 3678.2 ms at 2 MB. A
  new comment on a document governed by a `conf.py` that enables MyST extensions still renders,
  because the placement check renders without that `conf.py`; with it hidden, 500 kB reaches 419.9 ms
  and 2 MB stays at 1520.1 ms.
- A whole-list selection, a raw HTML table selection, an orphan move, a delete next to a list,
  quote or code block, and a stage with a diagnostic on or below the first changed line still
  render as before.
- A marker line that touches text in a list item, and block markers around a list, quote, table or code block, still render on delete.
- The page's real render is not fingerprinted against the raw render used to place a create, beyond the conf-extensions guard; the equality is shown by tests in Chromium only.
- Undo and redo of a comment action, and the inline thread chips, render as before.

## Internal references

CR-602, batch-14, performance study finding 3.
