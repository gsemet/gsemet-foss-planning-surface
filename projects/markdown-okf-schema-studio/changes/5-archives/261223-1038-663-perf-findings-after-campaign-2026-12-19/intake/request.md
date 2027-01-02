# Three findings of the performance campaign of 2026-12-19 (CR-646, PR #751)

Source: `docs/performance/2026-12-19-performance-analysis.md` (measured commit 77a1f1ea, findings A, B and the compose box). Filed by the CoS for the next batch; none is fixed in 1.18.0 (the study fixes nothing).

1. Thread journey not measured (finding A): Reply, Resolve, Reopen and Delete failed in all six launches of the two mixed documents with "Resolve button outside the viewport". Cause unknown: the probe (scrolling the button into view) or the product. Find which, fix it, and measure the journey.
2. Saving a comment on a 2 MB document with threads reloads the whole page 2 or 3 times (8 reloads in 3 launches on the mix and on the `comments` variant, none without threads); Save 2.7 to 2.95 s against 0.7 to 0.8 s without threads (finding B). Related to the in-file comment storage CR filed on 2026-11-27 and to the comment-threads performance watch.
3. The compose box on 2 MB got worse than on 2026-12-11: 420 to 487 ms (p95 453 to 618 ms), over its limit then and now. Also the 2 MB `first readable content` p95 (2008 ms) touches its 2000 ms limit.

Each needs a grill: cause first (a study or a debugger), then a fix, measured again by the same campaign on an idle machine.
