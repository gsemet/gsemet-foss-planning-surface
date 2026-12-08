# The PR body is written for an outside reader from the first draft

## Goal

A CR's PR description stays as good as today, from a lighter card: the Driver is told what it cannot guess and is left to write. A check refuses a description only when it would mislead its reader or, posted, does not render. Every other fault comes back as a fix to apply, with no new review pass.

## What was measured

- Batch-11 retro: CR-185's body took two Inspector passes because role and batch terms leaked into it.
- Batch-33 retro: 15 `NOT VERIFIED` description judgments on 12 delivered CRs. Causes: wording (CR-535, 539, 554, 558, 559), claims (CR-535, 548, 553, 556, 560), form of the proofs and gaps (CR-555, 557, 558, 562).

Wording and form stop blocking. Claims still block.

## Base

Read at `076a3dce`. Paths below are under `skills/chantier/`, but those starting with `docs/`, `scenario/` or `evals/`, which are at the repository's root.

## What changes

Cards, one doc and the size guard. No CLI source and no agent file.

### 1. The card: `references/pr-template.md`

Replace it with `prototypes/pr-template.proposed.md` of this CR's folder, the text the user approved, as it stands. What it changes:

- "The rules": seven short bullets after "You know how to write a good PR: these are only what you cannot guess."
- All the template's sections stay. A section with nothing to say is left out: no "None", no empty section.
- `## Internal references` comes after `</details>`, last and outside the fold.
- The template's header comment goes, and the section comments are one line each.
- "The audit": nine direct checks, then what blocks: "a false or unproven claim, a delivered change or a gap left out, a decision invented or dropped, a missing ticket, the Review box checked with no recorded pass. The rest is a fix you name, never blocking. With a project template or PR rules, check its sections as it asks."
- "Scope and precedence" and "A customised version" are unchanged.

With a project template or PR rules, a fault is a named fix too, unless the project's rule itself says that the fault refuses the PR.

### 2. The Verifier's description check: `references/topics/verifier-description.md`

The same rule as the audit, plus the rendering, which only a check of the posted description can see.

`NOT VERIFIED` when:

- it does not render (line breaks, sections, the fold, images that resolve), as today; a section left out because it has nothing to say is not a rendering fault;
- it differs from the diff at the pushed head: a claimed change that is missing, or a delivered change it does not mention, as today;
- a claim stated as fact has no proof in `verify.md`, the gates or the evidence, a checked box with no recorded proof, a `STALE` mark left and a proof the head has moved past included;
- a gap is left out: the cases the topic lists today (an `**UNVERIFIED:**` claim, a pair `before-after.md` says was not captured, a failed claim accepted rather than fixed), whether the section lacks the bullet or is absent;
- a decision is invented or dropped;
- a ticket of an `issue:` line is missing;
- the Review box is checked, or its line says approved, with no Driver's note of an approved pass at its SHA (today's `$CHANTIER log <cr>` rule, unchanged; a line that shows no SHA while the pass is recorded is a proof-form fault, below);
- an image fails the look (`help pr-images`);
- the project's own rule says that the fault refuses the PR.

Every other fault does not change the verdict. This covers:

- an internal reference outside Internal references (CR, batch, round, order, a `.agents/changes/` path), a chantier role as the doer of the work, a term not defined, a badly worded bullet;
- a box left unchecked although its proof is recorded, a recorded proof whose line shows no SHA, a carried proof written without its earlier SHA or reason;
- an empty or "None" section, a missing ticket verb.

The Verifier writes each such fault in its proof file as `Wording: <section>: "<as posted>" -> "<replacement>"` (section `title` for the title; an empty left side adds text, an empty right side removes it). Its reply adds one line `Wording: <count>, in <file>` when there is at least one. A SHA in a replacement comes from the record, never from a guess.

The topic's role-name line and its pointer to "The rules" bullets (which no longer exist) are removed. The same holds for the description judgment inside the full pass at the pushed head. `references/verifier.md` does not change: the added reply line is stated in this topic and fits the reply's ten lines.

### 3. The Driver applies the fixes: `references/topics/closing.md`

- Step 1: apply the `Wording:` lines of the full pass before posting.
- Step 2: `VERIFIED` with `Wording:` lines: apply them, post the body again and go on, with no new pass. `NOT VERIFIED`: fix the description, those lines included, and start a new short pass, as today.
- Last paragraph ("The last edit of the PR body comes before the description pass …"): add a second exception beside the carried SHA marks, an edit that only applies the `Wording:` lines of that pass.
- The step note `closing: description pass VERIFIED at <sha7>` keeps its exact text (`references/topics/lost-context.md` and `scenario/run_scenario.py` name it).

### 4. The round's audit: `references/topics/inspector-audit.md`, `references/topics/cr-rounds.md`

- `inspector-audit.md`, the `pr-body.md` bullet: replace "Missing or an item failed: `blocking`" so that a missing file stays `blocking`, a failed item is `blocking` only as the card's "Blocking:" line (or the project's rule) says, and any other is `minor`. A `minor` item is `pr-body.md: <section>: <fault>; <words to change>`, within the 300 characters `references/inspector.md` allows. The topic adds no list of proof-form faults: those belong to the Verifier's description check. The Matrix and Carry bullets are unchanged.
- `cr-rounds.md`: the Driver applies a `minor` item on `pr-body.md` to the file, with no new `inspector`. An `APPROVE` is still recorded first. The rule for blocking items on `pr-body.md` is unchanged.

`references/inspector.md` does not change: `minor` keeps its limit of five. A fault past it is left to the Driver's read before each post (`references/topics/cr-ship.md`) and to the description pass.

### 5. Texts that assume "None" or the old layout

- `references/topics/cr-handback.md`: "When the body's Known gaps is not "None"" becomes "When the body's Known gaps lists a gap". The CLI already reads an absent section as no gap (`known_gaps`, `scripts/cli/src/chantier/commands/handback_text.py`), and its refusal text is unchanged.
- `docs/use-cases.md`, "Your pull requests' description": Internal references is last, outside the collapsed "Details" block; a section with nothing to say is left out.

### 6. Size guard: `scripts/cli/tests/test_help_topics.py`

Set the new figure in `_FIGURES` for each topic that grows. `inspector-audit` and `verifier-description` also have a ceiling in `CUT_FROM` (under 1,249 and 2,004 bytes; today 990 and 1,583): the new text stays under both.

`scripts/cli/tests/test_handback_text.py` reads the shipped template: it keeps `## Known gaps` with only a comment under it, so the test passes unchanged.

## Pending CRs on the same files

- `513-sc27-card-gates-process` (backlog P1) also edits `inspector-audit.md`, under the 1,249 ceiling of `CUT_FROM`. The second of the two to land owns the ceiling.
- `588-ci-is-the-gate` (batch) edits the comment of the "Local gates at `<sha7>`" box in `pr-template.md`, and `cr-ship.md`. If it lands first, keep its box comment when replacing the card; if second, it applies its comment on the new card. Its box value "None: the PR's CI is the pre-push gate" fills a Test plan box and is not an empty section.
- `590-close-no-pr-cr` (batch) also edits `cr-handback.md`: the second to land keeps both edits and sets the topic's figure.

## Decisions of `02-answers.md`

- The current PR output is good: all the template's sections stay; Internal references leaves the collapsed block; the rules for filling are lighter and the agent is left to it (section 1).
- The Inspector keeps its checks, more directly written; empty sections do not appear; the ticket and its verb are checked (section 1).
- The second audit draft is approved as it stands, and the Verifier's description pass follows the same rule (sections 1 and 2).
- "Corrige et poste": the pass stays `VERIFIED`, the Driver applies the replacements and posts with no new pass (sections 2 and 3). Nothing re-reads that last edit.
- Internal identifiers count as wording (section 2).
- The Inspector's round audit is lightened the same way (section 4).
- "Simple formulation" and finding 6: form faults of a recorded proof, a missing SHA included, do not block (section 2).
- Finding 7: a project's own PR rules give a replacement too, unless the rule says the fault refuses the PR (sections 1, 2 and 4).
- "Oui, refuser": a posted description that does not render is still refused by the Verifier, as today (section 2).
- "Non, ça bloque": a delivered change the description does not mention blocks, beside a gap left out (sections 1, 2 and 4).
- "Guide the agent, do not constrain it too much", and the kept point "lighten the check rather than add card text": no guidance is added for the writer.
- Finding 4 (what the Driver reads before its first draft): not chosen; the scope was reopened and the lighter card answers it. No reading step is added.
- The filed request: "for an outside reader" is the first rule of the card, the claims-from-evidence rule is its third, and the check before each post already exists (`cr-ship.md`).

## Out of scope

- Any CLI check, lint or refusal on the words of `pr-body.md`, and the wording of the `gaps:` refusal.
- A first-draft instruction in `references/cr-driver.md` or `cr-rounds.md`.
- Release PRs, the stack driver's records, commit messages.
- A review step of `Team:` (it audits no PR body).
- The sample bodies of `scenario/run_scenario.py` and `evals/kit/dry_run.py`, and the quiz `evals/quiz/cr-driver/J8-cr-driver-fix-required-body.json`.

## Evidence

- `just check` passes (topic figures, ceilings and the shipped-template test included).
- `just scenario` green: cards change, so the long gate is owed.
- At the head under test, `references/pr-template.md` is the approved text of `prototypes/pr-template.proposed.md`; the only difference allowed is the box comment of `588-ci-is-the-gate`, if it landed first.
- At the head under test, `help verifier-description`, `help inspector-audit`, `help closing`, `help cr-rounds` and `help cr-handback` printed by the CLI, quoted in the PR for each point of sections 2 to 5.
- The printed `verifier-description` and `inspector-audit` make no sentence fault and no proof-form fault a cause of refusal.
- The printed `verifier-description` refuses a description that does not render and one that leaves a delivered change out; the "Blocking" line of `references/pr-template.md` names a delivered change left out.
- A search of `references/` finds no text that still asks for "None" in a PR section or places Internal references in the fold. `references/topics/handback-refused.md` quotes the CLI's refusal (`Known gaps is not "None"`), which stays.
- No host and default matrix: the cards are the same on every host.
- Not provable before merge: fewer description passes. The next batch's retro counts them from the CRs' proof files (`NOT VERIFIED` description judgments) and their `Wording:` lines.

## Open questions

None.
