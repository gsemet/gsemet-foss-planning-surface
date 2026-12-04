# CR-517 conflicts: rebase onto CR-516's branch

Rebase: `git rebase origin/chantier/batch-32/cr-516-delete-the-chief-of-staff-side-s-dead-he` (base b27aca74), stopped on aae1a3cb; resolved, `GIT_EDITOR=true git rebase --continue`, new head 95af7fce. No conflict marker left (`git grep` on `<<<<<<< ` / `>>>>>>> `: none). Line endings and BOM kept as before (CRLF in the checkout, no BOM).

## skills/chantier/references/topics.json

Hunk after `demo` (lines 1992-2038): CR-516 deleted `pr-template-own` and `sync-offer`; CR-517 deleted `host-configuration` and `host-allow-rules`. The four entries were adjacent, so git saw one overlapping hunk. Choice: drop all four; `demo` is now followed by `host-allow-broad`. Both CRs' other removals and trigger edits merged on their own. Checks: the JSON parses, and every reading file it names exists (none missing).

## skills/chantier/references/chief-of-staff.md

Hunk 1 (the Direct mode paragraph): CR-516 reworded the paragraph; CR-517 added the sentence "An ask is recorded with `$CHANTIER asks "<text>"` and told at once; nothing is sent to yourself." Choice: CR-516's wording, with CR-517's sentence placed before "A Driver's work stays not yours".

Hunk 2 (the reports line): CR-516 reworded the Progress and Completion reports line and added the `asks --read A-<k>` sentence; CR-517 added the user's-step line ("A step that is the user's is one block: ..."). Choice: keep both, with CR-517's line first (as in its commit) and then CR-516's reports line.

## What the merge broke in the fast gate, fixed (uncommitted, in the worktree)

- `skills/chantier/scripts/cli/tests/test_brief_bytes.py`: the chief-of-staff brief measured 25,901 bytes against a ceiling of 25,900 (CR-516's added text plus CR-517's two lines). The ceiling goes up to the next 100, 26,000; CR-520 lowers it again (owner's answer Q1 A).
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: CR-516 added the floor `MIN_POINTERS = 380` (413 at its base). Together with CR-517's 31 deleted pages, the cards hold 361 `help` pointers, and none of them is dead (the same test checks that every pointer names a topic). The floor goes down to 360, and its comment now states this. Because this lowers a guard that CR-516 set, the steering session should confirm it.

## Fast gate

`just check`, run in the worktree with Bash, NO_COLOR unset:
- first run at 95af7fce: failed, 2 failed, 2991 passed. The failures were `test_brief_bytes.py::...[chief-of-staff]` (`AssertionError: ('chief-of-staff', 25901)`) and `test_help_topics.py::test_every_help_pointer_of_the_cards_names_a_topic` (`assert 361 >= 380`). Log: work/scratch/cr-just-check.log
- second run: lint failed because the new comment made the line too long for the formatter (1 file would be reformatted); I shortened the comment. Log: work/scratch/cr-just-check-2.log
- third run: pass, with 2993 passed and 19 skipped; release-notes ok. Log: work/scratch/cr-just-check-3.log
