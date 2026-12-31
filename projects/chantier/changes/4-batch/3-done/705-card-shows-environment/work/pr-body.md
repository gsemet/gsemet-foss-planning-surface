## Summary

With a batch running on several machines, the Kanban did not say which change requests run elsewhere than on the Board's machine. A card now names that machine. The skill also gains a T3 Code guide to register a new machine, and the project's checks pass on a machine whose git answers in another language.

## Deliverables

- On the Kanban, a card whose change request runs on another machine shows its name at the bottom right, after the state icon and the cost, with a tooltip. A card with no name runs on the Board's machine. A long name is cut with an ellipsis. The compact view is unchanged.
- A new help topic, `add-machine`, walks a user through registering a machine on T3 Code, linking to T3 Code's documentation.
- A machine logged in to the Board is no longer told where the Board's clone, its worktrees, the planning surface and the plugin are: not in the `batch:` and `server:` lines of `status`, nor in a recorded error that `status` quotes. On the Board's machine the output does not change.
- A revoked read key of the Board is refused even when the new key is written within the same clock tick as the old one.

Before, at `78bc076`: no machine on the cards.

![Kanban before, at 78bc076: no machine on the cards](https://github.com/user-attachments/assets/4ce4bc3a-a3bd-4c7e-9077-bfd9da725979)

After, at `dbfd71f`: CR-142 runs on Laptop, CR-141 has a 64-character name cut with an ellipsis.

![Kanban after, at dbfd71f: CR-142 runs on Laptop, CR-141 has a 64-character name cut with an ellipsis](https://github.com/user-attachments/assets/cea59732-bf35-4477-a588-e966d1c8f1e1)

## Blast radius

Several features are touched (Board rows, web client, a help topic, the `batch:` status line, the Board's key file); a plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The new style and i18n strings live in a style sheet of their own and in the Batch page's string files, because the usual ones are at the file-size limit.
- A test failure that was not about git's language turned out to be a fault of the Board's key reload, and it is fixed here.
- A finished change request keeps its machine's name; the compact view does not show it.
- The Windows run of the `scenario` gate is not waived.

## Known gaps

- On a logged-in machine, the command of the `status` line about further arrivals names this machine's own copy and starts, but `watch` then stops (`--after` past the journal's end), as before this change: it reads the clone's own journal.
- On a logged-in machine, a folder of the Board's machine written inside a `file:///` address in a quoted error is not hidden.
- On a logged-in machine, only those four folders are hidden: another folder of the Board's machine quoted in an error (a file in its home folder, say) is still shown, and `status`'s refusals are not rewritten.
- **UNVERIFIED:** the card on a running Board that holds this change, and the machine's name staying recorded until the work is complete.
- The "Linked machines" label in the guide comes from the first set-up of a machine, not from a T3 Code page.
- Other caches of the CLI also detect a change by size and modification time, so a same-size write within one clock tick could go unseen there. They are left unchanged: outside this change's scope.

<details>
<summary>Details</summary>

## Changes

- `board/crs.py`: each row carries `environment`, the machine's name or `null`; documented in `docs/server-api.md`.
- `js/views/kanban-cards.js` and `css/components/card-machine.css`: the name on the card; `DESIGN.md` and `docs/chantier-web.md` say it.
- `references/topics/add-machine-t3code.md` and `topics.json`: the guide; lines in the remote-driver topic, the Chief of Staff card and `docs/configuring-a-project.md` lead to it.
- `status/ready_line.py`, `status/figures.py`: no floor path and no build path for a command from a logged-in machine.
- `status/away.py`: the clone, worktrees, planning surface and plugin folders that a `status` line quotes are hidden from it.
- `board/key.py`: a replaced key file is seen by its inode too.
- Tests no longer expect git's messages in English.

## Human decisions

- The machine shows at the card's bottom right, only when the change request runs elsewhere.
- T3 Code specific guidance leans on T3 Code's documentation and links to it.
- Choosing a machine by its load is out of scope.
- The checks' failures on a machine whose git does not answer in English are fixed in this same change.

## Impacts

Users see the machine on the Kanban and get a guide to add one. Developers on a machine with a non-English git can run the checks.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `dbfd71f`: full `just check` on a Linux machine with a French locale: 5468 passed, 75 skipped (the PR's CI is the pre-push gate)
- [x] Evidence: the Kanban before (`78bc076`) and after (`dbfd71f`), in Deliverables
- [x] Review: approved, committed as `dbfd71f`
- [x] Verified at `dbfd71f`
- [x] CI green at `dbfd71f`
- [x] `scenario` gate on Windows passed at `dbfd71f`

</details>

## Internal references

CR-705, batch 38.
