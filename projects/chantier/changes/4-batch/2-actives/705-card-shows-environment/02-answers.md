# Grill answers

## 2026-12-29

The user:

- The kanban card shows the machine at its bottom right only when the change request runs elsewhere than on the Board's machine.
- "profites en pour mettre des info sur comment aider les gens a enregistrer un nouvel env dans t3code, dans des fichiers speciale t3 code dans le skill. pour amener l'utilisateur. appuie toi au max sur la doc t3": the skill gains T3 Code specific text that walks a user through registering a new machine, leaning on T3 Code's own documentation and linking to it.
- This CR runs on `mediacenter`, to validate delegating to another environment. It is not brought back to the main machine on our own if that fails.

## What the first set-up of `mediacenter` showed, 2026-12-29 (material for the guide)

- A linked machine shows under "Linked machines" on T3 Code's Environments map; it is not an environment of the app until added there (pairing link from `t3 pair` on that machine).
- `claude` installed by its official installer lands in `~/.local/bin`, which the T3 Code background service's PATH does not hold: set the provider's binary path ("Command").
- Sign-ins (Claude, `gh`) are per Linux account: the one that runs T3 Code.
- The machine also needed `uv`, `gh`, `just`, a git identity, the chantier plugin, and `chantier login <private link> --environment <name> --project <id>`.
- `environments` in the surface's `chantier.yaml` describes it (name, tags, slots).

Sources: https://t3.codes/docs/remote-access, https://t3.codes/docs/install, https://t3.codes/docs/cli, https://t3.codes/docs/providers-claude

## Smoke test on mediacenter, 2026-12-29

- Plugin, remote board, gh, dry-run push, uv, just, subagents: pass.
- Failed until fixed: system node 12 (web tests) and git 2.30 (chantier needs 2.39): node 24 and git 2.56 were installed for the user account.
- A Driver on a Linux machine got a `floor:` path under the Windows main machine in `status`: check that a remote brief names no path of the Board machine.
- The guide lists these prerequisites (node, git >= 2.39).

## Grilled enough, 2026-12-29: yes

Allocation by machine load is out of scope.

Destination: running batch batch-38.

## The specification's questions, 2026-12-29, settled by the Chief of Staff

- Q1: a finished CR keeps its machine's name.
- Q2: the compact view does not show it.
- Q3: the Windows `scenario` run is not waived: it is run on the main (Windows) machine at the PR's head, by the steering session, before the CR is called ready to merge.
- Q4: the `floor:` path fix is part of this CR.

## Added to the CR, 2026-12-29

The user, on the 5 failures of `just check` on `mediacenter`: "fix le pbl dans la meme CR" (fix the problem in the same CR). See the specification, section 5 and C10.
