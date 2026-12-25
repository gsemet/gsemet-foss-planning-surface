## Summary

After **Replace** in the preview's find bar, the page stayed where it was: the next match could be far below or above the window. Replacing the last match went back to the one before it instead of the first, and replacing a match by the same text did not move on at all.

Replace now moves on to the next match and shows it, wherever it is in the document.

## Deliverables

| After Replace | Before | Now |
| --- | --- | --- |
| Next match out of view | the page stays | the page scrolls to it, placed as with Enter in the find field |
| Last match replaced | the bar goes back to the previous one | the bar goes to the first match |
| Replaced by the same text | the bar does not move | the bar moves on and the note still says "Replaced 1 match" |
| Replace all | the page does not move | unchanged |

```mermaid
sequenceDiagram
    participant Bar as Find bar
    participant Host
    participant Page
    Bar->>Host: replace the current match
    alt the source changes
        Host-->>Bar: done
        Host->>Page: new content, with the previous reading place
        Page->>Page: restore the reading place
        Page->>Page: scroll to the next match, once
    else the source would stay the same
        Host-->>Bar: done, "unchanged"
        Bar->>Page: show the next match at once
    end
```

Tried in a real VS Code window on Windows with the text editor beside the preview: on the previous code the next match stays outside the window after Replace; at `8765e1e` it is in view.

No screenshot: the change is where the page scrolls after an action.

## Changes

- The find bar keeps the next match of a replacement until the render that holds it, and shows it after the reading place is restored.
- Replacing the last match selects the first one.
- The host writes nothing for a replacement that leaves the Markdown source as it is, and answers with a new optional field, `unchanged`.
- A replacement answered after the reader searched again moves nothing.
- Requirements, the scroll anchoring document, the find user guide and the changelog describe the behaviour.

## Impacts

The page follows the find bar after Replace. When the preview leads the text editor, the editor follows to the next match.

No visual change: no style or layout changes, only the scroll position.

## Blast radius

The find bar's replace path, the content update of the page and the host's replace handling. A plain revert restores the previous behaviour; the other scroll rules are unchanged.

Grade: 2

## Autonomous decisions

- After a reader types, changes an option or reopens the bar while a replacement is still being answered, that late answer moves nothing: the reader's newer search wins.
- Enter, F3 or the arrows while a replacement is in flight: the match the reader moves to stays current and is the one shown, not the one the late answer would pick.

## Known gaps

- If the new content is rendered before the replacement is answered, and Enter is pressed between the two, the late answer moves the current match back. This order was not seen from a real host.
- A Replace all that changes nothing keeps the current match, where the requirement's row says the first match left becomes current.

## Test plan

- [x] New or changed tests (they fail on the previous code): Chromium, page, session and real VS Code window tests; the tests of what must not move pass on both, as intended
- [x] Evidence: before at `e3d7080`, after at `8765e1e` (both taken before the restack onto `ca3b8c0`)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at `8765e1e`, before the restack: pass
- [x] Review: approved at `8765e1e`, carried to `cd015f9` (clean rebase)
- [x] Verified at `8765e1e`, carried to `cd015f9` (clean rebase)
- [x] CI green at `cd015f9`

## Internal references

CR-679 replace-then-next-match-out-of-view. Stacked on the branch of PR #801.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
