# Answers

This change request was split out of `make-every-edit-cost-follow-the-changed-` (part A). The answers below were given there, for the whole change, and are copied here where they apply to comments. No grill of its own has taken place.

Owner, 2026-12-12:

- Priority P1.
- The specification is written so that each step is checkable by a command (figures, test names, files), with no judgment left to the coder. Several change requests in an ordered series are accepted, steps 1 to 3 first.
- The stop-rule margins, the corpus and the split are for the spec-writer to propose and the critic to check; routine gaps are decided by the Chief of Staff.

Owner, 2026-12-15:

- mee-Q1: it takes only what #706 (CR-613) leaves, on a `main` that holds it, each step measured before and after.
- mee-Q2: the usual models (this replaces the 2026-12-12 decision to run the whole change in Antigravity with gemini-4-neon). The owner's answer put the whole change in batch-15; the Chief of Staff's split then sends only part A there.
- Spec critic: yes, for the whole change.

Chief of Staff, routine gaps, 2026-12-15:

- Three change requests: A (steps 1 to 3), B (comments, this one), C (edit mode and diagrams). B and C are written as their own folders in the backlog, P1, each after A.
- Targets at 2 MB: half the study's figure, or the limit if that is higher.
- Stop-rule margins of 20 to 50 % by step, before and after launches that do not overlap; adjusted once, after the baseline.
- Machine time for the campaign is the owner's to give: the Driver asks through the Chief of Staff.
- The limit for reply, resolve, reopen and delete is 500 ms, as for Save.

Batch: none yet. It waits in the P1 backlog until part A has merged.

## Spec critic corrections, decided by the Chief of Staff (routine, recommended), 2026-12-15

1. The diagnostic case is removed whatever the baseline says: both remaining cases (diagnostics, `conf.py` with extensions) are always done, one commit each. The figures gate only further work on reply, resolve, reopen and delete; the stop rule judges the `conf.py` commit alone.
2. A move into the document and a retarget follow the create under a `conf.py` with extensions: both applied in place, each with a counter case and an equality case with extensions on.
3. The claim "both renders use the chunk cache of #706" names the documents it holds for (those rendered by chunks) and gets a count that does not grow between 250 and 1,000 blocks, as part A's 0.4.
4. Each equality case states its expected path (in place or render) and fails when the other one was taken, as in part A's 0.3.
5. The create with extensions in Chromium goes in `test/page/threadCreateInChromium.test.ts`, named in the hosts table row.
6. Requirements read against the new code also include `MYST-078`, `MYST-081` and `REVIEW-226`; the known issues of `REVIEW-257` on `conf.py` and diagnostics (and the CHANGELOG line of PR #695) are removed or updated.
7. Section 5 "Files" adds the files of the third bullet (page, protocol, diagnostics, `pageDocument.ts`).
8. Quote the repository's figures for CR-602 (3678.2 and 1520.1 ms), and name the Verifier's (4110.6 and 1577.7) as a second source.
9. Section 6 copies part A's order rule (never at the same time as CR-101 and the `rewrite-requirement-texts-*` items) and names `2-backlog/P2/comments-on-an-element-of-a-diagram` as sharing `inFilePlacement.ts`, the order left to the batch.

Decided by the Chief of Staff (2026-12-15), section 9 and a correction:
- The stop rule credits the gain to the `conf.py` commit; the plan keeps two campaign runs, no third run between the commits (9 launches saved).
- CHANGELOG: do not rewrite the dated 1.17.0 section (a released section is history). The coder adds a line in the unreleased section saying the two known cases (`conf.py` with extensions, a diagnostic below the line) no longer render; the known issues of REVIEW-257 are updated in the requirement.
