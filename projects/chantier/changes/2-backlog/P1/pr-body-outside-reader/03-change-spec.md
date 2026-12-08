# The PR body is written for an outside reader from the first draft

## Goal

A CR's PR description is readable by someone outside the team at its first draft, and a description is not sent through another review pass only because of how a sentence or a proof line is written. The checks guide the Driver with the replacement to make. They still stop a description that would mislead its reader.

## What was measured

- Batch-11 retro: CR-185's body took two Inspector passes because role and batch terms leaked into it.
- Batch-33 retro: 15 `NOT VERIFIED` description judgments on 12 delivered CRs. Their notes show three families:
  - wording: a role named as the doer, an undefined role word, an internal mention (CR-535, 539, 554, 558, 559);
  - claims: a statement that differs from the diff, or a figure with no source (CR-535, 548, 553, 556, 560);
  - form of the proofs and gaps: Review item, carried SHA, unchecked boxes, wording of Known gaps bullets (CR-555, 557, 558, 562).

The first and third families stop blocking. The second still blocks.

## Base

Read at `076a3dce`. Paths below are under `skills/chantier/`.

## What changes

Cards and their guard only. No CLI source, no agent file, no change to `references/pr-template.md`.

### 1. First draft: `references/topics/cr-rounds.md`

In the "Each round" bullet, at "Then you write or update `pr-body.md`", add for the first draft:

- before writing it, read `../pr-template.md` "The rules", or the project's PR template and rules: the reader is outside the team;
- write each sentence of Summary, Impacts and Test plan from what the diff, a command's output or a note shows; a figure with no source there is marked `**UNVERIFIED:**` or left out.

This points to the existing rules and does not copy them. `references/cr-driver.md` does not change.

### 2. What no longer blocks

Two kinds of fault count as "wording".

A sentence that is true but not written for an outside reader:

- an internal reference in the title or outside Internal references: CR name, number or slug, batch, round, order, a `.agents/changes/` path;
- a chantier role named as the doer of the work;
- internal vocabulary, or a project term or role word not defined on first use;
- a Known gaps bullet that is there and true but badly worded.

A form fault of a proof that is recorded and holds at the head:

- a box left unchecked although its proof is recorded (the Review box included, when a note of the approved pass exists);
- a carried proof written without the earlier SHA;
- likewise a recorded proof whose line lacks its SHA mark or its carry reason.

Still blocking, as today: a statement that differs from the diff; a claim with no proof, a checked box with no recorded proof included; a missing or false gap; a `STALE` mark left, or a proof the head has moved past; a Review item with no recorded pass; a rendering fault; an image that fails the look; a secret or personal data.

A project's own PR template or rule ranks above this: what it makes blocking stays blocking.

### 3. The description check: `references/topics/verifier-description.md`

- Remove the role-name line from the `NOT VERIFIED` list.
- Reword the SHA line and the Review box line so that they fail only an unproven or stale proof, not the way a recorded one is written. A checked Review box with no Driver's note of an approved pass at its SHA still fails.
- Add: a wording finding (section 2) does not make the description `NOT VERIFIED`. The Verifier writes each one in its proof file as `Wording: <section>: "<as posted>" -> "<replacement>"` (section `title` for the title), and its reply adds one line `Wording: <count>, in <file>` when there is at least one. A replacement for a proof line takes its SHA from the record, never from the Verifier's guess.
- The same holds for the description judgment inside the full pass at the pushed head: wording alone does not turn the verdict to `NOT VERIFIED`.

`references/verifier.md` does not change: the added reply line is stated in this topic and fits the reply's ten lines.

### 4. The Driver applies them: `references/topics/closing.md`

- In step 1, apply the `Wording:` replacements of the full pass before posting.
- In step 2, when the description pass says `VERIFIED` with replacements, apply them, post the body again and go on: no new pass.
- When it says `NOT VERIFIED`, fix the description, wording included, and start a new short pass, as today.
- In the last paragraph ("The last edit of the PR body comes before the description pass …"), add a second exception beside the carried SHA marks: an edit that only makes the replacements the pass gave.
- The step note `closing: description pass VERIFIED at <sha7>` keeps its exact text (`references/topics/lost-context.md` and `scripts/scenario/run_scenario.py` name it).

### 5. The round's audit: `references/topics/inspector-audit.md`, `references/topics/cr-rounds.md`

- `inspector-audit.md`: on `pr-body.md`, a wording finding (section 2, both kinds) goes in `minor` with its replacement, not in `blocking`. "Missing or an item failed: `blocking`" is reworded so that it no longer covers these. A missing file, a missing section and every other failed audit item stay `blocking`.
- `cr-rounds.md`: the Driver applies a `minor` item on `pr-body.md` to the file, with no new `inspector`. An `APPROVE` is still recorded first. The existing rule for blocking items on `pr-body.md` is unchanged.

`references/inspector.md` does not change: `minor` keeps its limit of five items. A wording fault past that limit is left to the Driver's read before each post (`references/topics/cr-ship.md`) and to the description pass.

### 6. Size guard: `scripts/cli/tests/test_help_topics.py`

Set the new figure in `_FIGURES` for each topic that grows (`cr-rounds`, `closing`, `verifier-description`, `inspector-audit`). `inspector-audit` and `verifier-description` also have a ceiling in `CUT_FROM` (under 1,249 and 2,004 bytes; today's figures are 990 and 1,583). The new text stays under both, and the ceilings are not raised: `inspector-audit` has about 250 bytes of room, so its sentence is short.

## Decisions of `02-answers.md`

- Readable by an outside reader at the first draft: sections 1 and 2.
- "Preferably by lightening the check rather than adding card text": sections 3 to 5 remove failures; section 1 is the only guidance added for the writer, and it points to existing rules.
- "Guide the agent, do not constrain it too much": a wording finding arrives as a replacement to apply, not as a refusal.
- The filed request (`intake/request.md`): the Driver writes Summary, Impacts and Test plan from evidence (section 1). Its check of the wording rules before posting already exists (`references/topics/cr-ship.md`, "Before each post …") and stays.
- "Corrige et poste": the pass stays `VERIFIED`, the Driver applies the replacements and posts with no new pass (sections 3 and 4). Nothing re-reads that last edit.
- Internal identifiers (CR number, batch name, `.agents/changes/` path) count as wording (section 2).
- The Inspector's round audit is lightened the same way (section 5).
- "Simple formulation": form faults in proofs count as wording and do not block (sections 2, 3 and 5). Wrong or unproven claims, missing gaps and Review items with no recorded pass still fail.

## Out of scope

- Any CLI check, lint or refusal on the words of `pr-body.md`.
- The rules, template and audit list of `references/pr-template.md`: a description is still expected to follow them; only what a failure costs changes.
- Release PRs, the stack driver's records, commit messages.
- A review step of `Team:` (it audits no PR body).
- The quiz `evals/quiz/cr-driver/J8-cr-driver-fix-required-body.json`: its two items are claims, still blocking.

## Evidence

- `just check` passes (topic figures and ceilings included).
- `just scenario` green: cards change, so the long gate is owed.
- At the head under test, the shipped files say it: `help verifier-description`, `help inspector-audit`, `help closing` and `help cr-rounds` printed by the CLI, quoted in the PR for each point of sections 1 to 5.
- The printed `verifier-description` no longer makes a role name, an internal reference or the form of a recorded proof a cause of `NOT VERIFIED`, and still gives each cause listed in section 2 as still blocking that it covers at `076a3dce`.
- No host and default matrix: the four topics are the same on every host.
- Not provable before merge: fewer description passes. The next batch's retro counts the `closing: description pass NOT VERIFIED` notes and their causes.

## Open questions

None.
