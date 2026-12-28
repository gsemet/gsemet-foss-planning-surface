# Release notes written for readers who do not know the feature

Short name: `release-notes-written-fo`

## Goal

Someone who has never used a feature reads its item in the release notes and understands what it is, why it matters to them, what changed and how to use it. Today the default notes are too short and assume the reader knows the product. The owner's example, from the notes of markdown-okf-schema-studio 1.18.0: "Drag the grip at either end of the highlight to move that edge to another character of the block, in one undo step." Nothing there says what a grip, an edge or a highlight is.

The style to follow is that of the VS Code release notes (code.visualstudio.com/updates). A project's own release guideline still wins wherever it states a rule.

## Decision

D1 is a default taken by the Chief of Staff on 2026-12-23, not an answer of the owner; it is reviewed at the PR.

- D1: follow the request. A project's own guideline wins. Add an eval check only if it is small; no paid eval in this CR.

## What changes

The style lives in `skills/chantier/references/release-template.md`. The other files change only where they contradict it. Paths below are relative to the code repository; cards are under `skills/chantier/references/`.

### 1. `release-template.md`: how a feature item is written

In this file, a *feature item* is a highlight about something new or a visible behaviour that changed. "A highlight" now asks for, in order:

- a plain-language title of heading level 3 (`###`), under a level 2 heading for the highlights; related items are grouped by area;
- a first sentence that says what the feature is and why the user cares, understandable alone by a reader who does not know the feature. It names the old behaviour first when there was one ("Previously, ...") or opens with "You can now ...";
- how to use it: the command, the setting or where to click. A setting's name is in bold, with its default;
- its status and limits, as plain sentences ("This is experimental.", "You cannot do this from the UI.");
- the picture, right after the paragraph it shows.

An item has 2 to 4 sentences, and up to 6 to 8 for a feature with several parts. A new feature that needs installing also says how to install it.

Fix, restore and breaking highlights keep their current openings ("Fixed: ...", what works again and which release broke it, what changed and what to do). "You can now" stays banned in a fix release.

### 2. `release-template.md`: rules that contradict the new style

| Today | Becomes |
| --- | --- |
| A highlight has "at most two sentences" and 40 words | Holds for fix, restore and internal highlights only; a feature item follows section 1 |
| "the text does not describe the before again" | Removed: the text names the old behaviour, even beside a before/after picture |
| "A picture that shows the whole change needs no text" | Removed: every highlight has its text |
| "no ticket number, no internal term" | Also names requirement ids and CR numbers; a product word the reader may not know is explained where it first appears |
| Visible part: at most 250 words for a feature or breaking release | At most 500 (open question 1) |

These stay: the release kinds and their order, the ban on "Before:" and "Now:" labels, on praise words and on a closing "why it matters" line (the reason goes in the first sentence), the `Removed:`, `Changed:` and `Known issue:` lines, one sentence of at most 20 words per smaller change or folded line, and 120 words for the visible part of a fix, restore or internal release.

The banned constructions table gains one row, built on the owner's example: an item that assumes the reader knows the feature, with the original sentence as "Before" and a rewrite that says what a comment on text is, what could not be done previously and what to drag.

### 3. `release-template.md`: performance

A new short section, "Performance":

- one block in the whole notes, never two;
- at most five rows, only figures a user feels, in a table whose value columns are "Before" and "After";
- one sentence naming where the figures come from and their limits. Figures from different kinds of source (a CI job, a real window) are not mixed without saying so.

### 4. `release-template.md`: self-check

- A new question 11: "Could someone who has never used this feature explain, after reading the item, what it does?"
- Questions 7 (length) and 9 (pictures) are reworded only as far as sections 1, 2 and 5 require.

### 5. Topics

- `topics/release-evidence.md`: the alt text is a full sentence describing what the picture shows, instead of "one plain phrase"; the picture sits right after the paragraph it shows. The crop, the size limits, the joined before/after image and the anonymisation do not change.
- `topics/release-notes.md`: "follow the project's procedure, else the release template" becomes: follow the project's procedure, and the release template wherever that procedure is silent. This matches the template's "Scope and precedence", which stays as it is.

`release-driver.md`, `topics/release-ship.md` and `topics/release-chief.md` were checked: they carry no writing rule, so they do not change.

### 6. chantier's own notes: `docs/release-process.md`

It keeps its own structure (two to four `## <emoji> ...` sections, Smaller changes, folded sections), which ranks above the template. It takes the new style through its existing links to "A highlight", "Writing rules" and "Bad news", so those three headings keep their names. No edit is expected.

### 7. Tests

`skills/chantier/scripts/cli/tests/test_release_template_card.py` reads the shipped cards. Update it, with no new test file:

- `QUESTIONS` goes from 10 to 11, and `_check_ten_questions` is renamed to match;
- `_check_budgets` follows the new length figures;
- `_check_gone` also refuses the two sentences section 2 removes;
- one new check covers the performance limit of five rows and the text of question 11.

## No eval check

The request asks whether `evals/` can hold a release-notes check. It cannot at a small cost, so this CR adds none:

- the sandbox release of the campaigns publishes a `CHANGELOG.md` section by its own `RELEASING.md`, so the template does not apply there;
- a case of `just quiz release-driver` gives the role its brief alone, which does not contain the template, and asks what it would do next, not for written notes.

## Out of scope

- The announcement thread and its tone.
- Release notes already published, chantier's included.
- The guideline of markdown-okf-schema-studio: that project's backlog has its own item.
- `scripts/release_notes.py`: style is judged by a reader, not by a script.
- Any paid eval or quiz run.

## Evidence

1. `just check` passes, by the project's rule for a CR with a PR (its `check` jobs at the PR's head). The updated test reads the shipped cards at that head.
2. A sample, written by the Coder from the changed template alone, as for a project with no guideline of its own. Source: three features of chantier 0.19.0 (the DAG tab, the Demo driver, the cap on Drivers across a planning surface), from `docs/release-notes/2026-12-18-v0.19.0/` and the code. It is kept in this CR's `evidence/`, never in the repository.
3. A reader test on that sample by the Verifier, who did not write it. The Verifier reads the sample before any source and writes, per item, what the feature is, why a user would want it, what changed and how to use it; then compares each answer with the source. An item fails when an answer is wrong or cannot be given from the text.
4. The Verifier answers the eleven self-check questions on the sample, and the PR shows one item of the published 0.19.0 notes beside its rewrite, so the owner can judge the tone.

The sample is not a real Release driver run, which the request names as the proof. The PR says so under Known gaps: the first real proof is the next release prepared with the default template.

## Questions for the Chief of Staff

1. **Length of the visible part.** Four feature items of up to 8 sentences cannot fit in 250 words. The request gives sentences, not a total. This specification takes 500 words for a feature or breaking release: is that right, or should the total go and only the sentence counts stay?
2. **Smaller changes.** The request says "each feature item". This specification applies the new style to highlights and keeps smaller changes at one sentence. Should a small new feature also get 2 to 4 sentences?
3. **Reaching the template.** `chantier help release-template` answers `no topic release-template`, and `help release-notes` gives the bare file name with no path, so a Driver in another project has to find the file in the plugin. Should this CR also add a `release-template` topic to `topics.json`? Recommended, as it is one entry, but the request does not ask for it.
4. **Proof.** Is the sample with its reader test enough to merge, with a real Release driver run left as a known gap?
