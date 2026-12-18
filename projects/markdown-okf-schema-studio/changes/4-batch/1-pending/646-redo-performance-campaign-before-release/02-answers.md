# Answers (owner's words and CoS routine decisions, 2026-12-18)
- Place: just before the release CR-640 in the stack (owner).
- Machine: nothing else runs on the owner's PC (owner); the batch must pause its other work during the campaign (CoS).
- Delivery: a docs-only PR with the new report, in the stack before CR-640 (CoS).
- Method and thresholds: unchanged from the 2026-12-11 study, so the figures compare (CoS).
- A regression is reported, not fixed here (CoS).

## Answers to the spec-writer's open questions (CoS, routine, 2026-12-18)
1. CPU profiles: skip `--profile` in the first pass. If a figure is worse than 2026-12-11 by more than the "same" rule, run the profile for that scenario only and say so in the report.
2. Rule for "same": within 10 % of the 2026-12-11 median counts as same; beyond it, better or worse. The report also shows the p95 and the load used, so a reader sees the noise.
3. CR-636 is out of batch-15 (owner's word: removed); it is not in the stack. The measured commit is the head of the branch directly below this CR.
4. Yes: the study Driver runs it (`kind: study`, ends in a docs-only PR).
These answers override the spec where it left them open.
