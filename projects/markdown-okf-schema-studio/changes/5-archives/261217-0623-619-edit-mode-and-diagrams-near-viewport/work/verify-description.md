# Description pass CR-619, PR 722

Head: 4b7f9274a1dc891e8ac36cd06fdd82dc710fbf59 (gh pr view 722: headRefOid equal; body read from the forge)

- Renders: summary, mermaid flowchart, table, bullets, checklist; no image, no STALE mark, no empty section. OK.
- Diff match (git diff origin/main...HEAD at head): handleZone.ts and elementsWithin.ts present; applyEditMode no longer calls the page-wide table/list/insert refreshes, blankLines.refresh kept (editMode.ts); exportContent.ts adds the handle attributes; blockEditor/mappedBlocks/blockSelectionView changed; footnote out-of-order branch in mappedBlocks.ts line 147; EDIT-138..140 added (req_lifecycle proposed), EDIT-020 and StRS EDIT-007 changed; CHANGELOG one perf line, no figure. syncLinkFollowHints, setFrontmatterEditCells, blankLines.refresh page-wide in editMode.ts; markWideTables unchanged (scrollCore.ts). OK.
- Proof: tests 2 of 5 red on base, green at head, guards green on both (verify.md claims 1-3, judged at 4b7f927); CI checks at head pass (gh pr checks 722, run 49952336750), heavy run 49952365696 per notes; just check note at 4b7f927; Review: log "r4 inspector approved at 6eafad8" and "committed as 4b7f9274". OK.
- Gaps: no speed or memory figure claimed, Known gaps says so (first bullet) and lists campaign steps not run. OK.
- No decision invented, no issue line needed, no internal reference in the body.

Wording: Known gaps: "with the stop rule of the specification" -> "with the stop rule of the change specification (name it or link it)"
Wording: Blast radius: "Grade: **2**." -> "Grade: **2** (name the scale it is on)"
Wording: Test plan: "(verified at 4b7f927)" -> "(verified at 4b7f927 by running them on the base and at the head)"
Note: CHANGELOG line ends "(CR-619)" where sibling lines cite a PR number: "(CR-619)" -> "(#722)".

Result: description VERIFIED.
