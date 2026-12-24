## Summary

The default release notes were short and assumed the reader already knew the product. The shipped release template now asks each feature highlight to say what the feature is and why the reader cares, how to use it, and its limits, so someone who never used it can follow. The style follows the VS Code release notes. A project's own release guideline still ranks above the template.

## Deliverables

One item of the published 0.19.0 notes, and its rewrite from the changed template alone:

**Published**

> ## 🎬 Let a Demo driver prepare your visit
>
> Before you review what a stack or a batch delivers, a Demo driver puts the environment on the right commit and writes the visit file the Chief of Staff guides you from. It writes no code.

**Rewritten**

> ### Get a guided demo of what was delivered
>
> You can now try the delivered changes in the running product, so you judge them by using them and not only by reading pull requests. Ask the Chief of Staff, the session that runs your batches, for a demo, or accept its offer when a batch ends or a stack (pull requests built on one another) is ready to merge. A helper, the Demo driver, starts a separate copy of the product and writes the steps, without changing any code. The Chief of Staff guides you one step at a time, and you do the clicking. The copy starts as the **`demo:`** line in the `chantier` section of your `AGENTS.md` says; with no such line, the default, your project's documentation is used. You must be at the computer where the project runs. A demo is not an approval: merging still waits for your word.

## Blast radius

The change is to the text an agent reads when it writes release notes with the default template, plus the test that reads that text. A plain revert restores the previous behaviour.

Grade: 1

## Autonomous decisions

None of these is an answer of the owner; they are defaults to review here.

- A project's own guideline wins. No eval check was added: it could not be done at a small cost.
- The visible part of a feature or breaking release may hold up to 500 words, up from 250, because four items of several sentences do not fit in 250.
- The new style applies to highlights only; a smaller change stays one sentence.
- No new help topic for the template: it was not asked.
- A written sample read cold is taken as enough proof for this change.
- A breaking highlight is written like a feature item and keeps its opening (what changed and what you must do).

## Known gaps

- No real release was prepared with the changed template: the first real proof is the next release written with the default template.
- The sample of release notes written to try the template (not part of this PR) holds three highlights only, with no smaller changes and no folded sections.
- The sample's one picture is the published 0.19.0 one, wider than the changed element alone; two of its items have no picture.
- The sample's DAG tab item leaves two things out: that the Graph tab stays, and where to type `chantier web`, a command the plugin install does not put on the PATH.
- **UNVERIFIED:** `just check` on macOS at `f9eda22`. Its two jobs were still queued when this was written; macOS does not fail a run in this project.

<details>
<summary>Details</summary>

## Changes

- `release-template.md`: how a feature item is written; the rules that contradicted it (sentence and word limits, "do not describe the before again", a picture needing no text) changed; a banned construction built on an item that assumes the reader knows the feature; a new Performance section; an eleventh self-check question; no requirement id or CR number in the notes, unfamiliar product words explained where they first appear, setting names in bold.
- `topics/release-evidence.md`: alt text is a full sentence, and the picture sits after the paragraph it shows.
- `topics/release-notes.md`: the template applies wherever a project's procedure is silent.
- Tests: the release template card test follows the new text; the size figure of the reference cards is raised.

## Impacts

Release notes written with the default template are longer and explain each highlighted new feature. Projects with their own release guideline keep it where it states a rule.

## Test plan

- [x] New or changed tests: the release template card test reads the new text and refuses the removed sentences
- [ ] Local gates at `f9eda22`: None: the PR's CI is the pre-push gate
- [x] Evidence: a sample of release notes written from the changed template before its last edit (one example row, no rule changed), read at `f9eda22` by someone who did not write it and had seen nothing else about the features: all three items understood; ten of the eleven self-check questions pass, the picture question fails (see Known gaps). No before and after screenshot: the change is to a text template
- [x] Review: approved at `19ec4d0` (the state reviewed, committed unchanged as `f9eda22`)
- [x] Verified at `f9eda22` (the updated test passes there and fails on the base)
- [ ] CI green at `f9eda22`: Linux, Windows, the scenario and both eval dry runs passed; the two macOS check jobs were still queued

</details>

## Internal references

CR-669, batch-37; stacked on the branch of CR-661.
