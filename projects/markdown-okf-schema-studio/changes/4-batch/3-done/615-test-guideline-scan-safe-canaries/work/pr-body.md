## Summary

Someone who writes a test that needs a fake secret (a canary) had no written rule: it lived only as a
comment in a few tests. In the last release cycle, canaries first written as plain literals were
flagged by the security scan and needed a second commit. `CONTRIBUTING.md` now has one short section
with the rule, a tested example and the way to prove it, so a committed test passes
`just security-scan` the first time, with no allow-list entry.

## Deliverables

A new section `### Fake secrets in tests` in `CONTRIBUTING.md`, right after "Security scan environments",
and one line in the "Guidelines" list of `AGENTS.md` ("When a test needs a fake secret") that links to it.
The section holds:

- the rule: build the canary at run time; no whole literal that matches a scanner pattern; no allowance;
- an example taken from `test/core/render/plantUmlEnvironment.test.ts`;
- a pointer to `google_key()` in `test/build/test_gitleaks_binary.py` for a value in a real key's format;
- the trap of detect-secrets reading the variable's name, and the fact that Markdown is scanned too;
- the proof: commit, then run `just security-scan` and read its last line.

## Blast radius

Grade: **1**. Two documentation files; a plain `git revert` restores the previous state.

<details>
<summary>Details</summary>

## Changes

- `CONTRIBUTING.md`: the new section.
- `AGENTS.md`: one line in "Guidelines".

## Impacts

No visual change and no product behaviour change. No scanner, allow-list or recipe is touched.

## Test plan

- [x] No behaviour change: documents only; the example already runs in the unit tests
- [x] Local gates at `374c89b`: `just preflight` (Windows: static and security stages) passed, `just security-scan` passed with detect-secrets new 0, `just release-tests` passed
- [x] Review: approved at `374c89b` (carried from abe058d, same diff)
- [x] Verified at `374c89b`
- [x] CI green at `374c89b`: `static`, `static-windows`, `security`, `embed` and `viewer-graph` pass; the other jobs are skipped by scope

</details>

## Internal references

CR-615, batch-15.
