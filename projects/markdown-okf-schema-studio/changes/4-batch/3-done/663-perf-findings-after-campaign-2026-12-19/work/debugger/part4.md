# CR-663 part 4: first action (move), Reply and Delete on 2 MB, head a26241b

Sources: the after-change campaign (real window, `work/after/`), and a new replica `thread-split.js`
(real unminified page in Chromium, real host code over an in-memory store). Logs: `thread-split-2m.log`,
`thread-split-500k.log`, `thread-split-500k-trial.log`. The replica takes the same paths as the campaign
(2 fallbacks, 4 content patches). Its times are not real-window times. No worktree file changed; no gate run.

## Campaign times by round (2 MB, 3 launches, ms)

| action | round 0 | round 1 | round 2 | median / p95 |
|---|---|---|---|---|
| first action (move) | 2782 to 2973 (fallback) | 1073 to 1330 (in place) | 2684 to 2907 (fallback) | 2727 / 2973 |
| reply | 684 to 787 | 488 to 653 | 492 to 625 | 625 / 787 |
| delete | 1757 to 1857 (render) | 1425 to 1761 (render) | 235 to 260 (in place) | 1459 / 1857 |

In place or not per round is read from the replica; the campaign counts only the totals per launch.

## The two `threadChangeFallbacks` per launch

They are the **first action of round 0 (`t_00000001`, a table cell) and of round 2 (`t_00000005`, a paragraph)**.
The host sends the in-place update and the page refuses it, at both sizes.

- The sidecar thread is already highlighted: a `<mark>` wraps the passage.
- The start marker must go inside that text. `spotOf` requires the text node's parent to be `td` or `p`
  (`src/page/features/threadChange.ts:126-128`) and finds the `mark`.
- `applyThreadChange` takes highlights off first only when a marker is also removed (line 321). A first move
  only adds markers.
- Round 1 is not refused: its passage starts its line, so the start marker goes on a line of its own.
- Same before and after: the branch changes neither this file nor the highlighting.

Proved: with the condition relaxed in a temporary copy of the page bundle (500 kB), fallbacks go from 2 to 0.

The other 2 of the 4 patches are **Delete of rounds 0 and 1**. The host itself asks a render, so no fallback is
counted. `neighboursStaySeparate` (`src/core/comments/threadOnlyChange.ts`) accepts only plain paragraph or
heading lines beside the removed thread block. These blocks sit beside a table or a `:::` directive.

## Per action: shared with Save, not shared, proposal

"Shared" means `planNewThread`, `classifyCreate`, `applyThreadChange`, plan memory.

### First action (move)

- **Shared.** `planJsonMove` calls `planNewThread`, then `classifyCreate`, then the page runs
  `applyThreadChange` (0.22 s in the replica at 2 MB, plan memory included). In place (round 1) it takes
  1.07 to 1.33 s, near Save (0.94 s): most of it is this shared path (inferred).
- **Not shared 1: the refusal, then a full render** (rounds 0 and 2, about 1.5 to 1.8 s more than round 1).
  Proposal: in `applyThreadChange`, also withdraw the highlight of an added thread **that has one**
  (`mark[data-okf-comment-thread="<id>"]` exists), and restore on refusal as today. The test on existence keeps
  Save from paying a highlight replan. The trial used the simpler `update.add.length > 0`. Needs a page test and
  a look at SwRS-REVIEW-083. Likely still refused, not tried: a new marker inside *another* thread's highlight.
- **Not shared 2: sidecar work.** Read and parse (under 10 ms), `reanchorThreads` (about 0.12 s), and after
  `removeFromFile` a `post()` that recomputes the thread list (about 0.23 s, replica). The post runs after the
  page update is sent, so it is probably not in the visible time (inferred from code order).
  Proposal, low priority: give `post()` the list already known.
- After fix 1, expect about 1.1 to 1.3 s. Under 500 ms needs a cheaper shared `planNewThread` path (the host
  side of the Save diagnosis).

### Reply (in the document)

- **Shared.** `applyThreadChange` on the page: 0.21 to 0.25 s, mostly `setThreads` (plan memory `begin` and
  `overlapping` about 0.06 to 0.08 s). This branch's plan memory fix is already in it.
- **Not shared: a full parse of the new Markdown** in `threadsFor` (`readThreadSource`), 0.28 to 0.41 s of the
  0.31 to 0.45 s host time, before the update is sent. Save does not pay it again, because `planNewThread` has
  already parsed the new text.
  Proposal: derive the new thread list from the previous read. The thread-only rule already proves the edit
  stays inside one thread block, so update that thread and shift the later offsets. Resolve pays the same parse.
  Expected: Reply under 500 ms (estimate).

### Delete

- **Shared.** Slow rounds: nothing (host 5 ms, no `applyThreadChange`). In place (round 2): the page's
  `applyThreadChange`, 0.20 s.
- **Not shared: the render asked by the neighbour rule** (1.4 to 1.9 s against 0.24 to 0.26 s in place).
  Proposal: let the rule accept a table or a directive fence beside the block when a blank line stays between,
  each case proved by a test comparing the patched page with a full load. Other option: when the rule says no,
  compare the renders before and after, as for a new comment (two host renders: cheap when cached, about 1 s
  cold at 2 MB). Expected: about 0.25 s (estimate).

## For the PR description

On a 2 MB test document with 400 comments, timed in a real VS Code window after this change, typical times stay above half a second for three actions: the first reply to a comment kept in the separate comments file (about 2.7 s), a later reply (about 0.6 s) and deleting a comment (about 1.5 s).
The longest of these cases also redraw the preview instead of updating only what changed, and take about 1.2 to 1.8 s more than the same action without a redraw.
We inferred the causes from a copy of the preview run outside VS Code, which redraws in the same number of cases.
The first reply redraws when a hidden comment marker must be placed inside text that is already highlighted.
Deleting redraws when the comment sits next to a table or a boxed note.
A later reply spends much of its time reading the whole document again.
The first reply also does the same work as saving a new comment (about 0.9 s), so avoiding the redraw would not bring it under half a second.
This change does not fix these three cases: the expected gains are estimates, and only the fix for the first redraw was tried, in the copy, on a 500 kB document.
