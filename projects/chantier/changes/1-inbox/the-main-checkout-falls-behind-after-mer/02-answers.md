# Answers

Short name: `main-checkout-lag`

Decided by the Chief of Staff with cautious defaults ("Stop les questions"), taken for the owner, 2026-12-02.

1. main-checkout-lag-Q1: **What is wanted.** A: a lag of the main checkout behind its remote's default branch is never silent. `status` prints one line `main checkout: <n> behind <remote>/<default>` (nothing when level or when it cannot be read), in the dev mode and for a project whose main checkout the CLI can name; the steering session sees it at every `status`.
2. main-checkout-lag-Q2: **The step after a merge.** A: the card's step stays a convenience and still skips with no workaround, but a skip is no longer silent: the session notes `main checkout: not fast-forwarded: <why>` as the card already says, and the card says that a skip with no why is itself a defect. The card names the rule that stops the step as the project's own "during an eval" only while an eval runs, not otherwise.
3. main-checkout-lag-Q3: **Does the CLI fast-forward by itself.** A: no. The CLI keeps its git exceptions as AGENTS.md lists them; the fix is the reading and the card, so no new git write.
4. main-checkout-lag-Q4: **Study first.** A: the writer reads the batch's record and the cards to find why the step was not run in batch-33, and states the finding in the specification as a fact with its source, or as unknown.
5. main-checkout-lag-Q5: **Scope.** A: `status`'s lines, the `main-checkout` topic and the Foreman and Chief of Staff cards, and tests. No change to what a merge records.

Grilled enough: by default (the owner said to stop the questions).

Destination: running batch batch-33.
