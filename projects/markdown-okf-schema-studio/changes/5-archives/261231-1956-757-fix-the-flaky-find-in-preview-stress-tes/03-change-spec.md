# Fix the flaky find-in-preview stress test before 1.19.0

## Goal

`stress (1)` no longer fails on a test defect, so that the tag of release 1.19.0 is not skipped.

## Observed

Scenario find-in-preview: "Frame was detached" (`locator.getAttribute`, run 53008891218; `locator.click`,
runs 53014319638). Diagnosed as a test defect, also on `main`:
`work/debugger/diagnosis-stress-find.md` in the folder of CR-756.

## Change

A small, test-only fix from that diagnosis: the step waits for, or resolves again, the preview frame it
acts on. No gate, scenario, round or assertion is skipped or weakened.

If the fix turns out not to be small and test-only, stop and report.

## Done when

- The pull request states the cause and the fix; its CI is green; `just check` passes.
- No heavy run of its own and no app-window test on the user's machine: the heavy run of `main` before
  the version commit is the proof.
