# Release notes written for readers who do not know the feature

Owner's words (2026-12-19), after reviewing the release notes of markdown-okf-schema-studio 1.18.0 that the release Driver wrote: "le ton des paragraphes n'est pas bon ... les gens ne savent pas vraiment de quoi on parle, il faut un minimum de contexte. Regarde les release notes de VS Code, elles sont très claires et devraient te servir d'inspiration. Adapte, puis tu feras une CR à chantier pour qu'il adapte son modèle."

## The problem, with a real example
The Driver wrote, for a highlight: "Drag the grip at either end of the highlight to move that edge to another character of the block, in one undo step." Under the heading "Move the edges of a comment on text". A reader who does not know Studio's comment threads cannot tell what a "grip", an "edge" or a "highlight" is, why it matters, or what changed. The owner's other comments on that PR: explain what the feature is and what the change is about; one performance block with at most five meaningful before/after scores (the Driver had two blocks, mixing CI-job figures and real-window figures); a section for a new feature saying what it is, what it looks like, how to install it, its limits, with a screenshot.

## What to change
The release notes the release Driver writes (its reference `skills/chantier/references/release-driver.md`, the topics `release-ship.md` and `release-chief.md`, and any self-check or template it carries) must produce VS Code style notes:
- Each feature item: a plain-language h3 title; a first sentence that says what the feature is and why a user cares, naming the old behaviour first ("Previously, ..." or "You can now ..."), written so that a reader who does not know the feature understands it alone; then how to use it (command, setting, where to click); 2 to 4 sentences, up to 6 to 8 for a multi-part feature.
- Second person, plain verbs, no hype words; no internal identifiers (requirement ids, CR numbers).
- A screenshot right after the paragraph it shows, alt text a full descriptive sentence; before/after figures in a two-column table.
- Status and limits said in plain sentences ("This is experimental", "You cannot do this from the UI").
- Performance: one block, at most five before/after rows, only the figures a user feels; the sources and their limits named in a sentence.
- A self-check question added to the existing list: "Could someone who has never used this feature explain, after reading the item, what it does?"
Reference: the VS Code release notes (code.visualstudio.com/updates), read on 2026-12-19: highlights list at the top, items grouped by area, "Previously ... / You can now ..." openings, setting names in bold, screenshots after the paragraph, limits as short plain sentences.

## Also
- The project-side rule lives in each project (for markdown-okf-schema-studio: `.agents/guidelines/release-process.guidelines.md`). The chantier model must defer to a project's own guideline where it states a rule, and its default must be this style. A matching item for that project is filed in its own backlog.
- Check with the evals of chantier (`evals/`) whether a release-notes check can be added; the proof of the change is a Driver run on a sample batch and a reader test, not a self-assessment.
