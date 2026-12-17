# Answers

Grilled with the owner, 2026-12-15:
- studio-rules-for-a-pruning-campaign-Q1: the rules go in `CONTRIBUTING.md`, in or next to the section "Mutation testing of src/core"; `AGENTS.md` gets one line that links to them.
- studio-rules-for-a-pruning-campaign-Q2: a sub-folder of `src/core` already under 80 % mutation score: no fall at all of the score or the coverage; the Driver only adds tests there. Elsewhere: a fall of at most 1 point, never under 80 % without the owner's agreement.
- The other rules are those of the intent (how a candidate is judged, `@tests_req` kept by another test in the same commit, regression and boundary tests kept, near-duplicate merging keeps every assertion, the commands).

Destination: the batch, after the requirements rework (the owner decides the place). The first-campaign CR waits for this one to be merged.
Grilled enough: yes. Spec critic: no, documentation only.

Owner's answer after the first-campaign spec, 2026-12-15:
- studio-rules-for-a-pruning-campaign-Q3: the prudent rule of 2026-11-22 (backlog item `mutation-testing-rest`) wins: a test is removed only if it kills no mutant; a focused test is kept even when a broad one kills the same mutants; no redundant test is removed. Rewrite the rules (and the "judge a candidate" rule) to that.
