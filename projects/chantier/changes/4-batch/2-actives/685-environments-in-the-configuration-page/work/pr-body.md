## Summary

The machines that can run Drivers were described by editing the planning surface's `chantier.yaml` by hand. Chantier Web's Configuration page now describes them too: add, change, remove, and say which one runs the Board. Both ways write the same `environments` list.

## Deliverables

- An "Environments" section under "Settings", after "All projects", with one row per machine (Name, Tags, Slots, Note) and a "Runs the Board" mark.
- It goes through the page's dry run and Save bar; a refusal shows the hand-written file's words on the row concerned.
- The file's other keys and comments are kept, and untouched list entries stay byte for byte.

PC, before `7247439` and after `6dc4df2`:

![before PC](https://github.com/user-attachments/assets/93b3ff7c-3613-4a5d-bad2-bcde211e1248)
![after PC](https://github.com/user-attachments/assets/df39067a-b7b7-4d3c-a397-180bd449be77)

Phone, before `7247439` and after `6dc4df2`:

![before phone](https://github.com/user-attachments/assets/df1bd5b9-0414-44b8-99f0-704a368cff08)
![after phone](https://github.com/user-attachments/assets/60afa2c8-98e9-4a3f-b492-2b2e66b88b41)

## Blast radius

The change adds a write path to the planning surface's `chantier.yaml`; a plain `git revert` restores the previous page and API.

Grade: 2

## Autonomous decisions

- The page keeps its existing width; the visual reference draws the section wider.
- A changed or removed entry loses the comments inside it; a changed entry keeps the comments above it, a removed one (other than the first) loses those too.
- When the list in the file is already invalid, the section only says where to correct it and refuses changes, so a save cannot erase the user's entries.
- A wholly empty added row is not sent; an emptied row of the file is refused on its row.
- When the surface's file changed under a Save and project changes were pending too, or rows were edited while the Save ran, the edits are put on the new list, which is shown before anything is written; on the same field, the user's value wins, and a machine the user removed is kept if the other writer changed it. Otherwise the stale edits are dropped with a message, as for "All projects".
- What is done on the section while a Save is in flight stays on screen and is judged by a new dry run.
- A comment above the first entry heads the list and stays when that entry is removed and others remain.

## Known gaps

- The local Windows `scenario` run passed at `6f79c7e` (the head after the clean restack on #744), with some scenarios over their time budget. Earlier runs at 26ef49a timed out on a loaded machine or were stopped.
- After a stale or refused Save with an edit made meanwhile, the new dry run clears the Save's messages (the refusal and, with two files, "The project's changes are saved."). Only the Save bar shows what is still unsaved.
- Comments written inside an entry are lost when that entry changes or is removed.
- A comment after an empty list (`environments: []  # none yet`) is dropped when the first machine is added.
- If the Board mark is moved off a machine that another writer removed at the same time, the merged list brings that machine back. It is shown before anything is written.

<details>
<summary>Details</summary>

## Changes

- `config.get` gives and `config.put` takes `environments` (the whole list, or null) with the other surface keys, saved in one request.
- A new list writer (`playbook/edit_environments.py`) splices the file text.
- A save over a configuration file that is not UTF-8 is refused in words.
- One `config@1` journal line with the names only.
- English and French words, design notes, constitution and docs, and the `config` screenshots.

## Human decisions

- Per environment: a name, free tags, a number of slots and an optional sentence; chantier offers and guesses no tag.
- The section sits under "Settings", after "All projects".

## Impacts

A change counts from the next `take` and stops no Driver. A renamed machine must log in again under its new name.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `6dc4df2`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `7247439`, after at `6dc4df2`
- [x] Review: approved at `6dc4df2` (the reviewed changes, committed)
- [x] Verified at `6dc4df2`
- [x] CI green at `6f79c7e` (clean restack of `6dc4df2` on #744: the review and verification above carry over)

</details>

## Internal references

CR-685, "An Environments section in the Configuration page" (follows CR-683, now in main).
