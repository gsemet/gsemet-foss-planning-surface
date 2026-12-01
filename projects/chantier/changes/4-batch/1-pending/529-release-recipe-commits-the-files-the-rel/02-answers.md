# Answer 1 (the owner, 2026-12-01, in chat: "On grille tout ça et on empile pour cette nuit")

Grilled in the night's lot, restatement without objection: `just release` leaves the new file of the claims table untracked (`-am`), so the version commit is not main's head and `just tag` stops. CR-524 (v0.16.0) waits for this CR.

# Answer 2, release-Q1 (2026-12-01, the owner)

Who: A (recommended), the recipe. `just release` adds the files the release names itself; the version commit stays main's head and `just tag` passes.

Destination: running batch batch-33.

# Answer, defaults for the night (2026-12-01)

Chief of Staff's cautious defaults for the specification, on the owner's word « Stop les questions » (2026-12-01), from an advisor (Fable) that read the code at 5776b305; an open point takes the default, noted in the spec as taken for the owner. General rules for the batch's stack: a card sentence only where an old one becomes false; an AGENTS.md edit only where a rule becomes false; tests parametrized in existing files (the 30 s allowance of `just test`); a cause that stays unfound after a time-boxed look is said in Known gaps, and the rest ships.

Defaults: the recipe only. `just release` stages `docs/release-notes` and the version's claims file by name, never `git add -A`; no Release driver card change. The recipe refuses before the version bump when the claims file is missing (an early check, no fallback). Releases below 0.9.1 had no claims file: noted as a known gap, not handled. CR-524 waits for this CR whatever happens; if it blocks, the Release driver commits the claims file before `just release` (the request's own alternative).

# Answers to the spec-writer's two questions (2026-12-01, the Chief of Staff, cautious defaults for the owner)

1. A missing claims file: the recipe refuses before the version bump (an early check, no fallback), with a plain message.
2. Releases below 0.9.1 (no claims file): not handled; Known gaps.

# Answer to the spec-writer's last question (2026-12-01, the Chief of Staff, cautious default for the owner)

The early refusal stands: the `check-claims` subcommand and the `claims-file` recipe are in scope, so a missing claims file never leaves a version bump in the tree.

# Spec critic: three fixes to apply, no question (2026-12-01, the Chief of Staff)

Fixes the writer applies, once:
- Write the claims path inside double quotes like the commit line (`"evals/results/claims-v$(...).md"`), and have the structure test assert that form; do not claim it runs in both shells unless the repository proves it.
- The `evals/README.md` and `CONTRIBUTING.md` sentences, and the refusal message, say the claims file must exist in the release branch's tree (committed, or untracked there) when `just release` runs, not only in the main checkout.
- Delete the question that offers to drop the early check (the last answer settles it) and add that answer to the decisions list.
