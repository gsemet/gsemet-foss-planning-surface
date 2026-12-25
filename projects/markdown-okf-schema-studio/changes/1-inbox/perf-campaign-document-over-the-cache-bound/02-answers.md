# Answers

Short name: `campaign-400`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended: "ok pour 2 , a griller tout de suite et mettre dans le batch". This item is the second half of one of them, `render-caches-hold-beyond-256-chunks`, split on the owner's answer to cache-cliff-Q4 ("A. Deux CR"): the cache rule ships first; the campaign document comes after that change is merged.

No other question to the owner: nothing here changes what the user sees.

Routine points (Griller):

1. One generated document cut into about 400 render chunks joins `just perf-campaign`; the campaign reports the time of a keystroke on it.
2. It joins only if `just perf-campaign` and `just perf-kpi`, with no argument, still end in 45 minutes together (CR-662), every launch finished and every KPI with a sample. Else nothing is committed, the pull request of `render-caches-hold-beyond-256-chunks` keeps the one-time measure, and this item closes with that reason.
3. The new figure is a detailed figure of the campaign, not a KPI with a maximum: a KPI needs a repeat margin measured by two campaigns.
4. The campaign never fails on a threshold, as today.
5. "Performance campaign" in `CONTRIBUTING.md` describes the new document.
6. It starts after `render-caches-hold-beyond-256-chunks` is merged (`depends.json`): before, the figure would only show the known slowdown.

Spec critic: not due (one document added to a manual campaign, no product behaviour).

The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the items filed during the specification of the lot (the two splits and the two findings of the writers): "Tu mets les nouvelles CR dans le batch"
