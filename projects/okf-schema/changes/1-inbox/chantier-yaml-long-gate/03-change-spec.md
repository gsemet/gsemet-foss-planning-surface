# chore: declare the long gate in chantier.yaml

Code described: `origin/main` ced5465. Decisions: `02-answers.md` (long-gate-yaml-Q1, Q2, Q3).
Short name: `long-gate-yaml`. Destination: running batch batch-02.

## Goal

The repository itself says which command is its long gate, the full check run before a pull
request. Today the root `chantier.yaml` that says so exists only as an untracked file in the
user's main checkout (written on 2026-11-25 on the user's yes). Once it is committed, every clone
has it.

It also ends a known nuisance: while the file is untracked there, a merged pull request that adds
or changes the root `chantier.yaml` stops the fast-forward of the main checkout, because git
refuses to overwrite an untracked file, even one with the same content.

## What changes

### One new file: `chantier.yaml`, at the repository root (Q1)

The file is committed as it is in the main checkout, three lines and nothing else:

```yaml
long_gate:
  commands:
    preflight: just preflight
```

- `preflight` is the gate's name, the one passed to `chantier gate <cr> preflight`.
- `just preflight` is its command: the existing `preflight` recipe of the `justfile`, which
  `AGENTS.md` already requires before a commit.
- Exact content: 53 bytes, two-space indentation, LF line endings, a final newline, no BOM, no
  comment, no other key. Its git blob is `9e242c6a4ba5a697ab678ca081d50394fdb30469`.

The file does not exist on `origin/main` and no ignore rule covers it, so a plain `git add` is
enough. In the CR's worktree, the Coder creates the file from the content above. The untracked copy
in the main checkout is not moved, edited or deleted.

`chantier.yaml` is the only path in the pull request's diff. `just preflight` may rewrite generated
files (`CHANGELOG.md`, examples, requirements); none of that goes in this CR.

### The pull request's description

`AGENTS.md` asks every change to review the six product surfaces and to say why a surface is
unaffected. Here all six are: the file configures how this repository is maintained, no code of
`okf-schema`, `okfkb` or `okfreq` reads it, and it is in neither the wheel nor the sdist include
lists of `pyproject.toml`. So no documentation, skill, scaffold, requirement, example or test
changes.

## At the merge: the local untracked copy (Q2, Q3)

No pull request content; steps for the people and sessions around the merge.

1. At the merge order, the Chief of Staff reminds the user that the main checkout holds an
   untracked `chantier.yaml`, to delete before merging.
2. The user deletes that copy themselves, then merges.
3. Nobody else deletes it: not the Chief of Staff, the Foreman, a Driver or any worker. No one
   moves it, stashes it or forces the fast-forward over it either.
4. The usual fast-forward of the main checkout then brings the committed file.

If the copy is still there after the merge, the fast-forward is refused and reported
(`main checkout: not fast-forwarded: untracked file in the way: chantier.yaml`). Nothing is
overwritten, and the deletion is still the user's.

### No wait for another CR's long gate (Q3)

`chantier gate` reads the gate's command from the main checkout, not from the CR's worktree. From
the deletion until the fast-forward, no long gate is named there, so a `chantier gate` started then,
for any CR, is refused (`gate <cr>: chantier.yaml names no long gate; ...`). A gate already running
or queued read its command when it started and is not affected.

The merge does not wait for this: the window is short. A gate refused in it is run again, the same
command, after the fast-forward. The refusal is not a failure of that CR's code. Writing a
`chantier.yaml` back to get around it would block the fast-forward again.

## Out of scope

- Any other key in `chantier.yaml`: `long_gate.parallel`, models, roles, limits.
- Any change to `AGENTS.md`, `CONTRIBUTING.md`, the `justfile`, `.gitignore` or CI.
- A new test or CI check on `chantier.yaml`.
- The planning surface's own configuration.

## Evidence

Each check reads the committed file at the head under test, never the main checkout's copy.
`<head>` is the pull request's head; run the commands in the CR's worktree.

1. `git diff --name-status origin/main...<head>` prints one line: `A` and `chantier.yaml`.
2. `git show <head>:chantier.yaml` prints exactly the three lines above.
3. `git rev-parse <head>:chantier.yaml` prints `9e242c6a4ba5a697ab678ca081d50394fdb30469`.
4. `just --show preflight`, at that head, prints the recipe: the declared command exists.
5. The long gate passes at that head: `chantier gate <cr> preflight`. This run takes the gate's
   name from the main checkout's copy, so it proves the project is green, not that the committed
   file is read. Checks 2 and 3 tie the two: same content.
6. The pull request's CI is green (`preflight` on Python 3.10 to 3.13, `cross-platform` on macOS
   and Windows).

Only after the merge and the fast-forward, in the main checkout:

7. `git ls-files chantier.yaml` prints `chantier.yaml`, and `git status --porcelain chantier.yaml`
   prints nothing.
8. `chantier playbook` names the gate `preflight` in its `long gate:` line, not
   `none named in chantier.yaml`.

Checks 7 and 8 cannot hold a hand-back: they depend on the user's deletion and merge.

## Questions for the Chief of Staff

None: the answers settle every point.
