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

Griller (2026-12-25), on the first specification: reviewed against the six points, nothing dropped. Kept from the writer: the document is named `chunks`, stays near 2 MB with no diagram and no comment thread, runs last with the `live` journey only; the budget of 38 minutes is not raised; C7 adds one launch on the product code from before CR-687, not committed. Its one question is a routine point:

7. If the timed run shows that three launches of `chunks` do not fit in the 45 minutes but one does, `chunks` runs with one launch by default, and the two commands are timed again with that. The report and `CONTRIBUTING.md` say that its figure comes from one launch. The fallback is used only on that measure, never chosen first; the other documents keep their three launches. If one launch does not fit either, "If it does not fit" applies as written.

Griller (2026-12-25), on the second specification: point 7 is in (decision 7, "If three launches do not fit", C10), nothing dropped, no question left. The writer's three readings of point 7 are right: a `chunks` launch that fails for a reason other than time does not lead to the fallback; an explicit `--launches` still sets the number for every document; the "1 launch(es)" text of `summary.md` is enough for the report. The specification is final.

## When the timed runs happen (2026-12-26)

Owner answer: tonight. The Driver runs them after 23:00 local time, with the screen unlocked and no other CR of this batch running tests.
