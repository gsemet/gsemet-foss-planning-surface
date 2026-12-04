# CR-554 description pass

Head: 8f063e411fdf66f89cd288b07b8ab71e66342ed7

Scope: the PR description as posted, alone (`gh pr view 538 --repo gsemet/chantier --json body,headRefOid` → head `8f063e411fdf66f89cd288b07b8ab71e66342ed7`), checked against `work/verify.md` (VERIFIED at this head), the CR's log notes (brief facts) and the forge's checks recorded there. Nothing rerun.

## Backed claims (at 8f063e4)

- Summary and Deliverables table (under 30 min nothing; 30 min Foreman tail; direct tail; one more line for a CR joining, a told CR never the reason; Foreman's watcher, stack driver, paused, parallel: nothing): verify.md claims 1 to 6 and 11 (unit rows `29 minutes`, `30 minutes`, `a third CR`, `direct mode`, `the Foreman's watcher`, `a stack driver`, `a paused batch`, `a parallel batch`).
- Impactful choices: held in memory, nothing recorded: claim 7 (hashes identical); the Chief of Staff's watcher only: claim 3; the existing 10 s read: claim 10 and `board/seats.py:12` `SEAT_CHECK_S = 10` (read, not run); one `overdue_words` shared with `status`: claim 5.
- Mermaid names (`hub/watch.py`, `hub/watch_stack.py`, `Look`, `stack_upkeep.py`, `overdue_words`, `hub/watch_lines.py`, `STACK_OVERDUE`): match the Changes list and claims 9 and 10.
- Blast radius 1, idle-end tests pin the move: claim 10.
- Test plan: local gates `just check` 3510 passed and `just eval-dry-run` 31 of 31 at 8f063e4: log notes "before first push at 8f063e4"; evidence item: claims 1 to 7; review approved at 8a74b97 committed as b3eb387: log notes; long gate passed at 8f063e4 on Windows: claim 12 (`work/gates/20261202-204239.log`, first line names the head, `result: pass`); CI green: claim 12 and the log's CI note.
- Known gaps: honest; the failed first long-gate run and its rerun match the log notes and claim 12; the in-memory told set, the watcher-less host and the forge-side take are real limits of the design described.
- Rendering: sections in order, fold with blank lines, nothing after `</details>`; no image; no username or home folder in the body.

## Failures

1. **A role as the doer of work outside Internal references.** Known gaps, last bullet of the gate race: "It is a race for the Chief of Staff to file." The Chief of Staff is a product term of this change elsewhere (its watcher), but here it names who does work (pr-template rule: "no chantier role ... as the one who did the work"). Fix: "It is a race left to file as its own change." or move the attribution to Internal references.
2. **Internal references in the body.** Test plan: "(`work/verify.md`)" (a CR work file) and "(the round's worktree, committed as `b3eb387`, rebased as `8f063e4`)" (a round); Autonomous decisions: "the list entry the plan named" (the round's plan) and "the `-p2` page set is joined" (an internal page split). The template puts work files, rounds and such in Internal references only. Fix: drop or reword ("approved at `8a74b97`, the same patch as `8f063e4`"), move `work/verify.md` to Internal references.

Note (not counted as a failure): "New or changed tests (they fail on the previous code)": `test_watch_stack.py` imports `hub/watch_stack.py`, absent on the base, so it fails there by construction; the scenario's section 16d failing on the base is not shown in verify.md, but it waits for a line the base never prints. Listing `test_watch_stream.py` "unchanged" under new or changed tests reads oddly; claim 10 proves it unchanged.

NOT VERIFIED
