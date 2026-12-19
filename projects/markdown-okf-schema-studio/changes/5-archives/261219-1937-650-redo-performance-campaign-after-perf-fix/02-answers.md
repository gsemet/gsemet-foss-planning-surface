# Answers (owner's words and CoS routine decisions, 2026-12-19)
- Place: after CR-649, just before the release CR-640 (owner: "après les CR ... avant la release").
- Machine: nothing else runs during the campaign; the Foreman holds the other slots (CoS).
- Delivery: a docs-only PR with the new report (CoS).
- Method and thresholds unchanged from 2026-12-19 and 2026-12-11; "same" = within 10 % of the median; no `--profile` in the first pass, only for a scenario worse than before (CoS, as for CR-646).
- A regression is reported, not fixed here (CoS).
- The `thread` journey is included, since CR-648 fixes the probe (CoS).

## Answers to the spec-writer's open questions (CoS, routine, 2026-12-19)
1. Yes: `kind: study`, ends in a docs-only pull request, as CR-646.
2. Profile (`--profile`, that scenario only) when the median is more than 10 % worse than 2026-12-19. A scenario worse than 2026-12-11 only is reported, with no profile.
3. Keep such a launch and name it in the report with its load (as on 2026-12-19); do not run it again, unless it is the only launch of a scenario that decides a figure the report must state: then run that launch once more and say so.
