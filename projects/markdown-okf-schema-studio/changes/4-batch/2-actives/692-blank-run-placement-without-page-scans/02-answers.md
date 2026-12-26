# Answers

Short name: `blank-run-scans`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the items filed during the specification of the lot (the two splits and the two findings of the writers): "Tu mets les nouvelles CR dans le batch"

No question to the owner: nothing here changes what the user sees.

Routine points (Griller):

1. Same result as today: every blank-line run is placed in the same host, in the same order, on every document.
2. The specification first says whether it is worth a change: a measure, or a count of the page scans, on a large document with many blank-line runs inside containers (admonitions, lists, quotes). If the count does not grow with the number of runs, the item closes with that reason and nothing is changed.
3. If it grows: after a render, the placement reads the page a fixed number of times, whatever the number of runs and of blocks. It reuses the read that `page-scans` adds to `mappedBlocks.ts` (the children of every block from one page scan), so it starts after that change is merged (`depends.json`).
4. One test that counts the page-wide queries at two sizes, fails on the old code and reads no clock (the model: the counted tests of `page-scans`).
5. No existing assertion changes; the requirement that covers blank-line runs keeps its tests.

Spec critic: not due (page code, same behaviour, a counted test).

Griller (2026-12-25), on the specification: reviewed against the five points, nothing dropped, no question. Point 2 is answered by a count at `main` `ac9561e8`: one whole content render makes 5 page scans with runs at the top level, and 455 with 50 runs in a list inside an admonition, so the change is made. Kept from the writer, under point 3: the front matter section is looked for at most once per placement; `SwRS-MDOKFSTUDIO-EDIT-049` gets one boundary scenario. The writer's proposal (the loops of `locateRun` over the top-level blocks, runs times blocks) is out of this change and is not filed: it is reported to the owner, who decides. The specification is final.
