## Summary

On the board's batch pages, the small "Latest" / "Dernier" pill beside the batch selector read as a status badge, not as something to tap. It is now worded as an action: "Go to latest" in English, "Aller au dernier" in French. It still shows only while an older batch is shown and still opens the latest batch.

## Deliverables

- The label of the navigator's action changes in both languages. The navigator is one shared component, so the new wording shows on the Costs, Batch and PRs pages alike.
- The action keeps its pill style; only the words change.
- A new test reads the shipped client files and checks both labels, that the action is rendered only when the page is not on the latest batch, and that it opens the latest batch.
- No screenshot yet: pending.

## Blast radius

Grade: 1. Two label strings, comments and a test; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The i18n key keeps its name (`batchnav.latest`) to keep the change to the words only.
- The look stays a pill (no restyle) since the request is about the words.

## Known gaps

- **UNVERIFIED:** the longer French label fitting a 360 px phone row without wrapping the arrows or the id.
- No screenshots before and after yet.

<details>
<summary>Details</summary>

## Changes

- `js/i18n/en-board.js`, `js/i18n/fr-board.js`: `batchnav.latest` becomes "Go to latest" / "Aller au dernier".
- `js/ui/batch-nav.js`, `css/batch-nav.css`: header comments updated; local variable renamed.
- `tests/test_board_batch_nav_client.py`: new test.

## Human decisions

- The old badge is not clear as displayed; it becomes a "go to latest" action that opens the latest batch, shown only while an older batch is shown.

## Impacts

Users of the web board see the new wording on the three batch pages.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `7e99a1b`: `just check-changed` on the base: pass; local long gate `just scenario` at `7e99a1b`: pass
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `7e99a1b`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-628, batch-35.
