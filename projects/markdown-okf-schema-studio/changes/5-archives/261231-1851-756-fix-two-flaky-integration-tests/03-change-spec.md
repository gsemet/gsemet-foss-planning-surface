# Stabilise the heavy tests that keep `main` red before 1.19.0

## Goal

The full CI of `main` passes reliably, so that release 1.19.0 can be made.

## Observed

- `integration (1)`, step `comment-anchors`: red at f14a3f469 ("Timed out waiting for the undo to restore
  the buffer", green on re-run), red at c8d52b250 on both attempts (run 52984961041: "undo to restore
  the buffer", then "Timed out waiting for the document to be saved").
- `acceptance (frontmatter-schema)`, `fm-001-s2-changed-value`: "the table changed after the document was
  rendered again", red once at c8d52b250, green on re-run; also seen by the CR-753 Driver.

## Change

Find the cause of each failure and fix it. If a failure is a product defect, fix the product and say so
in the pull request. If it is the test, make it wait for the state it asserts. No test is removed,
skipped or weakened, and no timeout is raised as the only fix.

## Done when

- Both causes are stated in the pull request with their evidence.
- A heavy run at the pull request's head is green on `integration (1)` and
  `acceptance (frontmatter-schema)`, twice.
- `just check` passes.

## Out of scope

The `real-input` timeout and every other known flaky test.

## Amendment (2026-12-31, Site Manager)

Also check `acceptance (lifecycle-sync)`, `work-003-s1-typing`: "Timed out waiting for the text editor to hold
the keyboard" (run 52994796051, on the branch of CR-734). If its cause is the same as that of
`comment-anchors`, fix it here under the same rules and add its job to the two green heavy runs. If it is
not, say so with the evidence and leave it.
