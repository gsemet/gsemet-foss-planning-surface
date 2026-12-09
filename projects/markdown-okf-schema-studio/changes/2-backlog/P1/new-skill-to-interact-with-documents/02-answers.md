# Interview answers

Short name: `review-skill`

Routine decisions (Chief of Staff, told to the user): the watcher is a `uv run` script with inline metadata and no third-party dependency; it waits 10 s after the last change (option `--delay`); the watched files are the ones the agent just edited or was pointed to; the `inline` argument is declared with `argument-hint:`.

1. review-skill-Q1: **Name and place.** A, a second skill `review` in the same plugin: `/markdown-okf-schema-studio:review` and `/markdown-okf-schema-studio:review inline`. The user's wording `/writing-for-markdown-okf-studio:review` matches no existing name, so the plugin's name is used.
2. review-skill-Q2: **What triggers a reaction.** B, any modification: the script returns the diff and the agent judges whether it is a comment, a remark or an ordinary edit.
3. review-skill-Q3: **Default mode, when a comment arrives.** A, the agent acts on a clear instruction (fix a typo, research, update) and says so in the chat; it asks in the chat when the comment is ambiguous; then it chooses to keep watching or to leave.
4. review-skill-Q4: **Inline mode, after handling a comment.** A, the agent replies in the thread (its own name as author, date and ids following the existing syntax) and leaves the thread open for the user to resolve.
Destination: running batch batch-13.
Spec critic: no (new skill content, no change of existing behaviour; the user may flip it).
