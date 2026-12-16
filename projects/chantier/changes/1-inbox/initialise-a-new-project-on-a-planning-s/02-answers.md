# Answers

Grill of 2026-12-16 (in French, recorded in English). Theme: initialising a new project on a planning surface.

## Findings read before asking

- `chantier init --project <surface>/projects/<name>` refuses when the project folder does not exist ("no project folder … in a planning surface"); it only creates the eight stage folders (and the `.gitignore`). `project.md`, `checkout.yml`, the clone of the code repository and the project's `- planning:` line in its `AGENTS.md` are written by hand.
- A surface's project is recognised by `projects/<name>/checkout.yml` or `projects/<name>/changes/`; `mcp-router` in the user's surface has only `changes/1-inbox` (half initialised); `agentic-planning-surface` has `project.md` but no `checkout.yml`.
- The surface's README project table is by hand; there is no `chantier.yaml` written at init.

## Q1. Entry point

A CLI command (`chantier init --project <surface>/projects/<name> --remote <url>`) that creates the mechanical parts; the Chief of Staff asks the tour's questions after it.

## Q2. Starting cases (all four)

1. Code repository already on GitHub/GitLab.
2. Local repository with no remote.
3. A pure idea, nothing exists yet (planning before code, like `mcp-router`).
4. A project already tracked in `.agents/changes/` (migrate it to the surface).

## Q3. What the init creates or proposes (all four)

- `project.md` and `checkout.yml`, generated from the remote (name, default branch, `Archive in the PR` line).
- A project `chantier.yaml`.
- The clone of the code repository at `checkout.yml`'s path, on the user's yes.
- The `- planning:` line of the project's `AGENTS.md` and the row of the surface README's project table (text proposed, never written without a yes).

## Q4. After the creation

A check that says what is left to do: clone missing, remote unreachable, no long gate, planning sync, `gh` not logged in.
