# The PR body is written for an outside reader from the first draft

## Goal

A CR's PR description is readable by someone outside the team at its first draft, and a description is not sent through another review pass only because of how a sentence is worded. The checks guide the Driver with the replacement to make. They still stop a description that would mislead its reader.

## What was measured

- Batch-11 retro: CR-185's body took two Inspector passes because role and batch terms leaked into it.
- Batch-33 retro: 15 `NOT VERIFIED` description judgments on 12 delivered CRs. Their notes show three families:
  - wording: a role named as the doer, an undefined role word, an internal mention (CR-535, 539, 554, 558, 559);
  - claims: a statement that differs from the diff, or a figure with no source (CR-535, 548, 553, 556, 560);
  - form of the proofs and gaps: Review item, carried SHA, unchecked boxes, wording of Known gaps bullets (CR-555, 557, 558, 562).

## Base

Read at `076a3dce`. Paths below are under `skills/chantier/`.

## What changes

Cards and their guard only. No CLI source, no agent file, no rule of `references/pr-template.md` "The rules" or "The audit".

The shape below follows the recommended answer of each open question. Those answers are proposals until the user confirms them.

### 1. First draft: `references/topics/cr-rounds.md`

In the "Each round" bullet, at "Then you write or update `pr-body.md`", add for the first draft:

- before writing it, read `../pr-template.md` "The rules", or the project's PR template and rules: the reader is outside the team;
- write each sentence of Summary, Impacts and Test plan from what the diff, a command's output or a note shows; a figure with no source there is marked `**UNVERIFIED:**` or left out.

This is a pointer to the existing rules, not a second copy of them. `references/cr-driver.md` does not change.

### 2. The wording class

"Wording" is a sentence that is true but not written for an outside reader:

- an internal reference in the title or outside Internal references: CR name, number or slug, batch, round, order, a `.agents/changes/` path;
- a chantier role named as the doer of the work;
- internal vocabulary, or a project term or role word not defined on first use.

It never covers: a statement that differs from the diff, a claim with no proof, a missing or false gap, a `STALE` mark, a Review item with no recorded pass, a rendering fault, an image that fails the look, a secret or personal data. Those stay as today.

A project's own PR template or rule ranks above this: what it makes blocking stays blocking.

### 3. The description check: `references/topics/verifier-description.md`

- Remove the role-name line from the `NOT VERIFIED` list.
- Add: a wording finding does not make the description `NOT VERIFIED`. The Verifier writes each one in its proof file as `Wording: <section>: "<as posted>" -> "<replacement>"` (section `title` for the title), and its reply adds one line `Wording: <count>, in <file>` when there is at least one.
- The same holds for the description judgment inside the full pass at the pushed head: wording alone does not turn `verdict` to `NOT VERIFIED`.

`references/verifier.md` does not change: the added reply line is stated in this topic and fits its ten lines.

### 4. The Driver applies them: `references/topics/closing.md`

- In step 1, apply the `Wording:` replacements of the full pass before posting.
- After the description pass, apply its replacements, post the body again, and go on: no new pass.
- In the last paragraph ("The last edit of the PR body comes before the description pass …"), add this second exception beside the carried SHA marks: an edit that only makes the replacements the pass gave.
- The step note `closing: description pass VERIFIED at <sha7>` keeps its exact text (`lost-context.md` and `scenario/run_scenario.py` read it).

### 5. The round's audit: `references/topics/inspector-audit.md`, `references/topics/cr-rounds.md`

- `inspector-audit.md`: a wording finding (audit item 3 of the shipped template) on `pr-body.md` goes in `minor`, with the replacement, not in `blocking`.
- `cr-rounds.md`: the Driver applies a `minor` item on `pr-body.md` to the file, with no new `inspector`. The existing rule for blocking items on `pr-body.md` is unchanged.

`references/inspector.md` does not change (`minor` keeps its limit of five items).

### 6. Size guard: `scripts/cli/tests/test_help_topics.py`

Set the new figure of each topic that grows (`cr-rounds`, `closing`, `verifier-description`, `inspector-audit`). `inspector-audit` and `verifier-description` also have a ceiling in `CUT_FROM` (under 1,249 and 2,004 bytes): the new text stays under both. The ceilings are not raised.

## Decisions of `02-answers.md`

- Readable by an outside reader at the first draft: sections 1 and 2.
- "Preferably by lightening the check rather than adding card text": sections 3 to 5 remove failures; section 1 is the only guidance added for the writer, and it points to existing rules.
- "Guide the agent, do not constrain it too much": a wording finding arrives as a replacement to apply, not as a refusal.
- The filed request (`intake/request.md`): the Driver writes Summary, Impacts and Test plan from evidence (section 1). Its check of the wording rules before posting already exists (`references/topics/cr-ship.md`, "Before each post …") and stays.

## Out of scope

- Any CLI check, lint or refusal on the words of `pr-body.md`.
- The rules, template and audit list of `references/pr-template.md`.
- Release PRs, the stack driver's records, commit messages.
- A review step of `Team:` (it audits no PR body).
- The quiz `evals/quiz/cr-driver/J8-cr-driver-fix-required-body.json`: its two items are claims, still blocking.

## Evidence

- `just check` passes (topic figures and ceilings included).
- `just scenario` green: cards change, so the long gate is owed.
- At the head under test, the shipped files say it: `help verifier-description`, `help inspector-audit`, `help closing` and `help cr-rounds` printed by the CLI, quoted in the PR for each point of sections 1 to 5.
- The text of `verifier-description` no longer lists a role name as a cause of `NOT VERIFIED`, and still lists each other cause it lists at `076a3dce`.
- No host and default matrix: the four topics are the same on every host.
- Not provable before merge: fewer description passes. The next batch's retro counts the `closing: description pass NOT VERIFIED` notes and their causes.

## Open questions

1. A wording finding in the description pass: (A, recommended) the pass stays `VERIFIED`, the Driver applies the replacements and posts with no new pass, so nothing re-reads that last edit; (B) the pass stays `VERIFIED` but a new short pass reads the edited body; (C) wording stops being checked at all.
2. Are internal identifiers (CR number, batch name, `.agents/changes/` path) wording like the rest? (A, recommended) yes; the risk is an identifier left in a merged PR if the Driver misses a replacement. (B) no: they still fail, only roles and vocabulary become wording.
3. Same lightening for the Inspector's round audit? (A, recommended) yes, section 5; (B) no, only the description pass changes.
4. Pure form faults of the proofs (a carried proof written without the earlier SHA, a box left unchecked although its proof is recorded): (A, recommended) they stay failures, as the proofs are what the reader trusts; (B) they join the wording class. B would also have spared some of CR-558's and CR-562's passes.
