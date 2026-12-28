## Summary

Two starts on a planning surface were left to the user. A project with no repository got no command to create one. A project already planned in its own `.agents/changes/` had no way to move that plan to a surface. `init` now prints the creation commands, and a new `migrate` command moves the whole plan.

## Deliverables

- `init` with no remote and nothing at the checkout path prints, in order: `gh repo create <name> --private --add-readme`, the GitLab (`glab`) equivalent, `git clone`, then `init` again with `--remote`. The CLI only prints them.
- `init` says when the code repository still holds CRs or batch records while the surface's project holds none, with the `migrate` command to run.
- `migrate` checks and lists what would move and be deleted, and changes nothing. `migrate --yes` moves the plan to the surface, then deletes the code repository's `.agents/changes/`. The CLI makes no commit there: the removal goes through a PR.
- `migrate` refuses, before any write, while a batch is running or paused, the surface's project already has CRs, or a Chantier Board, watcher or specification writing is live on the old folder, among other cases.
- A file changed or added in the old folder while the move runs is kept there and named, and the command does not report success.
- `init` on a surface now refuses a link anywhere in the planning folder's layout, and names it.

No screenshot: the change is command output in plain text and documentation.

## Blast radius

`migrate` deletes a folder of the user's code repository. It does so only with `--yes` and once everything that moves is in the target. Reverting this PR removes the command; a plan already moved stays on the surface and is not moved back by any command.

Grade: 2

## Autonomous decisions

- `migrate` asks for `--project` even on a surface with one project, unlike other commands, because it deletes its source.
- `migrate` also refuses when `.agents` or `.agents/changes/` is itself a link.
- A git repository inside a CR folder (outside `work/scratch/`) is moved, and the output says it blocks the planning sync.

## Known gaps

- **UNVERIFIED:** the printed `glab repo create` command was not run (`glab` is not installed); its form comes from GitLab's documentation.
- **UNVERIFIED:** the printed `gh repo create` command was not run against GitHub; only its flags were checked against `gh repo create --help`.
- The move between two drives is simulated in tests, not run on a second drive.
- The whole flow (bare remote, removal merged, fast-forward pull) was run on temporary local repositories, not on a forge.
- A write landing between a file's last comparison and its removal would not be seen.
- If the process is killed while it deletes the old folder, a second run refuses without giving a way out; nothing is lost.
- The refusal for a linked surface worktree prints angle brackets around the path to pass; remove them when copying it.
- The local long gate ran on Windows; Linux is covered by CI, and macOS runs only after the merge.

<details>
<summary>Details</summary>

## Changes

- `commands/migrate.py` (new): the refusals and the closing lines.
- `lifecycle/plan_move.py` (new): the copy, rollback and deletion.
- `lifecycle/plan_survey.py` (new): what a planning folder holds, read from disk so that links are seen.
- `commands/surface_init.py`: the creation lines and the `run migrate` line.
- `store/folder.py`: the lock's file handling is reusable, so the source is locked without rewriting its `.gitignore`.
- Cards, `docs/planning-modes.md`, `docs/use-cases.md` and `CONSTITUTION.md` describe the commands.

## Human decisions

- The agent creates and clones the repository on the user's yes; private by default; the CLI makes no forge or git write.
- Everything moves, and `.agents/changes/` leaves the code repository through a PR.
- A paused batch blocks the move like a running one.
- The move is refused when the surface already has CRs for the project; nothing is merged.
- GitLab gets a creation command too.
- `migrate` refuses while a Board, a watcher or a specification writing is live on the code repository.

## Impacts

A new command, `migrate`, and new lines in `init`'s output. It is refused through a remote profile.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `0198b3a`: `just scenario` on Windows passed
- [x] Evidence: before at `1299304`, after at the first head of the change, carried to `0198b3a` by the restack: on the base, `init` with no remote prints no creation command and there is no `migrate`
- [x] Review: approved at `0198b3a` (restack with one conflict in test size figures)
- [x] Verified at `0198b3a`
- [x] CI green at `0198b3a`

</details>

## Internal references

CR-694 "Surface init: create the repository, migrate from .agents/changes", batch-37.
