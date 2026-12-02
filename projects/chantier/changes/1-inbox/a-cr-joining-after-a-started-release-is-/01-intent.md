# Intent

A CR that joins a batch after its release CR has started is held behind the release, and nothing lets the owner put it before.

Seen in batch-33 (2026-12-02): CR-549 (the T3 Code eval port) joined after CR-524 (release v0.16.0) had started. CR-524 was blocked on the owner's approval, with no PR, no pushed branch and no approval. The record read "PR in draft ... do not merge: waits for CR-524" although the forge showed the PR mergeable with CI green, and the owner's plan wanted CR-549 merged before the release. `order after CR-524 --add CR-549` was refused ("has started"), `order hold CR-524` was refused ("the release stays above the CRs it waits for"). The only routes left were `order drop` of the owner's release CR, or merging despite the warning (which the Foreman checked in the code to be harmless).

What the owner wants: in a factory batch the owner can add a CR at any time and decide what the release waits for, without dropping the release, as long as the release has done nothing irreversible.
