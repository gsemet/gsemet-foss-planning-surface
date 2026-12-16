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
