# Answers

Short name: `release-waits-edit`

Decided by the Chief of Staff with cautious defaults ("Stop les questions"), taken for the owner, 2026-12-02.

1. release-waits-edit-Q1: **What is wanted.** A: while a release CR has done nothing that cannot be undone (no PR, no pushed branch, no approval, no procedure word, no grant spent), `order after <release> --add|--remove` works on it even when it has started; the refusal stays as today once it has acted. The reading "do not merge: waits for <release>" then follows the release's waits: a CR the release waits for is no longer held by it.
2. release-waits-edit-Q2: **A release that already acted.** A: refused as today, with the refusal naming what it did (PR, push, approval) and the routes left.
3. release-waits-edit-Q3: **`order hold` on a release.** A: unchanged (still refused); the fix is the edit of its waits.
4. release-waits-edit-Q4: **A CR that joins later.** A: `order add` of a CR in a batch whose release has not acted prints, in its line, that the release does not wait for it and the command that makes it wait (`order after <release> --add <cr>`). It does not add the wait by itself: the owner or the Chief of Staff decides.
5. release-waits-edit-Q5: **Scope.** A: the CLI's order commands, the reading `held_reason`, their cards and tests. No change to what a release does once it acts.

Grilled enough: by default (the owner said to stop the questions).

Destination: running batch batch-33.
