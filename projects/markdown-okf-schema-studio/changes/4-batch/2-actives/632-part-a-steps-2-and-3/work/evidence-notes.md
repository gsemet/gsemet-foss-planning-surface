# CR-632 round 1: counter evidence

Red runs are on the base commit d6d48aae extracted to a scratch folder, with counting alone added (`countFullPlan`, `countWholePageBuilt` at the page text build of the builder, `countPageParse` in `replacePropertiesTableEdits`) and the new test file `test/host/editCostCounters.test.ts` (the file in evidence is its red output).

| Test | Old code prints | New code |
|---|---|---|
| one-word edit, 250 blocks (host/editCostCounters) | first render parses=1; edit: parsed=1, fullPlans=1, wholePageBuilt=1, delta=true | parsed=0, fullPlans=0, wholePageBuilt=0, delta=true |
| one-word edit, 1000 blocks | same: parsed=1, fullPlans=1, wholePageBuilt=1 | 0, 0, 0 |
| frontmatter edit, 250 blocks | parsed=1, fullPlans=1, wholePageBuilt=1 | parsed=0 |

The first assertion to fail on old code is the parse count (1 !== 0); the other two counts are printed by a log line added in the scratch copy only. No counter was already green on old code. The two new counts (`fullPlanCount`, `wholePageBuiltCount`) and the `replacePropertiesTableEdits` parse count do not exist on old code: they were added as counting alone in the scratch copy.
