# Spec critic findings (2026-12-10)

1. **intent** — `03-change-spec.md`, "Questions for the Chief of Staff" 1–5 against `02-answers.md` factory-Q4, Q5, Q6 and "Settled by the Chief of Staff". The specification still lists as open five questions the answers settle, and its body carries none of them:
   - Q6: point 6 is still conditional ("When the ask is also the 'grilled enough?' ask").
   - Q5: nothing on a batch closed during the session (the Chief of Staff asks: open a new empty paused batch, or stop).
   - Backlog: point 6 marks no priority as recommended (the CR's present row is).
   - Spellings: only the question remains to delete.
   
   Touches behaviour. Fix: fold the four answers into part 2 and delete the questions section.

2. **intent / inconsistency** — part 2 point 8, part 5 and "Out of scope" ("The Foreman's card, the pause mechanics … unchanged") against factory-Q4 ("one retro when the user closes the batch"). Today the Foreman writes the retro at every pause (`foreman.md` line 32: "Write the retro (`retro draft`), send `final`, then idle"). `batch-pause.md` has the Chief of Staff offer the retro by route at `final`, and `batch-close.md` offers the close only after the retro critic handed back. Factory-Q4 cannot hold with these three unchanged, and the `factory` topic is served to the Chief of Staff only. Touches behaviour. Draft question, "How does the Foreman learn that this batch's retro waits for the close?":
   - A. The Chief of Staff says it in the batch's `brief.md` and in each order it relays; the Foreman's card gains the rule (recommended).
   - B. The Foreman still writes its retro at each pause; the Chief of Staff offers it only at the close, all pauses together.
   - C. The Chief of Staff alone writes the retro at the close, as in direct mode; the Foreman writes none in a factory batch.

3. **inconsistency** — "Out of scope", first bullet ("the session holds the factory mode") against part 2 points 6 to 8. A forced `foreman` matters at an opening; the factory mode changes every later destination ask and the end of the batch, over a batch that never closes by itself. A compaction (`reload` "sets no mode", `SKILL.md` last paragraph), a seat handover or a new session on the same open batch loses it without notice. Touches behaviour. Draft question, "After a reload or in a new session, is the open batch still a factory batch?":
   - A. Yes: the factory mode is written in the batch's `brief.md` and read back from it (recommended).
   - B. No: the session only; the user types `factory` again.
   - C. The Chief of Staff asks once when it finds an open, empty, paused batch.

4. **inconsistency** — part 2 point 6 against `grill-options.md` ("C. Back to the backlog") and `watcher-board.md` line 5 (`Destination: back to the backlog (board)`: "no `triage` and no `order`"). In factory mode "C. Backlog" means specify, then `triage --priority P<n>` (point 7); today's C means no specification now. With four options at most (A, B, C, `Not yet`), today's choice disappears without the specification saying so. The new record line `Destination: backlog P<n>.` also sits beside a near-identical line with the opposite effect. Touches behaviour. Draft question, "In factory mode, what does 'Backlog' mean at 'grilled enough?'":
   - A. Specify now, then file the specified CR at the chosen priority; "back to the backlog, unspecified" stays reachable by the free answer (recommended).
   - B. As today: no specification, the CR returns to its row; the priority question sets the row.
   - C. Both, as two options, with `Not yet` left to the free answer.

5. **inconsistency** — part 4 and "Out of scope" (Griller unchanged) against `topics.json`: `where-cr-goes` and `grill-options` are served to `chief-of-staff` and `griller`. `where-cr-goes.md` says the ask is made "at every spec-writer start, yours or a Griller's". A Griller would read "in factory mode …" with no means to know the Chief of Staff's mode, and the request says "At the end of each specification", with no exception. Touches behaviour. Draft question, "A CR grilled in a Griller session while the factory runs: which ask?":
   - A. Today's ask, next batch recommended; the factory ask is the Chief of Staff's only, and the sentence added to the two shared topics says so (recommended).
   - B. The factory ask there too, once the Griller can read the mode from the batch (depends on finding 3).

6. **intent** — part 2 point 1, "The invocation is the user's go for that opening", against the request ("Preserve existing batch and approval safeguards"). Today the plan is shown and the go follows it (`batch-plan-mode.md`: "the go is the yes, and the user may change it before the go"). Point 4 (`foreman parallel`) opens "only on the user's yes", so the two entries differ. The opening also starts a paid Foreman session that then idles on an empty batch. Touches behaviour. Draft question, "Does `/chief-of-staff factory` open the batch and start the Foreman with no further yes?":
   - A. Yes: the invocation is the go; the plan is shown as a report, after the preflight (recommended, the answers' "starts a Foreman and … opens").
   - B. The plan is shown, then one go, as for any opening.
   - C. The batch opens at once; the Foreman starts only with the first CR added.

7. **inconsistency** — part 2 point 2 against `batch-plan-mode.md` ("A batch keeps its steering until the user's word switches it"). `factory` "selects Foreman mode", but the specification does not say what happens when the open batch is steered direct, or when it is paused with no live Foreman. Touches behaviour. Draft question, "`factory` typed while a direct-mode batch is open?":
   - A. The batch keeps its steering; the Chief of Staff says so and offers the switch (`help direct-mode-switch`) (recommended).
   - B. The invocation is the user's word for the switch to a Foreman.
   - C. Refused with the reason, as a forced `foreman` that cannot start.

8. **claim** — part 1 ("stays readable … by Copilot") and part 6 (completion "unproved until seen on Claude Code and on Copilot"). `hosts/copilot.json` line 54 says "how Copilot passes the arguments `foreman`, `direct` or `reload` is not known". T3 Code, the host batch-35 is recorded on, is absent from the specification: its `skills` row is `untested` and says nothing of arguments or `argument-hint`. Does not touch behaviour. Fix: say "unproved" for Copilot in part 1 too, and name T3 Code with the same mark in part 6 and in "Evidence".

9. **inconsistency** — part 6 leaves out files that name the argument:
   - `skills/chantier/references/hosts/claude-code.json` line 55 (`/chantier:chief-of-staff [foreman|direct]`), the row behind `docs/proofs/claude-code.md` line 28;
   - `hosts/copilot.json` line 54 and `docs/proofs/copilot.md` line 29;
   - `docs/tutorial-claude-code.md` line 73;
   - `README.md` lines 30 and 48.
   
   Does not touch behaviour. Fix: add them to part 6, the host rows as the source of the proofs lines.

10. **inconsistency** — part 6 against the pending CR-606 (`4-batch/1-pending/606-document-prefixed-and-unprefixed-skill-c`, same batch). CR-606 rewrites the README's skill examples to one prefixed form, lines 52, 59 and 322 included, and its test fails on a bare form in `README.md`. `README.md` line 322 is bare today. CR-601 (`2-actives`) also adds a line to `references/chief-of-staff.md`. Does not touch behaviour. Fix: write every README example as `/chantier:chief-of-staff factory …`, and name CR-606 and CR-601 as same-file CRs for the batch's plan.

11. **inconsistency** — part 7, the test paths. The files are `skills/chantier/scripts/cli/tests/test_plugin_files.py`, `test_help_topics.py` and `test_brief.py`; the repository has no root `tests/`. `test_help_topics.py` holds a byte ceiling per topic (`TOPIC_BYTES`), so the new `factory` topic and the three grown topics each need their figure, not only "if they move". Does not touch behaviour. Fix: correct the paths and name the `TOPIC_BYTES` entries.
