## Summary

The release notes of 1.18.0 read as terse one-liners: a reader who never used a feature could not tell what it was, why it mattered or how to start it. This pull request rewrites the release-notes rules of the release guideline, taking the VS Code release notes as inspiration, so that each item explains itself.

## Deliverables

One file changes, `.agents/guidelines/release-process.guidelines.md`:

- **Every feature gets its own highlight**: a plain title, three to four sentences (what it is, the old behaviour, the new one, how to use it), at most two sentences of limits, then the screenshot.
- **A fix, restore or breaking highlight** takes two sentences: the old behaviour, then the new one.
- **One performance block** per release: a feature-shaped highlight and a table of at most five before/after rows. The method and the extra figures go in the folded "Details".
- **No internal identifier** (commit hash, requirement id, scenario number, error code, change request number) in the user sections; the folded "For contributors" section may name them.
- **Length** is now in sentences for highlights; the 40-word budget is gone, and the visible-part budget counts the rest.
- **Self-check** has eleven questions, with a new one: could someone who never used this feature explain it after reading the item?
- **A new subsection "Example: 1.18.0"** shows five rejected drafts next to the reviewer's comments, and the edge-grip item as merged, as the model to follow.

## Blast radius

Grade: **1**. A guideline text only; no code, test or requirement changes. A plain `git revert` restores the previous rules.

## Known gaps

- The rules stay a judgement: `scripts/release_notes.py --check` still checks images and the Embedding API section only.
- The same change for the other release-notes model of the team is filed separately.

<details>
<summary>Details</summary>

## Changes

- Introduction: the model of a release stays 1.2.0, the model of a release-notes item becomes the 1.18.0 example.
- "Writing", "Structure", "Length", "Images" and "Self-check" follow the new shapes; "Images" no longer says that a picture can replace the sentence.
- The guideline names no process role; `test_no_project_rule_names_a_process_role` passes.

## Impacts

No visual change, no change for the extension's users. The next release's notes follow the new rules.

## Test plan

- [ ] New or changed tests: no behaviour change
- [ ] Requirements: no SwRS touched
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` at `4d6b109` (carried to `fb10a8a`, same patch, over a clean rebase) ran every step; only `release-tests` failed, on 10 `test_copilot_plugin_publish.py` tests that stop on a Windows shim error of the local `gh` or `git` (not touched by this change); `test_guideline_isolation.py` passes
- [x] Review: approved at `fb10a8a` (carried from `4d6b109` over a clean rebase)
- [x] Verified at `fb10a8a`
- [x] CI green at `fb10a8a`: checks, static, static-windows, security, embed and viewer-graph pass; the heavy jobs are skipped on a pull request

</details>

## Internal references

CR-658, batch-16, stacked on CR-657.
