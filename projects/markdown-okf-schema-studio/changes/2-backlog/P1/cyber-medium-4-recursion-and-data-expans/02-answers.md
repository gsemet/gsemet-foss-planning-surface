# Interview answers

Short name: `cyber-medium-4`

Decisions taken from the owner's grill of `cyber-analysis` (cyber-fix-Q1 to Q4, in that folder) and the owner's words of 2026-12-09: create these CRs in P1, treat a finding automatically when its fix has strictly no impact on behaviour, on the user's cases or on performance; when the owner must choose (a limit, a behaviour, a compromise), grill that choice (a question for the Chief of Staff in the spec, put to the owner by AskUserQuestion), and do not block the other findings.
1. cyber-medium-4-Q1: **Destination.** The running batch batch-13, at once, on the owner's word (2026-12-09: "tu les mets directement dans le batch en cours").
2. cyber-medium-4-Q2: **Context-tag nesting bound (`b27fc994`).** A, keep 256 (owner, 2026-12-09, after the cost of 32 was explained). Decided by the Chief of Staff, routine: the wrong marker CORE-012 stays, the spec adds MYST-013.
Destination: running batch batch-13.
Spec critic: yes (security fixes of shared code).
