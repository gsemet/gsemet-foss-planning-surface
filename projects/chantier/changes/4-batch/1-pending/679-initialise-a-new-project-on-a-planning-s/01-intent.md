# Initialise a new project on a planning surface

## Intent

Today `chantier init --project <surface>/projects/<name>` refuses when the project folder does not exist, and when it runs it creates only the eight stage folders and the `.gitignore`. `project.md`, `checkout.yml`, the clone of the code repository, the project's `chantier.yaml` and the `- planning:` line of the project's `AGENTS.md` are written by hand, so a new project is easily left half initialised (as `mcp-router` is in the user's surface).

Make a CLI command the way to initialise a new project on a planning surface: `chantier init --project <surface>/projects/<name> [--remote <url>] [--create-repo]`, with the Chief of Staff's tour asking its questions after it.

## Behaviour

- The command accepts a project folder that does not exist yet. It creates the eight stage folders, the folder's `.gitignore`, `project.md` and `checkout.yml` (generated from the remote: name, default branch, the `Archive in the PR` line; default paths `../../../<name>/` and `../../../<name>.worktrees/`), and a project `chantier.yaml`.
- It clones the code repository at `checkout.yml`'s path, on the user's yes.
- It proposes, never writes without a yes, the project's `AGENTS.md` `- planning:` line and the row of the surface README's project table.
- Four starting cases: the repository already on the forge (clone it); a local repository with no remote (the final check says a remote is needed); nothing exists (`--create-repo` runs `gh repo create`, private by default, public only on the user's word, then clones); a project already tracked in `.agents/changes/` (the migration moves its CRs to the surface's `changes/`; a running batch blocks it).
- Re-running completes what is missing and never overwrites: it lists `created`, `exists` and `differs` (for example a `checkout.yml` that does not match the given remote).
- With the planning sync (the Board) not running, it writes locally, unpublished, says so, and the final check reminds it; the next Board publishes.
- It ends with a check that says what is left: clone missing, remote unreachable, no long gate, planning sync not running, `gh` not logged in.
- `--create-repo`'s `gh repo create` and `git clone` are run by the CLI itself, a named exception written in `CONSTITUTION.md` and, for the network use, in `AGENTS.md`'s "no setup" bullet.
