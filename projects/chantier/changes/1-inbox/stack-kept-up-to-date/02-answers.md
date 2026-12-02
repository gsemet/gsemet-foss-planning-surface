# Answers

Short name: `stack-upkeep`

0. stack-upkeep-Q0: **The owner's rule (2026-12-02, the request).** In a stack batch, with dynamic additions and intermediate merges: as soon as two PRs are ready they are stacked; the owner may merge that stack while deliveries go on; as soon as two other PRs are ready a stack driver starts and makes a new stack; a third PR that turns ready while a stack stands is added to it, with the existing tools. Not asked again.

1. stack-upkeep-Q1: **What counts as ready.** The owner left it to the Griller ("à toi de me dire ce qui est le plus optimal entre rebase trop souvent ou pas assez"), adding that when they remind the Chief of Staff, the stacks then get made well. Taken: a CR handed back `ready` with a PR counts, a draft PR included (in a stack batch a CR on another's branch is a draft by its place), CI not required (the stack driver checks it): today's `forming` rule. To bound the rebases, a CR that turns ready while a stack driver runs is passed to that driver as a note (no second driver, no extra restack); a new driver starts only when none runs. The owner's remark means the missing piece is the reminder reaching the steering session, not the stack driver's work.
