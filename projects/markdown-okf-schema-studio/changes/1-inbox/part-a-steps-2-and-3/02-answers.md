# Answers

Owner answers (2026-12-16):

- **Part-A-Q1: how to run steps 2 and 3 tonight.** Without a measured campaign, on the counters. Both steps are done. The proof is the counters of the specification: page parses per keystroke and per frontmatter refresh are 0 in a document rendered by chunks; characters posted equal within 10 % at 250 and 1,000 blocks; elements added, removed or changed and elements whose geometry is read equal within 10 % at 250 and 1,000 blocks. Each counter test fails on the code before its step and the red output is kept in `evidence/`. The "rule for running a step" (run only when a journey misses its target) and the 20 % margins are NOT enforced here: `just perf-campaign` needs the owner's idle machine and is not run in this CR.
- **Part-A-Q2: where in the stack.** After CR-619 (part C), before CR-629 (move a text comment's edges).

CoS decisions (routine gaps):

- The changelog line makes no speed or memory claim: no figure was measured in this CR. It says what changed, with the pull request number. The campaign figures are a follow-up for the owner's machine slot.
- The CR states in its pull request body that the 20 % margins are unverified and lists the campaign command to run later.
- The stale `aria-owns` defect is a separate CR (`radio-aria-owns-stale`), not part of this one.
- Requirements: read against the new code `SwRS-MDOKFSTUDIO-LIFE-069`, `LIFE-119`, `REVIEW-223`, `REVIEW-224`, `TABLE-127` as the specification says. They have been renumbered or reworded by the requirements rework (CR-620 and the rewrites before this CR): look the identifiers up in the current `requirements/` tree, never from memory.
- Never at the same time as another Driver on `src/session/features/rendering.ts`, `contentMorph.ts` or `contentPatch.ts`: CR-619 and CR-629 come before and after it.
