# Answers

## Order (2026-12-17 23:30, the owner)

1. "Data-line périmée" chosen into the batch-15 stack, below the 1.18.0 release.

## Settled by the Griller

2. A bug fix, no behaviour choice: an edit always writes at the block's source line.
3. Reproduce in the Studio (a real window or the integration harness) before any fix. Not reproduced: no code change beyond a test that pins the path the Studio takes, and the report says why it cannot happen; the CR still closes.
4. Related work already merged: CR-632 and CR-614 (thread-only change delta), CR-633 (page touches only changed blocks, in progress): the writer checks whether CR-633 changes the records involved and orders this CR after it.

Destination: running batch-15, below the release. Spec critic: no.
