# Plan: the cards say what to use; the CLI says how (draft of 2026-12-12, for a critic)

Source: the read-only review `cards-review.md` (same folder), the user's words of 2026-12-12 ("une carte doit dire quel outil du CLI utiliser et lequel ne pas utiliser, pas comment le taper"; "il faut une cohérence des sous-commandes et qu'elles marchent pareil"; fear: a model that is not told to go through the CLI runs `git push` or `gh` itself), and the worked example (the "maximum reached" rule, `cr-driver.md:14` and `context_size.py:94-95`; diff in the chat).

## Goal
1. Less context read: fewer bytes in the cards every agent reads at its start, with no rule lost.
2. Less mental load: an agent keeps one rule of conduct per command, never a procedure to remember; the step it must take is on its screen when it needs it.
3. A CLI an agent can use directly: its sub-commands look and behave alike, so a rule learnt on one holds on the next.

## The three levels (the rule for every sentence of a card)
| Level | Read when | Holds |
| --- | --- | --- |
| 1. The card | always, at start | the role's goal; the conduct rule; the NAME of each chantier command to use, when, and the raw command not to use instead (`chantier push`, never `git push`); the floor |
| 2. The CLI's output | at the call | the exact form, arguments, the next step (`next:`), refusals |
| 3. A help topic | when a rare case starts | long procedures |
A sentence stays in a card if it answers "which tool do I take, which one must I not take?". It goes if it answers "how do I type this command?" and the CLI already prints that at the call (or can, in one line).

## Work, in order (each part is a CR; A before B, because a card never loses a step the CLI does not yet print)
- **A. The guideline and the CLI says the step.** A) `.agents/guidelines/cards.guidelines.md` with the three levels and the test above. B) Per command of the review's five changes, the CLI prints the step at the call: the context-maximum line (both cases: `maximum reached`; host that does not compact and tokens past the autocompact), `issues budget`'s next lines, the round and hand-back refusals (`rounds:` word), the study/CR Driver's end (stop background tasks), and the command forms the Chief of Staff and Foreman cards repeat. C) Tests that read the CLI line and the card together (the step named in the card exists in the CLI line).
- **B. The cards.** Apply the rule card by card, starting with the five of the review (context maximum in five Driver cards; `issue-griller` L17-19; `cr-path` L66/L68/half of L18; `study-driver` L21 and `cr-driver` L28; command forms in `chief-of-staff` L8-9 and `foreman` L23). Also add what the review found missing: `msg steering` in `cr-driver`, `release-driver`, `study-driver`; `next` in `study-driver` and `release-driver`; `log` for the Verifier and `inbox` for the Foreman in `roles.yaml`; fix `spec-writer.md:3` against `roles.yaml:223`; tell the Griller to read the project's rules; move chantier's own project rules out of the four worker cards every project reads. Bytes saved are re-counted by the cards' total-size test (the ceilings are 15 and 61 bytes from full today: lower them to the new size so the gain stays).
- **C. The sub-commands work alike.** An inventory of every sub-command: its flags (`--lease`, `--epoch`, `--batch`, `--note`, `--unit`), the way a refusal is worded (what, why, what to do), whether it prints a `next:` line, whether it appends to the journal, whether the same word means the same thing (`--note`, `--lease`, `--epoch`). Fix the differences that make an agent guess: one spelling per idea, one shape of refusal and of `next:`, and a test that fails when a new sub-command deviates (an inventory test, parametrized, fast). Differences that cannot be removed are listed in `help` as such.

## How it is measured (no claim without a number)
- Bytes: `references/` and `references/topics/` totals before and after; per role card; per role's start brief (`test_brief_bytes.py` caps).
- What the agent reads at start: tokens of each role's brief before and after (the brief's size is the real cost).
- Behaviour: the closing cost eval (`real-foreman`, stack, the frozen 5 CRs; run 8 and run 11 as references) must show no more raw `git push`, `gh pr` or forced commands from Drivers than before (count them in the transcripts), no more refusals, and a lower or equal start cost.
- Mental load: the number of distinct commands/flags a card asks the agent to type from memory (counted from the card text, before and after).

## Risks and how each is held
- A card loses a step the CLI does not print: A before B; a test per moved step.
- An agent goes around the CLI (raw `git`/`gh`): the card keeps the interdit; the eval counts raw commands.
- The CLI's line grows: each added line is bounded and counted in tokens.
- Tests comparing exact lines break: updated in A, listed in its PR.
- Cards differ per host (`agents/` and `com.github.copilot/agents/` identical bodies): both hosts edited together.

## Out of scope
A new CLI tool (none proposed: each change prints a line an existing command already prints near); the "Rare cases" lists in six cards (4,180 bytes) until a batch measures that they are read; the docs and diagrams.

## Revision after the critic (Fable 5.2, same day; its report: cards-plan-critic.md)
Verdicts: context reduced PARTLY (about 3,860 bytes of 688,485, 0.6 %; about 1.4 KB per CR Driver session; part B adds about 700 bytes back); mental load PARTLY (lighter where `next` walks, heavier for `note`, `phase`, `msg`, `lease hold`, `wait add`, `release go`, which print no form); CLI consistency NO (part C missed rows 1, 2, 5, 8, 9 and 12 to 15).
Changes taken:
1. Order: A (guideline + the steps the CLI prints), then C limited to rows 1, 3, 5, 8, 9 (one spelling of the unit, free text, a required `--lease` enforced by the parser, one exit code for usage errors, same for a missing argument; "also accepted" forms kept), then B (the cards), then the rest of C.
2. Change 1: print the step only when the maximum is reached (inside the existing test, `context_size.py:94-95`). Drop the "does not compact" case: `NO_COMPACT` is empty. Say that Copilot and T3 Code print `context: not measured`, so the step never shows there.
3. Change 3 (refusal that teaches): dropped, it contradicts "no more refusals".
4. Change 5: out of part A's CLI list; the topics already hold the forms.
5. Measure: count raw `git push` and `--force` only; `gh pr create|edit|ready` are the Driver's own procedure.
6. Part B adds `pruning-driver.md` (new, the largest Driver brief), the `SKILL.md` files and the wrappers.
7. The raw-push fear: the guard is `next`'s push step saying "never `git push`" beside the filled-in `chantier push`, the interdit added to the study and QA cards, and the eval's count. No rail (it cannot see a command that never calls chantier), no hook.
8. Part B's added rules (about 700 bytes) are counted in the net.
Open question for the user: may words added to an existing CLI line be justified without a measured cost? (AGENTS.md asks a measured cost for a new TOOL, not for a line.)
