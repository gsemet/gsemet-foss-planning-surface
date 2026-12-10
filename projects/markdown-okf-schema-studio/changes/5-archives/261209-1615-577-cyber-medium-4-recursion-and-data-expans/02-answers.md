# Interview answers

Short name: `cyber-medium-4`

Decisions taken from the owner's grill of `cyber-analysis` (cyber-fix-Q1 to Q4, in that folder) and the owner's words of 2026-12-09: create these CRs in P1, treat a finding automatically when its fix has strictly no impact on behaviour, on the user's cases or on performance; when the owner must choose (a limit, a behaviour, a compromise), grill that choice (a question for the Chief of Staff in the spec, put to the owner by AskUserQuestion), and do not block the other findings.
1. cyber-medium-4-Q1: **Destination.** The running batch batch-13, at once, on the owner's word (2026-12-09: "tu les mets directement dans le batch en cours").
2. cyber-medium-4-Q2: **Context-tag nesting bound (`b27fc994`).** A, keep 256 (owner, 2026-12-09, after the cost of 32 was explained). Decided by the Chief of Staff, routine: the wrong marker CORE-012 stays, the spec adds MYST-013.
3. cyber-medium-4-Q3: **Data-file rows with `data: {url}` (`3cd47c3d`).** A (owner, 2026-12-09): accept; rows are data and stay as written; the spec records it as an owner-accepted change.
4. cyber-medium-4-Q4: **Content below nesting 256 (`b27fc994`).** A (owner): accept; the spec limits "same page" to nesting of 256 or less (MYST-013 S8) and says what stops counting elsewhere (outline, labels, includes, warnings).
5. cyber-medium-4-Q5: **Single self-referencing chart spec (`f16d9587`).** A (owner): refuse every self-referencing spec with the new message; the Verifier records what the single-loop cases show at the base commit; the spec names the message change.
Critic fixes to apply (Chief of Staff): put the MYST-013#S8 tests in another test file with room (`mystFeatures.test.ts` has 1,493 of 1,500 lines); delete the Questions section and the conditional "if the owner picks a lower bound" sentences, record cyber-medium-4-Q2 under Decisions; the CORE-012 marker is right (S7: alert in a grouped context tag), it stays, drop the "wrong marker" wording.
Destination: running batch batch-13.
Spec critic: yes (security fixes of shared code).
