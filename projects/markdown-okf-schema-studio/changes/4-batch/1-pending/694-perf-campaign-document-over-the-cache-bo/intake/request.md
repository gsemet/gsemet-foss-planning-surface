# Performance campaign: a document larger than the render cache bound

Split from `render-caches-hold-beyond-256-chunks` (short name `cache-cliff`) on the owner's answer of 2026-12-25 (cache-cliff-Q4, "A. Deux CR"). It comes after that change is merged.

## Request

Add to the performance campaign (`just perf-campaign`) one generated document cut into about 400 render chunks, more than the fixed bound of the render caches (256 chunks), so that the campaign shows the time of a keystroke on a document of that size.

## Why

Before `cache-cliff`, a document over 256 chunks got no cache hit: a keystroke cost 2.2 to 4.0 s at 400 chunks, against 14 to 27 ms up to 200 chunks (measured on 2026-12-23, without a VS Code window). `cache-cliff` fixes the rule and proves it with tests and one-time measures. Nothing in the campaign has a document of that size, so a return of the slowdown would not be seen in a real window.

## Limits known at filing

- The campaign and `just perf-kpi` together must still end in 45 minutes (CR-662), every launch finished and every KPI with a sample. On 2026-12-23 the two commands took about 29 minutes 30 seconds together.
- If the document does not fit in that time, the answer is the one-time measure of the `cache-cliff` pull request, and this item says so and closes.
- The campaign needs real VS Code windows on an unlocked Windows screen.

## Where the details are

The first specification of `cache-cliff` described this part (its evidence C10); the owner's answers are in that CR's `02-answers.md`.
