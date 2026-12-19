# Answers

CoS decisions (routine, no behaviour question for the owner: the rule is that `aria-owns` of a radio group always names the radios it contains, and the defect breaks it):

- **Radio-Q1: expected behaviour.** After any patch of the page, `aria-owns` of every radio group lists exactly the ids of the radios of that group, in order. A shift of lines never changes the ids of the radios of a group that did not change.
- **Radio-Q2: the SwRS.** Find the SwRS that covers the radio groups (the group `markdown-extensions` or `editing`: radio choices; search `radio` under `requirements/`). Read it against the code. If it states the rule above, add a scenario for the shift; otherwise add the rule to it. A new requirement only if none exists, made with `okfreq new`, `proposed`.
- **Radio-Q3: the test.** A unit or host test that renders a document with a radio group, applies a patch that adds then removes one line above it, and checks `aria-owns`. It fails on the code before the fix; the red output is kept in `evidence/`.
- **Radio-Q4: where in the stack.** After CR-625 (home page radio example with coloured contrast), which touches the same radio code; never at the same time as another Driver on it.
- Changelog: one `fix:` line naming the pull request.

CoS decisions on the spec-writer's open questions (2026-12-16). They replace Radio-Q1 on ids and Radio-Q4:

- **Radio-Q1 revised:** the option ids stay `myst-radio-<line>` and follow the line numbers. The rule is: after any patch, `aria-owns` of a group names exactly the ids its radios have at that moment, in order. A renderer change to stable ids is out of scope.
- **Radio-Q4 revised:** do not wait for CR-625 (it changes nothing in `src/`). The fix runs after CR-619 and before CR-624, never beside another Driver on `contentMorph.ts`. It goes before the steps 2 and 3 CR, which also touches `contentMorph.ts`.
- The test checks `aria-owns` after each patch (after the line is added and after it is removed), not only at the end.

CoS decisions on the spec-critic's findings (2026-12-16):

- **Critic 1 (second stale path):** option (a). After any sequence of patches, ids and `aria-owns` equal those of a fresh load. `applyDelta` also updates `recorded.key` of a kept block when it shifts its ids (the key holds `id` and `aria-owns`), so a later patch that brings the group back matches. Add a test for the sequence: add a line, then a patch that carries the group itself and removes the line; compare with a fresh load. Keep the "as in a page loaded after the edit" wording.
- **Critic 2:** test 2 (`test/page/contentPatchDeltaInChromium.test.ts`) is not run by any CI job. Make the file join a suite that CI runs with Chromium (`test:breakout` or `test:equality`, so `ci-visual` runs it), and say so; if that is impossible, say that it runs only locally and keep its green output at the final head in `evidence/`.
- **Critic 3:** the new scenario goes after S3 (the last one today) and is S4. Give it a kind and a title in the project form `### Scenario S<n> (<kind>): <title>`.
- **Critic 4:** scenario S4 is the rule; the SHALL sentence stays. Drop the bullet "if the starting head already states the rule".
- **Critic 5:** "Order": before `part-a-steps-2-and-3`, after CR-619, and never beside another Driver on `src/page/modules/contentMorph.ts`. Repeat this in the part about waiting for CR-625.
