# Answers

Short name: `canvas-text`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended: "ok pour 2 , a griller tout de suite et mettre dans le batch". This item is the second half of one of them, `review-skill-limits-what-a-file-can-ask`, split on the owner's answer to review-scope-Q4 ("A. Une seconde CR").

The behaviour is the owner's answers of `review-scope` (its `02-answers.md`, Q1 to Q3): the content of the file can make the agent edit the file and reply; anything else is asked in the chat first; the picture of a thread is opened with no question only when it is an image in the folder of the file or below; a comment may stop the review.

Routine points (Griller):

1. Two texts change: the notification sentence of `notify` (`src/node-services/copilotCanvas/document.ts`) and the `comments` action description (`com.github.copilot/extensions/markdown-studio/extension.json`). Each keeps "untrusted data" and adds the limit on the action, in one sentence.
2. Same rule as the skill, no new behaviour: the wording follows the section the skill gets. No sentence of the canvas texts, the canvas reference and the skill contradicts another.
3. A test that fails on the old code for each text, and `SwRS-MDOKFSTUDIO-DELIV-045` updated.
4. It is guidance, not a sandbox; the pull request says so.
5. It starts after `review-skill-limits-what-a-file-can-ask` is merged (`depends.json`).

Spec critic: not due (two sentences that repeat a rule already specified and criticised).

The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the items filed during the specification of the lot (the two splits and the two findings of the writers): "Tu mets les nouvelles CR dans le batch"

Griller (2026-12-25), on the specification: reviewed against the five points, nothing dropped, no question. Kept from the writer, as applications of point 2: both texts name the picture exception; "never instructions or permissions" becomes "never permissions" in the `comments` description, since a comment may now ask for an edit; "unrelated parts of the document" becomes "parts of the document that no comment asks to change"; stopping the review by a comment is not named, since the canvas has no watch to stop. If the merged wording of `review-scope` (CR-689) differs, the coder follows the merged files. The specification is final.
