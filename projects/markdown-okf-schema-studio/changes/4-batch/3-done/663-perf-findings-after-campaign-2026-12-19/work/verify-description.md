# CR-663 description pass on PR #781: VERIFIED

Head: a26241bb7efb32da07c52f29932ff047675f47b5
open: none
Checked: C7 and C8 of `verify.md`, and its three Wording lines; nothing else judged again
Wording: 4, at the end

Paths below are relative to `work/`. No image in the PR. C11 of `verify.md` (CI) was not read again.

## D0 Text checked (a26241bb): pass

- `gh pr view 781 --json headRefOid,body` (`scratch/pr781.json`): head a26241bb7efb32da07c52f29932ff047675f47b5, `git rev-parse HEAD` the same.
- Posted body equals `pr-body.md` (compared in Python: True); `diff scratch/pr-body.checked-1.md pr-body.md`: exit 0.
- The new "Thread actions still over 500 ms" section is plain Markdown, outside the fold; Known gaps points to it.

## D1 C7, render fallbacks (a26241bb): pass

Posted: "All launches were measured, with no full page reload. Comment creation had no render fallback; the thread actions had two per launch, before and after alike."
`node verifier/launch-renders.js`, 12 of 12 launches (6 at b25bc32e, 6 at 50b826b): `comment: reloads 0 ... threadChangeFallbacks 0 | thread: reloads 0 patches 4 threadChangeFallbacks 2`. No `src/` change from 50b826b to a26241bb (C1).

## D2 C8, specification part 4 (a26241bb): pass

Three causes not shared with Save are reported, each with a proposed change.

Measured (real window, `after/summary.md`, `verifier/thread-rounds.js` on the 2 MB launches):
- medians over 500 ms: first action 2727, Reply 625, Delete 1459 ms; Resolve 300 and Reopen 80 are under.
- slow and fast rounds: first action 2684-2973 against 1073-1330 ms; Delete 1425-1857 against 235-260 ms. Per launch, the differences are 1.19 to 1.83 s: "about 1.2 to 1.8 s".
- the fast first action (1073-1330 ms) is over 500 ms: "avoiding the redraw would not bring it under half a second".

Inferred (copy of the preview, `debugger/thread-split-2m.log`, `-500k.log`), and the body says so:
- 2 fallbacks and 2 renders asked by Delete, 4 redraws, the campaign's `patches 4` and `threadChangeFallbacks 2`. Which round redraws comes from the copy only.
- first reply: the two refusals are a start marker inside a `mark` (`spotOf`, `src/page/features/threadChange.ts`); highlights are withdrawn only when a marker is also removed.
- Delete: `neighboursStaySeparate` (`src/core/comments/threadOnlyChange.ts`) accepts only lines that start like a paragraph or a heading.
- later Reply: `readThreadSource` 357 of 403 ms and 412 of 449 ms of host time at 2 MB.
- tried: `thread-split.js --trial` at 500 kB, `thread-split-500k-trial.log` "fallbacks 0" (2 without). The other two proposals were not tried; the body says so.
- shared work: `planJsonMove` calls `planNewThread` (`src/core/comments/inFileMove.ts`), as a new comment does; "about 0.9 s" is the measured Save median (936 ms).

Not in the body: `debugger/part4.md` "Not shared 2", work on the comments file in the first reply (`reanchorThreads` about 0.12 s of the copy; the list recomputed after the update, probably not visible). It is small beside the three causes; see the last Wording line.

## D3 The three Wording lines of `verify.md` (a26241bb): pass

All three are posted as proposed: "the host part of a Save", "(`mystParse`)", "(mostly `compareDocumentPosition`, from the plan memory's overlap test)".

## Wording

Wording: Thread actions still over 500 ms: "We inferred the causes from a copy of the preview run outside VS Code" -> "We inferred which cases redraw, and the causes, from a copy of the preview run outside VS Code"
Wording: Thread actions still over 500 ms: "The longest of these cases also redraw the preview" -> "In their slow cases, the first reply and the deletion also redraw the preview"
Wording: Thread actions still over 500 ms: "The expected gains are estimates;" -> "The gains of these proposals are not measured;"
Wording: Thread actions still over 500 ms: "" -> "The first reply also locates the comments of the separate file again (about 0.1 s in the copy); no change is proposed for it."
