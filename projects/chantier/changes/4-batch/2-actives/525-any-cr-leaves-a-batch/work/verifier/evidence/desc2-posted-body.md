## Summary

A batch could hold only one release, and a release could leave its batch only to the trash, even after it had pushed a tag, which then left the batch with nothing to show for it; unless it was thrown in the trash, a release that acted and could not finish kept its batch from closing. Any change request (CR) can now leave a batch on the user's word, a batch can hold several releases that run one at a time, and a release that did something irreversible stays until it is released or declared abandoned.

## Deliverables

What the user can now do:

| Command | Before | Now |
|---|---|---|
| `order add --release`, a second time | refused: "a batch has one" | accepted; releases run one at a time, in the order added |
| `order add` after the release started | refused | accepted; the CR goes to the next release |
| `order drop <release> --note ready` or `P1`..`P4` | refused: trash only | accepted, for release and fix CRs |
| `order drop <release> --note trash`, after a tag or a publication | accepted | refused: it stays |
| `order abandon <release> --note "<the user's words>"` | not a command | a release that acted ends as `abandoned`, its done actions listed; the batch can close |
| `order after <release>` | refused | changes what it waits for, until it starts |
| `order grant <release> --note budget=<usd>` | sets the batch's budget | sets that release's own amount, for it and its fixes |

In a stack or a series each release now sits above what it waits for and below what it does not wait for, instead of always on top:

```mermaid
flowchart BT
  A[change A] --> R1[release 1<br/>waits for A] --> B[change B] --> R2[release 2<br/>waits for A, B, release 1]
```

A grant covers one release and its direct fixes only. In a stack the granted release PR stays a draft: the user merges what is under it, then the session that runs the batch turns it ready and merges it alone.

A release that leaves, or is abandoned, with its PR not merged, may still have its commits in the CRs stacked above it. Those CRs are marked and held:

```mermaid
sequenceDiagram
  participant U as user
  participant C as chantier
  participant A as agent working a CR above
  U->>C: order abandon (or order drop)
  C->>C: mark each started CR above the release
  C-->>U: they read "do not merge", and the route to clean them
  A->>A: rebase without the release's commits
  A->>C: ship
  C->>C: refuse a head that still holds one of those commits or a copy of its patch
  C-->>A: a clean head clears the mark
```

Records written by earlier versions keep working: the single batch-level grant is read for the release it names and written back unchanged until that grant changes.

## Blast radius

Grade: 3. It changes the batch record, the rails of irreversible release actions and the stack and series order, and every running batch reads the new code as soon as it is installed. A revert restores the old rules, but a record already holding several releases or an abandoned one would not fit them, and an earlier build no longer sees a grant once it has been changed; a board server still running an older build should be restarted, since it does not know the new status.

## Autonomous decisions

- `abandoned` is a status of its own, not a flag on a cancelled change, so nothing reads it as dropped.
- A change's place in a stack or series comes from what each release waits for, ended releases included, so the order does not move when a release finishes.
- The old batch-level grant is moved onto the release's entry only at its first change, so an untouched record is written back as it was.
- The note of where a change was filed from now records its kind, so a trashed release cannot come back as an ordinary change.
- "Held for its grant" applies in a stack only, because only there can another merge take the release PR with it; in a parallel or series batch a granted release keeps its readiness word and the line adds what the user is told.
- `order approve`, `grant`, `confirm` and `--fix-for` also refuse a release that is leaving the batch, since nothing given to it would survive.
- `order after` on a release keeps the ended entries of its list, which are history, and refuses removing an earlier release that has not ended, since releases run one at a time.
- A change that comes back without its former branch starts fresh, with no mark, since none of the release's commits are on a new branch.
- Marked changes are cleared bottom up: `ship` refuses one stacked over another that still holds the release's commits. Without this the upper one would lose its mark while those commits stayed in it. It departs from the specification's wording, which excuses every commit in the recorded head of the change below.
- On the web board the server sends each change's place and the page sorts by it, to keep one definition of the order; in French, the history now says "retirée" for a dropped change so that "abandonnée" means abandoned only.
- The terminal view gets no new code: it shows the record's own words, and it lists no ended change.
- The title is marked as a breaking change: a grant's budget no longer sets the batch's, and a release that acted can no longer go to the trash.

## Known gaps

- No screenshot of the pane from a real session.
- **UNVERIFIED:** that GitHub refuses to merge a draft PR, a native stack merge that would take one included. Keeping a granted release PR out of the user's stack merge relies on it; no fake forge refuses it. A trial on a real repository would close it.
- **UNVERIFIED:** the same on GitLab: a draft MR cannot be merged, and merging the MRs under it leaves it unmerged.
- The full end-to-end scenario was not run on Windows: only its `release`, `stack` and `gitlab` units ran there; the whole scenario is covered by the Linux pipeline job alone. A follow-up change runs it on `main` after the merge.
- A release commit rewritten while a conflict was resolved is another patch, and `ship`'s check does not see it.
- A change stacked over a marked one can still lose its mark while holding the release's commits, if an unmarked change between them was itself built on a still-marked one (placed there after the release left): its recorded head excuses those commits, as the specification words it. Narrowing which heads excuse a commit would close it.
- A release that comes back to the batch and sits under a marked change that it no longer waits for excuses none of its commits: `ship` refuses them, saying it left, while the chain check asks for its head, until its PR merges.
- Only a release's changes are held back this way: another change request that leaves a batch while others are stacked on it still leaves its commits in them. That is a separate change.
- An evaluation scorecard row and two runbooks say a release is not taken before its procedure is confirmed; the row, which the runbooks cite, names a check that does not exist. This was already so and is left as it is.
- `docs/release-process.md`, "Which batch", still says the version PR is on top of a stack and stays there when a change is inserted; this is no longer so for a change added after the release started.
- The role card of the Foreman (the agent session that steers a batch) now names `retro draft` without its `--epoch` number; run bare, the command is refused with the full form.
- Cosmetic: for a single marked change a CLI line reads "carry" instead of "carries", and one internal docstring still says a release waits for every other change.

<details>
<summary>Details</summary>

## Changes

- `core/releases.py`, `core/release_records.py`, `core/ended.py`: the releases of a batch read from the record, the grant, recorded actions, abandonment words and carry mark on each CR's entry, and one definition of "ended".
- `commands/orders_drop.py`, `commands/orders_abandon.py`, `commands/release.py`: leaving, abandoning, and the refusals of a release that acted, left or is abandoned.
- `commands/orders_release.py`, `commands/release_waits.py`, `commands/orders_after.py`: several releases, what each waits for, and the check that no CR ends up both under and over one.
- `commands/carries.py`, `commands/release_rail.py`: the mark, the cleaning route and what `ship` and `stack` refuse.
- `rails.py`, `rails_release.py`, `stacks.py`, `stack_chain.py`, `stack_words.py`: per-release rails, grant and budget, the order of a stack and a series, and the "do not merge" and held-draft words.
- `stack_parts.py`: one local long gate on the top of each part of a stack under a release.
- `status/`: restacks owed, the readiness question asked again when a release finishes, and the abandoned state.
- `forge_stack*.py`: each release checked at its place, on GitHub and GitLab.
- Web board: releases drawn at their place, the abandoned state, and their strings in English and French (PR and MR wordings).
- Role cards, help topics, docs, diagrams, the protective-rules table, the scenario and the tests.

## Human decisions

- Any change request, release and fix included, can leave a batch on request, to the ready list, the backlog or the trash; a batch can hold several releases.
- A release that did one irreversible action (a go that was answered, its PR merged, its publication declared, even if the action then failed; a fix's merge does not count) can no longer leave; on the user's explicit word it is declared abandoned and the batch can close.
- Abandoning is refused while an agent works the release; its approvals and grant lapse, its open fixes become ordinary changes, its PR is closed and its branch and worktree are kept, and the next release may run.
- The changes stacked above an abandoned release cannot be merged until its unmerged commits are out of them.
- A release that leaves loses its unused approvals, procedure confirmation and grant; its fixes stay and leave only on request; it comes back only as a release. While it is out, each fix is an ordinary change that the user merges, and it is that release's fix again if the release comes back.
- Releases run one at a time, in the order added; by default each waits for every other change, and the user can change that before it starts. A change added after a release started goes to the next one, and changes added after the user replaced a release's list still join it.
- A change never sits both under and over a release: such a removal or change of dependencies is refused, and an arriving change follows its dependency.
- While a release runs, a change it does not wait for reads "do not merge", and is proposed again when the release finishes.
- Each release has its own approvals, grant and budget amount; a grant needs that amount or the batch's budget, and the batch's budget still stops everything.
- In a series, a change placed above a release starts when that release is handed back ready (stated to the user with the answers, not asked).
- A grant covers a release and its direct fixes only: the user merges the stack under it, and the session that runs the batch merges the release alone, with no new right for a Driver (the agent that works one change). Open PRs above it do not stop that merge.
- In a stack, each part under a release has its own top change that runs the local long gate, under the stack waiver too; the user stays free to give other priorities.
- A release may not leave while an agent works it and its PR is open; one that leaves with changes stacked on it holds them until its commits are out.
- The web board is corrected in the same change.
- The local long gate is waived for this change.

## Impacts

Users of a batch see new refusals and new lines about releases; the web board draws each release at its place and shows abandoned ones as ended. Agents follow the updated cards and help topics. The CR board pane counts and shows the new `abandoned` word.

## Test plan

- [x] New or changed tests at `00b7fed`: they pass; run on the source of `b600ec4`, each of the nine new test files fails (87 failed and 8 errors in the changed files), the cases that pass there expecting what the earlier code already did
- [x] Local gates at `00b7fed`, on Windows: `just check` passes (2958 passed, 19 skipped), `just eval-dry-run` passes (26 of 26 cases), `just mod` passes (119 pass, 0 fail)
- [x] Evidence: before at `b600ec4`, after at `00b7fed`, with the real CLI on scratch projects and on a copy of a running batch's records
- [x] Review: approved at `00b7fed`
- [x] Verified at `00b7fed`
- [x] CI green at `00b7fed`: `just check` (Linux, macOS, Windows), `just eval-dry-run` (Linux), `just scenario` (Linux)

## Internal references

- CR-525 any-cr-leaves-a-batch
- Work files: `work/coder/r1.md`, `work/coder/r2.md`, `work/investigator/investigation.md`, `work/verify.md`, `work/verifier/evidence/` (not uploaded: logs), `evidence/before-after-release.txt`.
- Follow-up for the local long gate: `long-gate-after-any-cr-leaves`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>

