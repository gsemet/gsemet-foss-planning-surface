# CR-675 description pass 2: NOT VERIFIED

Head: 4a1f600250897e0157999ba131799065c336871e
PR: https://github.com/gsemet/chantier/pull/722 (draft), the description as posted.
Failed: "Autonomous decisions" says the per-project copies repeat the shipped defaults; two of the six do not.
open: the failed claim above

The D2 bullet, the item of the first pass, is fixed. Only the posted text was judged.

## Failed: a stated fact is false (4a1f600)

Posted: "The command is added although the per-project copies now repeat the shipped defaults, so that the next shared list is not copied again."

This sentence is the first `Wording` line of the first pass, which I wrote from the specification's D5 without checking it against the specification's own table or the files. The fault is that pass's, not the Driver's who applied it.

The specification ("Facts read on 2026-12-24") already says `okf-schema` and `chantier` differ. Read again in this pass: each `projects/*/chantier.yaml` of the surface compared by value with the worktree's `chantier.defaults.yml` at 4a1f600, every `hosts.<host>.roles.<role>.<key>` (`uv run --no-sync --project <chantier> python -I -c ...`):

    agentic-planning-surface     no difference
    markdown-okf-schema-studio   no difference
    mcp-router                   no difference
    print-family-photo           no difference
    chantier                     t3code escalation of coder, conflict-resolver, debugger: claude-opus-5-6 alone,
                                 shipped: claude-opus-5-6, gemini-4-neon, gpt-6.2-astra
    okf-schema                   t3code coder.model has a fourth entry, claude-opus-5-6

Fix, in "Autonomous decisions", the first sentence of the first bullet:

    The command is added although four of the six per-project copies now repeat the shipped defaults (the other two differ in a few entries), so that the next shared list is not copied again.

## The rest holds (4a1f600)

- D2: the new bullet matches `03-change-spec.md` D2 and the card's question 3 (`git diff origin/main...HEAD`, `references/configure.md`: "only with an external planning surface and something to change, once: this project (the recommendation), or all the surface's projects"). D1 to D5 are all listed.
- The second `Wording` line of the first pass is applied in "Impacts".
- Change since `work/scratch/pr-body.checked-1.md`: those three lines only (`git diff --no-index`).
- Posted text: `gh pr view 722 --json body` equals `work/pr-body.md` (`diff`: rc 0, CR and blank lines aside). `headRefOid` and the worktree's `rev-parse HEAD` are 4a1f600.
- CI: `gh pr checks 722`: all six jobs `pass`.
- Carried from 4a1f600 (first pass, text unchanged, same head): rendering, no image, Summary, Deliverables, Changes against the diff, Blast radius, Known gaps, Test plan, Title, Grade, Internal references.
