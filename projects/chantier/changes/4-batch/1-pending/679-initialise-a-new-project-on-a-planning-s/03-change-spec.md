# Initialise a new project on a planning surface

From `intake/request.md`, `01-intent.md` and `02-answers.md`.

**Scope, confirmed by the owner on 2026-12-24 (Q13, Q14).** The owner accepted the reduced scope: creating the repository (Q5, Q9, Q10) and migrating a project from `.agents/changes/` (Q7) are each their own CR if still wanted, and the agent, not the CLI, runs the clone (Q9). They are listed under "Answers set aside".

## Goal

One command starts a project on a planning surface, and says what is still missing:

`$CHANTIER init --project <surface>/projects/<name> [--remote <url>]`

Run again on a half-initialised project, it completes what is missing and overwrites nothing. The Chief of Staff's tour asks its questions after it.

## Today

Code paths are relative to `skills/chantier/scripts/cli/src/chantier/`.

- `Repo._external` (`core/repo.py`) refuses a project folder that does not exist: `no project folder … in a planning surface`.
- `init` (`commands/intake.py`) creates the eight stage folders and the planning folder's `.gitignore`, nothing else. In a surface it refuses while the planning sync is not running.
- `project.md`, `checkout.yml`, `chantier.yaml`, the clone, the `- planning:` line and the surface README's row are made by hand. In the owner's surface, `mcp-router` has neither `project.md` nor `checkout.yml`, and `agentic-planning-surface` has no `checkout.yml`.

## What changes

### 1. The command

`init` gains `--remote <url>` (`declare/intake.py`), and its help text there, "changes nothing else", is corrected. The surface part goes in a new module, `commands/surface_init.py`. Without a surface, `init` keeps its behaviour and its output; `--remote` there is a usage error (`EXIT_USAGE`).

- **A folder that does not exist** is accepted by `init` alone, when it is exactly `<git root>/projects/<name>`, `<name>` has the form the `- planning:` declaration accepts (`\w[\w.-]*`), and the git root is a main checkout. A bare name works as today. `projects/` is created when absent; the command then prints the git root it took as the surface, and refuses, writing nothing, when that root holds `.agents/changes/` (a code repository is not made a surface; Q18). Every other command keeps today's refusal.
- **Refusals come before any write.** The linked-worktree refusals stay.
- **The remote** is `--remote`, else the `origin` of the clone at `checkout.yml`'s path, else the URL on `project.md`'s `Remote:` line, else none. An http(s) URL that holds a user name or a password is refused, without printing it: `project.md` is published.
- **One reader of the `Remote:` line.** `Repo.missing_clone` (`core/repo.py`) takes the first word after `Remote:`, so on the form `init` writes, `[<owner>/<repo>](<url>)`, preflight would print `<owner>/<repo>](<url>)`. Both use one reader that gives the URL, of a link or a bare one.

### 2. What it creates

Each file is created only when absent, by an exclusive create, so an existing file is never overwritten.

| Path in `projects/<name>/` | Content |
| --- | --- |
| `project.md` | `# <name>`, a line to replace with the description, `## Repository` (`- Remote: [<owner>/<repo>](<url>)`, `` - Default branch: `<branch>`. ``, the link to `checkout.yml`, `- Archive in the PR: no`), `## Rules for changes` ("The project's own `AGENTS.md` rules every change.") |
| `checkout.yml` | `repo: ../../../<repository>/` and `worktrees: ../../../<repository>.worktrees/` |
| `chantier.yaml` | comments only: what the file is for, and that `/chantier:configure` fills it. No key, so the shipped defaults apply. Not created when a `chantier.yml` exists |
| `changes/` | the eight stage folders and the `.gitignore`, as today |

- `<repository>` is the repository's name in the remote, else the project folder's name.
- When `checkout.yml` is absent and a clone already sits at the default `.repo`, the file says `repo: .repo/` and `worktrees: .worktrees/`, so the clone in use does not change.
- The default branch comes from one `git ls-remote --symref <url> HEAD`, bounded in time and never prompting. When it cannot be read, or there is no remote, the line says that it is to be filled in. No branch is guessed.

### 3. What it prints

One line per path, `created` or `exists` as today, plus:

- `differs <path>: <what it says>, <what was found>`: `checkout.yml` points at a repository whose `origin` is not the remote; `project.md` names another remote or default branch, or still holds the lines `init` wrote as "to be filled in" for a remote or a branch that is known now (Q16). URLs are compared with `normalize_origin`, so https and ssh forms are equal. The file is left as it is and the exit code stays 0.
- `propose <file>:` then the exact text, for two files the command never writes:
  - the code repository's instructions: `- planning: <the surface's origin>, projects/<name>` for the `## chantier` section, unless they already declare this surface. The declaration reader of `commands/declared_surface.py` is reused, not copied. With no `origin` on the surface, the line says that one is needed;
  - the surface's `README.md`: `| [<name>](projects/<name>/project.md) | <description> |`, unless the README already links to the project.

### 4. The final check

The command ends with one `left:` line per missing thing, each with what to do, or `left: nothing`. No `left:` line changes the exit code.

| Missing | The line gives |
| --- | --- |
| no remote | create one, then run `init` again with `--remote <url>`; the later run leaves `project.md` as it is and prints `differs` with the exact lines to put, which the agent writes on the user's yes (Q16) |
| nothing at `checkout.yml`'s path, with no remote | edit `repo:` and `worktrees:` there (Q19) |
| remote unreachable | git's message, on one line |
| clone missing | the exact `git clone <url> "<path>"`, to run on the user's yes |
| no long gate command | the clone's root `chantier.yaml` has no `long_gate.commands`; `help init-checks`. Read only when the clone is there, with `load_long_gate` |
| planning sync not running | what was written is not published until a Chantier Board starts |
| `gh` or `glab` absent or not logged in | the login command, for a remote on GitHub or GitLab only (`gh auth status --hostname <host>`; the `glab` form is not proved here, and C12 runs `gh` only) |

The starting cases of Q2 that remain:

| Case | Result |
| --- | --- |
| Repository on the forge | files filled from the remote, `left: clone missing` until it is cloned |
| Local repository, no remote | files created, `left: no remote`; where the repository sits is not learned: the `left:` line for `checkout.yml`'s path says to edit it (Q19) |
| Pure idea, nothing exists | files created so that planning can start, `left: no remote` |

### 5. With the planning sync off

`init` on a surface no longer refuses when the planning sync is off or stopped. It writes on this machine and prints the existing "written on this machine, not published" line (`plansync/lines.py`). `init` needs no `--unpublished` flag. The permission covers only the paths `init` creates; every other published write is refused as today. The text `REFUSED` in `plansync/lines.py`, which `status` and `seat` print while no planning sync runs, names `init` beside the inbox and the backlog.

### 6. Who does what

The CLI writes only inside `projects/<name>/`. It runs no git write, no clone and no forge write. The Chief of Staff, on the user's yes to each, runs the printed `git clone`, and writes the `- planning:` line and the README row. The planning sync does not publish the surface's `README.md`: the agent writes the row on the user's yes and the user commits it, the planning sync then pushing that commit (Q17). The Chief of Staff commits nothing; its card and P18 stay as they are.

Finding the project's gates stays the agent's work, as `init.md` and `help init-checks` already say. `init` does not read the justfile, `package.json` or Makefile, and proposes no gate line (Q15).

### 7. Cards, docs and rules

- `skills/chantier/references/init.md`: section 1 (the new form, `created`, `exists`, `differs`, `propose`, `left:`; "it writes neither `project.md` nor `checkout.yml`" goes away), the introduction, which says the tour writes only stage folders, and section 5 (go through the `propose` and `left:` lines with the user).
- The texts that say that with no planning sync only the inbox and backlog are written, each under `--unpublished`, gain the `init` exception: `chief-of-staff.md` (the "record nothing" line), `topics/planning-sync.md`, `docs/planning-folder.md`, `docs/planning-modes.md` (its planning sync section, and "What stays local, what is pushed": "chantier writes nothing to the surface"), `docs/protective-rules.md` (P18) and `docs/use-cases.md`.
- `docs/planning-modes.md`, "Setting one up" (rewritten in place here; `surface-getting-started` moves these steps to its own page when it is specified again) and "Pointing a project to its surface" ("You write the line"); `docs/use-cases.md`, the `chantier init` paragraph.
- `CONSTITUTION.md`, "The commands": a section `init`, in the index too, naming the files it writes, its write with no planning sync, and its two reads that use the network (`git ls-remote`, the forge tool's login status).
- `AGENTS.md`, "no setup" bullet: the same network use and the three files. The CR `shorter-agents-md` moves that bullet's detail to `CONSTITUTION.md`: if it lands first, the text goes where it put the detail. CR-675, in progress in batch-37, edits the same bullet: a rebase keeps both.
- The byte figures of `test_help_topics.py` are raised if the card text grows past them.

## Decisions

| Answer | Where |
| --- | --- |
| Q1 entry point | sections 1 and 6 |
| Q2 starting cases | section 4 for the first three; the fourth is set aside |
| Q3 what it creates or proposes | sections 2, 3 and 6 |
| Q4 final check | section 4 |
| Q6 re-running | sections 2 and 3 |
| Q8 planning sync off | section 5 |
| Q11, Q12 destination | batch-37, the running batch |
| Q13, Q14 scope cuts, the agent clones | "Answers set aside" |
| Mechanics review, gates proposed at init (Q15) | section 6: the tour proposes them; `init` only reports `left: no long gate command` |
| Q16 to Q19 (spec critic's points) | sections 1, 3, 4 and 6 |

### Answers set aside

Set aside by the owner's own word (Q13, Q14):

- **Q5, Q9, Q10**: `--create-repo`, with the CLI running `gh repo create` (private by default) and `git clone`. Instead, the user creates the repository, and the agent runs the printed clone command on the user's yes.
- **Q7**: moving the CRs of a project tracked in `.agents/changes/` to the surface, blocked by a running batch. Instead, nothing is moved.

## Out of scope

- Creating a repository on the forge, and the migration (Q13).
- Creating the surface itself, and the source of its default branch: `2-backlog/P2/surface-getting-started`.
- Repairing the existing projects of the owner's surface.
- The Chantier Board's pages and Chantier Web.

## Evidence

Tests call the CLI in-process on temporary surfaces, parametrized, in a new `skills/chantier/scripts/cli/tests/test_surface_init.py`. A local bare repository stands for the remote; the forge tool is a fake. No test uses the network.

- **C1**: on a folder that does not exist, with `--remote`, `init` creates `project.md`, `checkout.yml`, `chantier.yaml`, the eight stage folders and the `.gitignore`. The default branch is the remote's, tested with a name other than `main`.
- **C2**: `chantier validate` and `chantier playbook` accept the created project, `Repo.find` resolves the clone and worktrees to the expected paths, and `Archive in the PR` reads as no.
- **C3**: a second run changes no byte and prints `exists` for every path. A project holding only `changes/1-inbox` (as `mcp-router`) and one holding only `project.md` (as `agentic-planning-surface`) are completed, with their existing files unchanged byte for byte.
- **C4**: a `checkout.yml` whose clone has another `origin`, and a `project.md` naming another remote, print `differs`, stay unchanged and exit 0. The https and ssh forms of one remote print no `differs`.
- **C5**: with a clone already at `.repo` and no `checkout.yml`, the created file keeps pointing at it.
- **C6**: each row of section 4's first table prints its `left:` line, and a complete project prints `left: nothing`. With no remote, no branch is written as if it were known.
- **C7**: both `propose` texts are printed, neither file is changed, and each disappears once its text is in place. The proposed `- planning:` line, put in a project's `AGENTS.md`, is read back by the declaration reader.
- **C8**: with the planning sync off, then stopped, `init` writes and prints the "not published" line, while `triage … --ready` is still refused as today.
- **C9**: these are refused with nothing written: a path that is not `<git root>/projects/<name>`, an invalid name, a linked worktree of the surface, `--remote` with no surface, a URL holding credentials (which the output does not repeat), and a git root that holds `.agents/changes/` (Q18). A git root with neither `projects/` nor `.agents/changes/` is accepted: `projects/` is created and the output names the root. Another command on a missing project folder keeps today's refusal.
- **C10**: the existing `init` tests in `test_cli_runs.py`, `test_session_folder.py` and `test_store_command_table.py` pass; in-project output is unchanged.
- **C11**: `init.md`, `CONSTITUTION.md` and `AGENTS.md`, read at the head under test, describe the files written and the network reads as the command makes them.
- **C12**: a real run on a temporary surface, never the owner's, with a public GitHub remote and the real `gh`: `init`, the printed `git clone`, then `init` again. The two outputs are kept, with no user name or home folder in them.
- **C13**: a project created with no remote, then `init` again with `--remote`: `project.md` is unchanged byte for byte, and `differs` prints the exact `Remote:` and `Default branch:` lines to put (Q16). Once they are in place, a third run prints no `differs`.
- **C14**: with the created `project.md` and no clone, preflight's missing-clone line gives the remote's URL alone, and a bare URL on the `Remote:` line still reads as today.
- **C15**: with the planning sync off, the `planning sync:` line names `init` among the writes that are not refused.

Gates: the CR changes the CLI and a card, so it owes the long gate: the `just scenario (ubuntu-latest)` job green at the PR's head, and the local Windows `scenario` run as `AGENTS.md` asks for the batch's mode. CR-659 and CR-661, which it must sit above, are both done in batch-37.

## Questions for the Chief of Staff

None open: the owner's answers of 2026-12-24 (Q13 to Q19) settle every point.
