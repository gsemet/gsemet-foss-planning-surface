# CR-661 verification: VERIFIED

Head: 4430b71b0f0d15feac2b0ad1da995183382ddd3f
UNVERIFIED: "6. The PR's checks", macOS shard 2/2 (the job got no hosted runner; macOS does not fail the run)
failed: none

All claims judged at `4430b71`; the base is `1c95153`. Commands ran in a detached worktree (removed), with scratch edits only there. The card bars the fast gate for a normal pass; `just test-changed` was run here because the CR changes what that check covers.

## 1. A card, brief or topic change selects both byte tests (spec 1, evidence 1)

Judged `4430b71`, before `1c95153`. Command, once per scratch change: `just test-changed HEAD --list` (`evidence/matrix-before.txt`, `evidence/matrix-after.txt`).

- Paths: `references/` `coder.md`, `floor.md`, `topics/lease.md`, `topics.json`, `hosts/t3code.json`, `forges/github.md`; `roles.yaml`; `commands/` `brief_facts.py`, `brief_parts.py`, `driver.py`, `facts.py`, `orders.py`; `playbook/lines.py`; an added topic, a deleted card, a renamed card.
- At `1c95153`: `byte tests: 0/2` for all 16 (40 to 46 of 274 files selected).
- At `4430b71`: `byte tests: 2/2` for all 16 (42 to 48 of 274, never the whole suite).
- Controls (`clients/web/js/core/dom.js`, `README.md`, `.claude-plugin/plugin.json`): 40 of 274 and `0/2` at both SHAs.

## 2. The failure messages name constant, file, size, figure and figure to set (spec 2, evidence 3)

Judged `4430b71`. Scratch lines appended to `references/coder.md` and `references/topics/lease.md`, then `just test-changed HEAD`: exit 1, `2 failed, 592 passed` (`evidence/red.txt`).

- `references/topics: 382,969 bytes, past its figure 382,900: set TOPICS_TOTAL to 383_000 in test_help_topics.py in this PR, or remove as much text elsewhere`
- `references: 723,061 bytes, past its figure 722,800: set REFERENCES_TOTAL to 723_100 in test_help_topics.py in this PR, or remove as much text elsewhere`
- `coder's brief is 4,591 bytes, past its figure 4,400: set BRIEF_BYTES["coder"] to 4_600 in test_brief_bytes.py in this PR, or remove as much text`

Each figure to set is the measure rounded up to the next 100.

## 3. Setting the named figures turns both files green (evidence 3)

Judged `4430b71`. Same scratch edit, then exactly `TOPICS_TOTAL = 383_000`, `REFERENCES_TOTAL = 723_100`, `BRIEF_BYTES["coder"] = 4_600`; `just test-changed HEAD`: exit 0, `594 passed` (`evidence/green.txt`). Edits and figures then reverted.

## 4. The selection tests, existing cases included (evidence 1 and 2)

Judged `4430b71`. `uv run --locked --group dev pytest -q -v skills/chantier/scripts/cli/tests/test_changed_tests.py`: `17 passed`. The diff to that file only adds lines, so the existing cases are unchanged. With `scripts/changed_tests.py` taken from `1c95153`, the two new tests fail (`2 failed, 15 passed`), so they guard the rule (`evidence/selection-tests.txt`).

## 5. No figure changed, nothing under `references/` (spec 3, evidence 4)

Judged `4430b71`. `git diff --stat origin/main HEAD -- skills/chantier/references skills/chantier/roles.yaml`: empty (`origin/main` = `1c95153`). The constants parsed at both SHAs compare equal: the 22 role figures, `FLOOR_BYTES`, `TOPICS_TOTAL`, `REFERENCES_TOTAL`, `AGENTS_LINES`, `AGENTS_BYTES`. The whole diff is 4 files: `scripts/changed_tests.py` and three test files. The module docstring states the new rule and its old last sentence is corrected.

## 6. The PR's checks (evidence 5)

Judged `4430b71`, the forge's check list (`gh api repos/gsemet/chantier/commits/4430b71.../check-runs`):

- success: `just check` on ubuntu, windows 1/2, windows 2/2, macos 1/2; `just scenario (ubuntu-latest)`; `just eval-dry-run` on ubuntu and windows.
- **UNVERIFIED:** `just check (macos-latest, 2/2)`: `cancelled`, annotation `The job was not acquired by Runner of type hosted even after multiple attempts`.

No long gate is owed: the specification says so (no CLI command, card or scenario change), and `status --batch batch-37` shows `long gate owed: none`. None was run by this pass.
