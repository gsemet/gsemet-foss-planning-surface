# Surface init: create the repository, migrate from .agents/changes

From `intake/request.md` and `02-answers.md` (Q1 to Q5). It builds on CR-679 (`init --project <surface>/projects/<name> [--remote <url>]`) and goes above it in the stack.

## Goal

Two starts that CR-679 leaves to the user become guided:

1. **A project with no repository.** `init` prints the commands that create the repository (private) and clone it. The agent runs them on the user's yes.
2. **A project already planned in its own `.agents/changes/`.** One command moves its whole plan to the surface. The folder then leaves the code repository through a PR.

## Today

Code paths are relative to `skills/chantier/scripts/cli/src/chantier/`. CR-679 is not merged yet: its behaviour is taken from its specification.

- With no remote, CR-679's `init` ends with `left: no remote`: create one, then run `init` again with `--remote <url>`. It gives no command.
- Nothing moves a plan between the two planning modes. `FolderStore.move` (`store/folder.py`) moves a folder inside one planning folder only.
- The records in `5-archives/batches/` hold paths relative to the planning folder, so they stay true after a move.
- The next CR number comes from the folder names and `restored.json` (`next_cr_number`, `core/batch.py`). The next batch number comes from the records and `.batch-number` (`Repo.next_batch_number`, `core/repo.py`).

## What changes

### 1. `init`: the commands that create the repository

There is no `--create-repo` flag: the CLI only prints, so there is nothing to switch on.

When there is no remote and nothing sits at `checkout.yml`'s path, the `left: no remote` line gives these steps, in order:

1. `gh repo create <name> --private --add-readme`, where `<name>` is the project folder's name;
2. `git clone <the URL gh printed> "<checkout.yml's path>"`, with the real path;
3. `init` again with `--remote <the URL gh printed>`, which prints what is left, as CR-679 says.

- **Why `--add-readme`:** an empty repository has no commit, so its default branch cannot be read and no worktree can be made from it.
- **Visibility:** private. The agent replaces `--private` with `--public` only on the user's word.
- **Owner:** without one, `gh` creates the repository in the logged-in account. The agent writes `<owner>/<name>` when the user names an organisation.
- **A local repository elsewhere:** CR-679's line about editing `repo:` and `worktrees:` stays beside these steps, so an existing local repository is not created twice.
- **A repository already at `checkout.yml`'s path, with no `origin`:** no creation command is printed. The line stays as CR-679 wrote it.

The CLI runs none of these commands and makes no new use of the network.

### 2. `init`: a plan still in the code repository

When the surface's project holds no CR and the clone at `checkout.yml`'s path has CR folders or batch records in `.agents/changes/`, `init` adds a line: `left: <n> CRs still in <clone>/.agents/changes/: run migrate`, with the exact command. `init` moves nothing.

### 3. A new command: `migrate`

`$CHANTIER migrate [--yes]`, with `--project <surface>/projects/<name>`. The handler goes in a new module, `commands/migrate.py`, declared in `declare/`.

- **From:** `.agents/changes/` of the clone that `checkout.yml` names.
- **To:** the project's `changes/` in the surface.
- **Without `--yes`:** it checks everything, prints what would move and what would be deleted, and changes nothing.
- **With `--yes`:** it does the move. The Chief of Staff passes it only on the user's yes to that list.

#### What moves

| Content of `.agents/changes/` | What happens |
| --- | --- |
| Every CR folder of `1-inbox`, `2-backlog/P1`..`P4`, `3-ready`, `5-archives` and `6-trash` | moved whole, `work/` included, to the same place |
| `5-archives/batches/` | moved |
| `restored.json`, `.batch-number` | moved, so that no CR or batch number is given twice |
| `issues.json` | moved, so that the project keeps listening to its issues |
| Any other file or folder chantier does not know | moved to the same relative path and named in the output |
| This machine's state: `seat.json`, `STATUS.*`, the locks and gate run files, `.closing-*`, the journals (`forge-journal.jsonl`, `board-journal.jsonl`, `board-seen.jsonl`), `arrivals-told.json` | not moved; deleted with the folder |
| `.gitignore` | not moved: the CLI keeps its own in the target |
| A link (symlink or junction) | not followed and not moved; one line names it, its target is untouched |

File contents are not rewritten. Links between CRs keep working, since the layout is the same. A relative link from a CR to a file of the code repository stops resolving.

#### When it refuses

Every check comes before any write, with or without `--yes`. The refusal names its cause and the way out.

| Case | Way out |
| --- | --- |
| The source has a batch, running or paused (`4-batch/batch.json`), or a CR folder left under `4-batch/` | end the batch and close it; for a leftover folder, the line names it |
| The target already has a CR, in any stage, trash included, or a trace of a batch | none by command: it merges nothing |
| A file that would move already exists in the target | the line names it |
| No `--project`, a missing project folder, no clone at `checkout.yml`'s path, or no CR and no batch record in the source | the line says which |
| The clone, or the surface's folder, is a linked worktree | name the main checkout |
| The planning sync is off or stopped | today's refusal of a published write (`plansync/lines.py`). CR-679's exception is for `init` alone |
| Something still writes in the source: a live Chantier Board or watcher of the code repository, or a CR with `work/specifying` | stop or end it, then run again. The command stops nothing (question 2) |
| Run through a profile (`chantier login`) | run it on the machine that holds both folders, as for `push` |

#### How it stays safe

- It holds the lifecycle locks of both planning folders during the move, so the planning sync never commits half of it.
- It works when the two repositories are on different drives.
- The source is deleted only once everything that moves is in the target. If a step fails before that, the source is whole, and the command removes what it had put in the target, so it can be run again.
- If only the deletion fails (on Windows, a folder held by a process), the plan is in the target. The command names what remains to delete by hand and does not report a complete success.

#### What it prints

The counts per stage, the names of the unknown entries, then the `left:` lines:

- **Publication:** the planning sync publishes the plan. Wait for `planning sync: synced` (`sync now`) before the removal's PR. The dry run says, before the yes, that content kept only on this machine until now will be published on the surface.
- **Removal:** when git tracks files of `.agents/changes/` in the clone, their number, and that the removal is to be committed on a branch and go through a PR. When git tracks none, it says that there is nothing to commit.
- **Declaration:** the `- planning:` line, when the instructions do not declare this surface yet. It reuses CR-679's text.

The CLI runs no git write. It reads `git ls-files` to count the tracked files.

### 4. Who does what

| Step | Who |
| --- | --- |
| Create the repository, clone it | the agent, on the user's yes, with the printed commands |
| Move the plan | `migrate --yes`, run by the agent on the user's yes to the dry run |
| Commit the removal and open its PR | the agent, on the user's yes, from a worktree of the clone on a branch of its own, never on the default branch. The same PR may carry the `- planning:` line |
| Merge that PR | the user |

Until that PR is merged and pulled, the clone's main checkout shows the tracked files as deleted. This is expected: nobody restores them, and a fast-forward pull then leaves the checkout clean.

### 5. Cards, docs and rules

- `skills/chantier/references/init.md`: the creation steps, and the migration (dry run, yes, `migrate --yes`, publication, removal PR, then the session goes on with `--project`).
- `skills/chantier/references/topics/session-start-surface.md`: a pointer line with CRs still in `.agents/changes/` leads to `migrate`.
- `skills/chantier/roles.yaml`: `migrate` among the Chief of Staff's commands.
- `docs/planning-modes.md`: a section on moving from in-project to a surface, and the creation steps in "Setting one up". `docs/use-cases.md`: the `chantier init` paragraph.
- `CONSTITUTION.md`, "The commands": a section `migrate`, in the index too. It names what the command reads, writes and deletes, including the one deletion outside the surface: the clone's `.agents/changes/`. CR-679's `init` section says that the creation commands are only printed. No forge or git exception is added.
- The "no setup" text gains the same deletion. It is in `AGENTS.md`, or in `CONSTITUTION.md` once CR-680 has landed.
- The byte figures of the card tests are raised if the text grows past them.

## Decisions

| Answer | Where |
| --- | --- |
| Q1: the agent creates and clones, `init` prints; private by default; no forge or git write in the CLI. Overrides CR-679's Q9 for this part | sections 1 and 4 |
| Q2: everything moves; `.agents/changes/` leaves the code repository through a PR | sections 3 and 4 |
| Q3: a CLI command, a mechanical move that a batch blocks | section 3 |
| Q4: a paused batch blocks too, and is closed first | section 3, refusals |
| Q5: refused when the surface already has CRs for the project; nothing is merged | section 3, refusals |
| Destination: batch-37, the running batch | above CR-679 |

## Out of scope

- The CLI running `gh repo create`, `git clone`, a commit or a PR.
- Merging two plans, moving some CRs only, or moving a plan back from a surface to a project.
- Rewriting links or texts inside the CRs, and removing `.agents/changes/` from git's history or from other branches.
- Creating the surface itself (`surface-getting-started`).
- The Chantier Board's pages and Chantier Web.

## Evidence

Tests call the CLI in-process on temporary repositories, parametrized, in a new `skills/chantier/scripts/cli/tests/test_migrate.py` and in CR-679's `test_surface_init.py`. No test uses the network or a real forge.

- **C1**: with no remote and nothing at `checkout.yml`'s path, `init` prints the creation command with `--private` and `--add-readme`, the clone command with the real path, and the `init --remote` step, in that order. It runs no `gh` and no `git clone`.
- **C2**: with a repository at that path and no `origin`, no creation command is printed. With a remote, the output is CR-679's.
- **C3**: the flags of the printed `gh repo create` are all in the installed `gh repo create --help`; the output is kept. No repository is created on the forge without the owner's yes.
- **C4**: `init` prints the `migrate` line when the clone holds CRs and the surface's project none. It does not print it when the project has CRs, nor for a clone whose `.agents/changes/` holds no CR and no batch record.
- **C5**: `migrate` without `--yes` lists what moves and what is deleted, and changes no byte in either repository.
- **C6**: `migrate --yes`, on a source with CRs in each stage, the trash, batch records, `restored.json`, `.batch-number`, `issues.json` and an unknown file: each is in the target at the same relative path, byte for byte. The source folder is gone, and this machine's state files are not in the target.
- **C7**: after the move, `validate` reports no error that the source did not have, and the next CR and batch numbers are those the source would have given.
- **C8**: a running batch and a paused batch each refuse, with nothing written. Once the batch is closed, the same command passes.
- **C9**: a target with one CR refuses with nothing written, for the inbox, the archives and the trash. A target holding only what `init` creates is accepted.
- **C10**: every other row of the refusal table refuses with nothing written, and its text gives the way out.
- **C11**: a failure injected during the move leaves the source unchanged byte for byte and no CR in the target, and a second run passes. A failure injected in the deletion leaves the plan whole in the target, names what remains and does not report a complete success.
- **C12**: the move passes when a rename between the two folders is impossible (another drive, simulated). A link in a CR folder is named, and its target is untouched.
- **C13**: with tracked files, the output gives their number and the PR step, and the CLI has made no commit, branch or index change in the clone. With an ignored or untracked folder, it says that there is nothing to commit.
- **C14**: a real run on temporary local repositories, never the owner's, with a bare repository as the remote: `migrate`, `migrate --yes`, the removal committed on a branch and merged, then a fast-forward pull. The main checkout ends clean and without `.agents/changes/`. The outputs are kept, with no user name or home folder in them.
- **C15**: `init.md`, `session-start-surface.md`, `CONSTITUTION.md` and the "no setup" text, read at the head under test, describe the commands as they behave.

Gates: the CR changes the CLI and cards, so it owes the long gate: the `just scenario (ubuntu-latest)` job green at the PR's head, and the local Windows `scenario` run as `AGENTS.md` asks for a stack.

## Questions for the Chief of Staff

The specification is written on the recommendation of each.

1. **GitLab.** The request names `gh repo create` only. Recommended: print the creation command for GitHub alone; on GitLab the user creates the project, then runs `init --remote <url>`. The `glab` form could not be checked here, as `glab` is not installed.
2. **Refusing while something still writes in the old folder.** The answers name two refusals: a batch, and a target with CRs. Recommended: also refuse while a Chantier Board or a watcher of the code repository runs, or while a specification is being written there. Otherwise that process could recreate `.agents/changes/`, or lose its text. The cost is that the user closes the old session and its board first.
