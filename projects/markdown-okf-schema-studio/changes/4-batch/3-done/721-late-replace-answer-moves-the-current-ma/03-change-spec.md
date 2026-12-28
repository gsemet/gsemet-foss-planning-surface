# Keep the match the reader moved to when Replace is answered late

Source: `intake/request.md`, `01-intent.md`. There is no `02-answers.md`. Code read at `main` `1b846272`.

## Goal

The reader replaces a match, sees the new content, and presses Enter to go on. The match they reach stays current,
even if the host's answer to the replacement arrives after that.

## What happens today

Reproduced in memory with the harness of `test/page/modules/findBar.test.ts`: four matches, the new content
rendered before the answer, one move, then the answer. This order has not been seen from a real host.

| Replaced match, then move | After the render | After the move | After the answer |
| --- | --- | --- | --- |
| First, Enter | 1 of 3 | 2 of 3 | **1 of 3** |
| Second, Enter | 2 of 3 | 3 of 3 | **2 of 3** |
| Second, Shift+Enter | 2 of 3 | 1 of 3 | 1 of 3 |
| Last, Enter | 3 of 3 | 1 of 3 | 1 of 3 |
| First, by a text that still matches, Enter | 1 of 4 | 2 of 4 | 2 of 4 |

Cause, in `src/page/modules/findBar.ts`: `move` calls `follow`, which subtracts one from the index of a match after
the replaced one, because that match is about to leave the list. Here the new content is already rendered, so the
replaced match has left the list and the subtraction is one too many. The late answer then applies that index.

## What changes

### 1. Behaviour

| Situation | Result |
| --- | --- |
| New content rendered, then the reader moves (Enter, Shift+Enter, F3, the arrows), then the answer | The match the reader moved to stays current. The answer moves neither the current match nor the page. The note still says "Replaced 1 match" |
| The same, when the reader had also moved before the new content | The same: the last move wins |
| New content rendered, no move since, then the answer | Unchanged: the answer selects the next match, or the match the reader moved to before the render, and shows it |
| The reader moves before the new content, whether or not the answer has come | Unchanged |
| The host refuses | Unchanged: the note gives the reason and nothing moves |

### 2. Suggested way

The results above are fixed; the way is the Coder's choice. In `move`, when `hooks.revision()` is later than
`asking.revision`, the matches are those of the new content: drop `asking` instead of calling `follow` on it.
The answer then updates the note only, as it does after a new search.

### 3. Requirements and documents

- `SwRS-MDOKFSTUDIO-PREVIEW-042`, S9: a row for a move made after the new content and before the answer, and the
  verification notes for the new tests. `@tests_req SwRS-MDOKFSTUDIO-PREVIEW-042#S9` on each test.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, Unreleased: one `fix:` line.
- `docs/user/find.md`: no change.

## Out of scope

- The order in which the host sends the new content and the answer.
- The count shown between the new content and the answer when the reader moved before both.
- A Replace all that changes nothing: inbox item `replace-all-without-change-keeps-the-current-match`. It touches the
  same file and the same scenario S9, so the second of the two to land is rebased on the first.

## Evidence

- **C1**: `test/page/modules/findBar.test.ts`, with held answers: the first two rows of the table under "What happens
  today" end on "2 of 3" and "3 of 3" after the answer. Both fail on the base and pass at the head.
- **C2**: same file: the other three rows end as today. They pass on the base and at the head.
- **C3**: same file: the reader moves before the render and again after it, then the answer comes. The count after
  the answer is the one shown after the last move. The case chosen fails on the base.
- **C4**: `test/page/ownScroll.test.ts`: after the render and Enter, the page is scrolled elsewhere, then the answer
  comes. The page does not move and reports no new position.
- **C5**: the existing tests of `findBar.test.ts` and `ownScroll.test.ts` pass with no assertion changed by this CR,
  in particular "a replacement rendered before its answer shows the next match when the answer comes".
- **C6**: `just check` passes, then `just preflight`, or the pull request's CI is green at the same commit.

## Open questions for the Chief of Staff

None.
