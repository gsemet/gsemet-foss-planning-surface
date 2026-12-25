# CR-680 description pass: NOT VERIFIED

Head: 28e9ccbec5c730aff49abd9d834d987f547f8e70
Failed: D1 Impacts (a project rule refuses the body as posted)
Checked: the body of PR 804 as posted; full-pass proof in verify.md, not rewritten.
Wording: 6 lines, at the end.

## D1 Impacts: FAILED (28e9ccb)

- `.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": Impacts holds the before/after, "or one line "No visual change" with the reason. [...] the Verifier fails a body whose Impacts has neither."
- Posted Impacts, whole: "Readers of the review comments page see the new clips. No change to the extension. The videos were filmed on Windows only." No before/after, no "No visual change" line.
- Fix (replace that paragraph): "Readers of the review comments page see the new clips. No visual change in the extension: only documentation files change, and on that page each of the three GIFs is replaced by the new one shown above. The videos were filmed on Windows only."

## Claims that hold (28e9ccb)

- D2 Posted text: `gh pr view 804 --json body` equals `work/pr-body.md` and `work/scratch/pr-body.checked-1.md` (`diff -B`, no line); `headRefOid` is the SHA above, so no proof is left behind a moved head. No `STALE` mark.
- D3 Renders: GraphQL `bodyHTML` shows the headings, the table, three images, six video links, the lists and six task boxes. The nine GIF, MP4 and WebM addresses each answer 200, and the sha256 of each download equals the LFS oid at HEAD.
- D4 Matches the diff: Summary, table, lengths (13, 15.5, 23 s) and Changes agree with `git diff --stat origin/main...HEAD` (three clip folders and three alt texts) and with C1 to C5, C9, C10 of verify.md. `settings.md` and `settings-panel.svg` are deleted.
- D5 Stated facts: decimals `x="213.99"` (C1); scripted agent (C6); "about 4 s": frames of the discussion MP4 from 12.75 s at 4 per second show the whole timeline from about 13.75 s until the box covers it at about 18.5 s (`work/scratch/desc-links/discussions-change-window.png`); Save and Cancel under the caption: `comment-picture-frame/frames/framed.png`; "filmed on Windows only": each `clip.md` and the gate logs (`platform win32`).
- D6 Gates and boxes: `just check`, tree of a81cd9e equals tree of 28e9ccb (`git rev-parse <sha>^{tree}`: 705d3af9 twice); `just clip <clip> check` (C5). Review: `chantier log CR-680` has "r2 inspector approved at 8765e1ed", "committed as f4e41b5", and `git range-diff f4e41b5^..f4e41b5 28e9ccb^..28e9ccb` says `=`. CI: `gh pr checks 804`: every job passes or is skipping.
- D7 Gaps and decisions: verify.md has no `UNVERIFIED` claim and no accepted failed claim; no before/after file, so no missed pair; the two points accepted in `02-answers.md` are listed; the request names no `issue:`.
- D8 Look: the three GIFs are the files already looked at in the full pass at this head (same oid), not reopened as sheets. `framed.png` and the new timing sheet opened: no username, home folder or person's name; authors read `Reviewer` and `Agent`.

## Wording

Wording: Test plan: "[ ] New or changed tests: none; the existing site test of the clips on this page passes unchanged" -> "[x] New or changed tests: none; the existing site test of the clips on this page passes unchanged at 28e9ccb"
Wording: Test plan: "[ ] Requirements: no behaviour change" -> "[x] Requirements: no behaviour change (only documentation files differ at 28e9ccb)"
Wording: Test plan: "[ ] Changelog: no user-facing change in the extension" -> "[x] Changelog: no user-facing change in the extension (only documentation files differ at 28e9ccb)"
Wording: Test plan: "Local gates: `just check` on the same files as 28e9ccb (run before the last rebase), and `just clip <clip> check` for the three clips" -> "Local gates: `just clip <clip> check` passed at 28e9ccb for the three clips; `just check` passed on the same files before the last rebase"
Wording: Test plan: "Review: at 28e9ccb (carried from f4e41b5)" -> "Review: at 28e9ccb (carried from f4e41b5: the rebase left the patch identical)"
Wording: Autonomous decisions: "the scenario writes the file" -> "the script that films the clip writes the file"
