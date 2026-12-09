## Summary

A pull request that changes something a user can see should show it. This adds the repository's screenshot guideline, makes the Verifier take a before and an after of a visible change, lets `scripts/docs_screenshots.py` serve a PR, and drops the old rule asking for a screenshot of the Claude Code pane from a real session.

## Deliverables

- New `.agents/guidelines/screenshots.guidelines.md`, cited from `AGENTS.md`: when a PR carries screenshots (visible changes only, before on the base and after at the head, captioned with seven-character SHAs, in Deliverables), the technique by need, and a `No screenshot: <reason>` line where a visible change cannot be captured.
- `scripts/docs_screenshots.py` gains `--out`, `--views` and `--checkout`; the no-argument run is unchanged. New `just docs-screenshots-pr`.
- The Home view no longer prints the real plan folder in `project-*.png`.
- Verifier, investigator, demo-explorer, QA Driver and PR template cards follow the guideline; the pane rule is removed from `AGENTS.md` and `CONTRIBUTING.md`.
- The 31 `docs/web-board/*.png` are retaken by the script.
- A before and after of `docs/cr-lifecycle-simple.svg` was rendered as a tried diagram capture.

## Blast radius

Grade: 1. Docs, cards, one script and images; `git revert` restores the previous state.

## Known gaps

- **UNVERIFIED:** VHS was not tried on Windows: it is not installed and installing it needs the user's yes.
- **UNVERIFIED:** that an image attached with `gh pr edit --attach` renders in a PR; to be proved on this PR.
- Two runs of the script differ in a few animated pixels for 3 of 31 images.

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests: No behaviour change in the CLI
- [ ] Local gates at `<sha7>`: pending
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`: pending
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>
