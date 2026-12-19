# A normal change request goes from start to green CI in 40 minutes

Owner's words (2026-12-19): "Mets en P1 pour le prochain batch une CR pour accélérer le cycle de dev: une CR normale (petite feature marginale, bugfix, ...) doit tenir en moins de 30 min et sa CI 10 min max. Soit 40 min max du début jusqu'à la CI verte."

## Target
- A normal CR (a small marginal feature, a bug fix, ...) takes under 30 minutes of work: from the Driver start to the push of the head that is ready to hand back (rounds, Inspector, Verifier included).
- Its CI takes 10 minutes at most, on a pull request.
- Total: 40 minutes at most from the start to a green CI.
- Heavy CRs (release, campaign, wide refactor, study) are out of the target: say how they are told apart from a normal CR.

## What the grill must establish, with measures, not guesses
- Where the time goes today in batch-15 and the batches before: per CR, the time of each step (investigator, coder rounds, Inspector, Verifier, `just check` / `just preflight`, CI jobs, hand-back). Source: the batch records (events), the CI runs of the pull requests, the Drivers' cost lines. A CR that took longer than 40 minutes and why.
- The CI: duration of each job of a pull request (`static`, `static-windows`, `security`, the simulated jobs, the four `visual` jobs, `embed`, `viewer-graph`, `report`), which one decides the wall time, and what the visual-scope paths trigger. What could be cut or run in parallel: sharding, caching, a smaller scope for a small change.
- The local checks the Driver runs before pushing (`just check`, `just preflight` on Windows) versus what CI re-runs: duplicates to drop, and the constitution's completion gate (section 4) which says `just preflight` must pass: any change to that gate is the owner's decision and the constitution's, not this CR's.
- The agent cycle: number of rounds, role handoffs (Investigator, Coder, Inspector, Verifier), model and context size per role, what could be skipped for a small change without losing the rules of the floor.

## Constraints
- No weaker proof: the requirements traceability (okfreq), the security scan, the visual tests that a change needs and the rules of the constitution stay. A speed-up that removes a check is a decision for the owner, listed as such in the spec.
- Figures are measured and said "one run" when they are.
- Likely splits (the grill decides): a study of where the time goes, then CI changes (`ci.guidelines.md` applies: workflows and `ci-*` targets), then changes of the CR cycle in chantier (a ticket in the chantier project, not this one).

## Out of scope
- The performance of the product (Studio), the 1.18.0 release, the long gate on `main` after a merge (stays as it is unless the owner decides otherwise).
