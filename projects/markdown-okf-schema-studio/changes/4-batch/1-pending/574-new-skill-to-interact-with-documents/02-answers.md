# Interview answers

Short name: `review-skill`

Routine decisions (Chief of Staff, told to the user): the watcher is a `uv run` script with inline metadata and no third-party dependency; it waits 10 s after the last change (option `--delay`); the watched files are the ones the agent just edited or was pointed to; the `inline` argument is declared with `argument-hint:`.

1. review-skill-Q1: **Name and place.** A, a second skill `review` in the same plugin: `/markdown-okf-schema-studio:review` and `/markdown-okf-schema-studio:review inline`. The user's wording `/writing-for-markdown-okf-studio:review` matches no existing name, so the plugin's name is used.
2. review-skill-Q2: **What triggers a reaction.** B, any modification: the script returns the diff and the agent judges whether it is a comment, a remark or an ordinary edit.
3. review-skill-Q3: **Default mode, when a comment arrives.** A, the agent acts on a clear instruction (fix a typo, research, update) and says so in the chat; it asks in the chat when the comment is ambiguous; then it chooses to keep watching or to leave.
4. review-skill-Q4: **Inline mode, after handling a comment.** A, the agent replies in the thread (its own name as author, date and ids following the existing syntax) and leaves the thread open for the user to resolve.
Destination: running batch batch-13.
Spec critic: no (new skill content, no change of existing behaviour; the user may flip it).
5. review-skill-Q5: **Edits made while the agent works** (Chief of Staff's decision, routine gap): the watcher keeps its last seen state between waits (a state file the script manages itself, no extra command) so a comment saved while the agent was busy is not missed.
6. review-skill-Q6: **Inline mode, a remark outside a thread** (Chief of Staff's decision): the agent answers it in the chat and says so; the tool never opens a new thread on its own.
7. review-skill-Q7: **Files as arguments** (Chief of Staff's decision): yes, `[inline] [file ...]` as the specification proposes.
8. review-skill-Q8: **Watcher timeout** (Chief of Staff's decision): 540 s as proposed (one wait stays under the shell call limit); the agent starts a new wait.
9. review-skill-Q9: **The agent's own edits** (Chief of Staff's decision): keep the simpler rule as the specification has it: the reply command does not update the watcher's state; the agent recognises its own changes.
