# CR-675 description pass 3: VERIFIED

Head: 4a1f600250897e0157999ba131799065c336871e
PR: https://github.com/gsemet/chantier/pull/722 (ready for review), the description as posted.
open: none

Only the item the second pass failed and the change since its copy were judged.

## Fixed: the first bullet of "Autonomous decisions" (4a1f600)

Posted: "The command is added although four of the six per-project copies now repeat the shipped defaults (the other two differ in a few entries), so that the next shared list is not copied again."

True. Each of the six `projects/*/chantier.yaml` of the surface was compared by value with the worktree's `config/chantier.defaults.yml` at 4a1f600, under `hosts` (`uv run --no-sync --project <chantier> python -I -c ...`, `ruamel.yaml`):

    files 6, root chantier.yaml: none
    agentic-planning-surface     diffs 0
    markdown-okf-schema-studio   diffs 0
    mcp-router                   diffs 0
    print-family-photo           diffs 0
    chantier                     diffs 3: t3code escalation of coder, conflict-resolver, debugger
    okf-schema                   diffs 1: t3code coder.model

The same run shows no root `chantier.yaml` on the surface (the last bullet).

## The rest (4a1f600)

- Change since `work/scratch/pr-body.checked-2.md`: that one line only (`git diff --no-index`).
- Posted text: `gh pr view 722 --json body` equals `work/pr-body.md` (`diff`: rc 0, CR and blank lines aside).
- `headRefOid` and the worktree's `rev-parse HEAD` are 4a1f600; the PR is open, not a draft, `mergeStateStatus` CLEAN.
- CI: `gh pr checks 722`: all six jobs `pass`.
- Carried from 4a1f600 (first and second passes, text unchanged, same head): rendering, no image, Summary, Deliverables, Changes against the diff, Blast radius, the D2 bullet, Impacts, Known gaps, Test plan, Title, Grade, Internal references.
