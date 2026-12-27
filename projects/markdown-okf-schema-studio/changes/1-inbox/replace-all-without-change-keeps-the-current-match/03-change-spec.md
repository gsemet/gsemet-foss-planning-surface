# Go to the first match after a Replace all that changes nothing

Source: `intake/request.md`, `01-intent.md`. There is no `02-answers.md`. Code read at `main` `1b846272`.

This text follows the requirement as it is written. That direction waits for the answer to the question at the end.

## Goal

After Replace all, the first match left is current, also when the replacement leaves the text as it was. Today only
a Replace all that changes something does this.

## What happens today

Reproduced in memory with the harness of `test/page/modules/findBar.test.ts`: three matches of "zebra", the second
one current, Replace all by "zebra". The note says "Replaced 3 matches" and the bar stays on "2 of 3".
`SwRS-MDOKFSTUDIO-PREVIEW-042` S9 says: "Replace all, with or without matches left: the page does not move; the first
match left is current".

Cause: when nothing changes, the host writes nothing and answers `unchanged`, so no new content comes. For that
answer, `moveOn` in `src/page/modules/findBar.ts` handles Replace only and does nothing for Replace all.

## What changes

### 1. Behaviour

| Situation | Result |
| --- | --- |
| Replace all by the same text, or by `$&` with the regular expression option | The first match is current at once ("1 of N"). The page does not move: no scroll, and no folded section opens. The note is as today |
| The reader moves (Enter, Shift+Enter, F3, the arrows) before the answer | The match they moved to stays current, as S9 already says |
| The reader types, changes an option or reopens the bar before the answer | The answer moves nothing, as today |
| A content update after that | The page does not scroll and the current index is kept, as today |
| Replace all that changes at least one match, a refused Replace all, Replace by the same text | Unchanged |

### 2. Suggested way

The results above are fixed; the way is the Coder's choice. In `moveOn`, for an `unchanged` answer to a Replace all
with no move since, set the current match to the first one, then update the paint and the count. `showCurrent`
cannot be used as it is: it opens folded sections and scrolls, even when called with `false`.

### 3. Requirements and documents

- `SwRS-MDOKFSTUDIO-PREVIEW-042`, S9: the Replace all row says that it includes a Replace all that changes nothing.
  Verification notes for the new tests, with `@tests_req SwRS-MDOKFSTUDIO-PREVIEW-042#S9` on each.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, Unreleased: one `fix:` line.
- `docs/user/find.md`: no change.

## Out of scope

- The words of the note, which counts matches replaced by the same text as replaced.
- What Replace all does when it changes something.
- A late answer after the reader moved in the new content: inbox item
  `late-replace-answer-moves-the-current-match-back`. It touches the same file and the same scenario S9, so the
  second of the two to land is rebased on the first.

## Evidence

- **C1**: `test/page/modules/findBar.test.ts`: from "2 of 3", a Replace all answered `unchanged` gives "1 of 3", the
  first match is the one painted as current, and the note says "Replaced 3 matches". It fails on the base.
- **C2**: same file: with the answer held, a reader who moves before it keeps their match.
- **C3**: `test/page/ownScroll.test.ts`: with the first match out of view, a Replace all answered `unchanged` neither
  moves the page nor reports a position. With the first match in a folded section, the section stays folded.
- **C4**: same file: the existing test "after a Replace all that changes nothing, a later update neither scrolls nor
  changes the current match" expects "1 of 2" instead of "2 of 2". Its check that the page does not move stays as
  it is. No other existing assertion changes.
- **C5**: `just check` passes, then `just preflight`, or the pull request's CI is green at the same commit.

## Open questions for the Chief of Staff

1. Owner: after a Replace all that changes nothing, which match is current?
   - **The first one (recommended, and what this text describes).** It is what the requirement says, what every other
     Replace all does, and in line with the owner's choice in CR-679 that a Replace by the same text acts like any
     Replace. The cost: Enter then goes to the second match, which can be far from where the reader was.
   - **The one that was current.** The reader keeps their place. Only the requirement row changes, to state this
     exception. This specification is then rewritten as a change of the requirement with no change of the code.
