# Save is slow when comment threads are stored in the Markdown

Save on a 2 MB document takes 4.6 to 6.1 s when the threads are stored in the Markdown itself.

Found by CR-663 (work/pr-body.md), not fixed there: one scan of the whole source per thread. CR-665's specification names `textBetween` as scanning the whole source again for each ordinary anchored thread without a target (not measured); check whether it is the same cause. CR-665 changes the same area.

The owner, 2026-12-23: fix it tonight with identical output, no visible change.
