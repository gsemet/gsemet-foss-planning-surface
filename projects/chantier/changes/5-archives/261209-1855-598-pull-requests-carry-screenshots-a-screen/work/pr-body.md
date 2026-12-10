## Summary

A pull request that changes something a user can see should show it. This adds the repository's screenshot guideline, makes the Verifier take a before and an after of a visible change, lets `scripts/docs_screenshots.py` serve a PR, and drops the old rule asking for a screenshot of the Claude Code pane from a real session.

## Deliverables

- New `.agents/guidelines/screenshots.guidelines.md`, cited from `AGENTS.md`: when a PR carries screenshots (visible changes only, before on the base and after at the head, captioned with seven-character SHAs, in Deliverables), the technique by need, and a `No screenshot: <reason>` line where a visible change cannot be captured.
- `scripts/docs_screenshots.py` gains `--out`, `--views` and `--checkout`; the no-argument run is unchanged. New `just docs-screenshots-pr`.
- The Home view no longer prints the real plan folder in `project-*.png`.
- Verifier, investigator, demo-explorer, QA Driver and PR template cards follow the guideline; the pane rule is removed from `AGENTS.md` and `CONTRIBUTING.md`.
- The 31 `docs/web-board/*.png` are retaken by the script.
- A before and after of `docs/cr-lifecycle-simple.svg` was rendered as a tried diagram capture.
- `docs/web-board/config-pc.png` as committed on main (`bf8979d`, before) and as retaken by the script (`119e9bb`, after). The board's own code does not change in this PR; the old picture predated the editor:

![Configuration page before](https://github.com/user-attachments/assets/c6674adf-bdc0-493d-98e9-80ee0b9c8829)

![Configuration page after](https://github.com/user-attachments/assets/27dc1cbe-de47-4d7b-ad79-e9750649bc59)

## Blast radius

Grade: 1. Docs, cards, one script and images; `git revert` restores the previous state.

## Known gaps

- **UNVERIFIED:** VHS was not tried on Windows: it is not installed and installing it needs the user's yes.
- Two runs of the script differ in a few animated pixels for 3 of 31 images.

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests: No behaviour change in the CLI
- [ ] Local gates at `119e9bb`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `bf8979d`, after at `119e9bb`: the two pictures above; pair of script runs on base and head byte-identical for config and editor
- [x] Review: approved at `119e9bb` (round 4 inspector at `285cc67`; earlier rounds carried over the clean rebase)
- [x] Verified at `119e9bb`
- [x] CI green at `119e9bb`: all 8 jobs of `gh pr checks 610` pass

</details>
