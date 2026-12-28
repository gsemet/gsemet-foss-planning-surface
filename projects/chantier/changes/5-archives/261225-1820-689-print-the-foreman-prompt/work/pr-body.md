## Summary

The Chief of Staff composed the Foreman's start prompt by hand, copying facts that the Foreman's brief file already holds, and the cost eval showed it doing so wrongly. `brief foreman` now prints the whole prompt, which is passed to the Foreman unchanged, as for a Driver.

## Deliverables

- `brief foreman` with a batch prints, above `=== start`, the numbered first line, the session title and the line naming the brief file:

```text
chantier Foreman n°<n> of batch <batch>, for the Chief of Staff <session id>.
session title: [<code>] ⚙️ <Project> · Foreman (Batch <nn>)
Read <git folder>/chantier/briefs/<project>/<batch>/none-foreman.md whole, first.
```

- The Foreman's brief file gains the project's extra review steps and the cache warning, which the hand-written prompt carried and the file did not.
- The Foreman reads that file at its start and runs `brief` again only after a compaction.

No screenshot: the change is plain printed text, quoted above.

## Blast radius

The change touches how a Foreman is started and what `brief foreman`, `foreman set` and `open` print. It writes no new file format; a plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The brief file gains the review steps and the cache warning, so nothing the old prompt carried is lost.
- In direct mode the printed prompt holds the Foreman's title alone; the brief file keeps both titles.
- The first line's template is data in `roles.yaml`, and `brief` joins the Foreman's commands there, since its card runs it.
- The Foreman's part of `brief` moved to its own module, and its new tests to their own file, to keep files under the size limit.

## Known gaps

- The brief file's `Needs:` line for a Foreman has no test and prints only from a batch record edited by hand: `chantier.yaml` refuses `skills` and `tools` on that role, so no project setting produces it. The code of that line is unchanged.
- No real Foreman was started with the new prompt; the next cost eval is its first real run.

<details>
<summary>Details</summary>

## Changes

- `commands/brief.py`, new `commands/brief_foreman.py`: the printed prompt and the added facts. The seat's session id is read, so a Foreman running the command gets the Chief of Staff's id.
- `roles.yaml`, `roles_data.py`: the first line's template.
- `commands/seat.py`, `commands/opening.py`: the lines printed by `foreman set` and `open`.
- `references/topics/foreman-start.md` (step 4), `references/foreman.md`, `references/concepts.md`: the cards. `foreman-start.md` goes from 3151 to 2761 bytes.
- `CONSTITUTION.md` and `evals/claude-planted/RUNBOOK.md`.

## Impacts

The Chief of Staff passes one command's output instead of composing a prompt. The Foreman makes one `brief` call fewer at its start.

## Test plan

- [x] New or changed tests (they fail on the previous code): run on the base before the restack with the head's test files, 13 cases fail and 73 pass
- [x] Local gates at `da23d6f`: the local Windows `scenario` run passed
- [x] Evidence: captured before the restack onto the stack (before on the old base, after on the then head), the output the CLI printed at each compared, on a throwaway project
- [x] Review: approved at `da23d6f` (the conflict resolution inspected, then carried by clean restacks)
- [x] Verified at `da23d6f`
- [x] CI green at `da23d6f`

</details>

## Internal references

CR-689 (batch-37), following CR-665.
