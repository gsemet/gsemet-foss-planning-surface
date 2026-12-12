## Summary

On the board's batch pages, the small "Latest" / "Dernier" pill beside the batch selector read as a status badge, not as something to tap. It is now worded as an action: "Go to latest" in English, "Aller au dernier" in French. It still shows only while an older batch is shown and still opens the latest batch.

## Deliverables

- The label of the navigator's action changes in both languages. The navigator is one shared component, so the new wording shows on the Costs, Batch and PRs pages alike.
- The action keeps its pill style; only the words change.
- A new test reads the shipped client files and checks both labels, that the action is rendered only when the page is not on the latest batch, and that it opens the latest batch.
- Screenshots, before at `702554a` and after at `7e99a1b` (Costs page, demo data):

![Before 702554a: Costs, older batch, French, 360 px](https://github.com/user-attachments/assets/866f94ba-ef17-4f27-8d2f-12b5013d9f24)

![After 7e99a1b: Costs, older batch, French, 360 px](https://github.com/user-attachments/assets/35d96324-24a5-48e6-959e-618247ec4bca)

![Before 702554a: Costs, older batch, French, desktop](https://github.com/user-attachments/assets/95be02d6-46ae-4940-8f20-6760eb55c657)

![After 7e99a1b: Costs, older batch, French, desktop](https://github.com/user-attachments/assets/dc8e1339-b0a6-497c-90a2-6452447759d3)

![Before 702554a: Costs, latest batch, French, 360 px](https://github.com/user-attachments/assets/75d6f64d-dd0f-4e69-bc80-be6a41be803c)

![After 7e99a1b: Costs, latest batch, French, 360 px](https://github.com/user-attachments/assets/62b94a21-e1e0-476a-a14e-c6a85f8e03c4)

## Blast radius

Grade: 1. Two label strings, comments and a test; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The i18n key keeps its name (`batchnav.latest`) to keep the change to the words only.
- The look stays a pill (no restyle) since the request is about the words.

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

- [x] New or changed tests (they fail on the previous code): 3 fail at `702554a`, pass at `7e99a1b`
- [x] Local gates at `7e99a1b`: `just check-changed` on the base: pass; local long gate `just scenario` at `7e99a1b`: pass
- [x] Evidence: before at `702554a`, after at `7e99a1b`
- [x] Review: approved at `7e99a1b`
- [x] Verified at `7e99a1b`
- [x] CI green at `7e99a1b`

</details>

## Internal references

CR-628, batch-35.
