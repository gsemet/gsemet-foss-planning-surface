# Reading of a CR a running release does not wait for

# Intent

Second half of the CR `release-waits-edit` (folder `1-inbox/a-cr-joining-after-a-started-release-is-`): the reading of a CR held behind a release says the opposite of the fact.

Today a CR that a running release does not wait for reads "do not merge: waits for <release>" (`held_reason` in `stack_words.py`, `holding()` in `core/releases.py`) and its table label reads "waits for <release>" or "waits for its grant" (`draft_waits`, `state_label`). Seen in batch-33 (2026-12-02): CR-549 read "PR in draft ... do not merge: waits for CR-524" while the release did not wait for it and the forge showed the PR mergeable.

What is wanted: the reading follows the fact. For a CR that the running release does not wait for, it reads `<release> does not wait for it: order after <release> --add <cr>` (the release's own name and the exact command), in the `do not merge` line and in the table label, so one `status` never shows both "waits for" and "does not wait for" for one CR. The three held readings (`carries <release>'s changes`, `held for its grant`, the running release) take the same rule for the label. The cards, docs and `scenario/README.md` that quote the old wording are updated.

It carries the pane's cost: the Claude Code pane's `stateCell` and `hooks/register.test.tsx` fixture, `just mod`, and the pane screenshot or its Known gap.

The full design is in the existing `03-change-spec.md` of `release-waits-edit` (sections 3 and 4), the answers Q8, Q9 of its `02-answers.md`; this CR follows `release-waits-edit` (it needs its `has acted` predicate and `order add` line).
