# A CR joining after a started release is not held behind it

The owner, 2026-12-02: after the flow blocked tonight, « Il faut peut-être le corriger avant la release ».

A CR that joins a batch after its release CR has started is held behind the release, and nothing lets the owner put it before. Seen in batch-33: CR-549 joined after CR-524 (release v0.16.0) had started (blocked on the owner's approval, no PR, no push). The record read "PR in draft … do not merge: waits for CR-524" although the forge showed the PR mergeable and CI green. The owner's plan wanted CR-549 merged before the release. `order after CR-524 --add CR-549` was refused ("has started"), `order hold CR-524` was refused ("the release stays above the CRs it waits for"), and the only route left was `order drop` of the owner's release CR or merging despite the warning.
