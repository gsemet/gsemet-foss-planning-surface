# Split the PR template between the Driver and the Inspector

## Goal

The user, 2026-12-10: « S'il reste du nettoyage il faut le lancer maintenant ». Simpler cards and
less context read. This CR is part D of the Fable recheck of the card cleanup
(`intake/fable-recheck.md`, section 3, "CR D"): `pr-template.md` is read whole by every Inspector
that only needs its audit list. Each reader gets its own file, served by `chantier help`, and the
help name `pr-template`, asked for and missing in the run-11 eval, answers.

## The measure behind it

The recheck asked for a transcript check before specifying; it was done on the run-11 eval's
transcripts (`~/.claude/projects/C--Users-gaeta-Projets-chantier-eval-real-foreman-2026-12-09`,
49 transcripts, the `Read` calls whose input names `pr-template`):

| reader | whole-file `Read` of `pr-template.md` | other calls naming it (Glob, Bash) |
|---|---:|---:|
| Inspectors (11 agents, 5 CRs) | 14, none with `offset` or `limit` | 10 |
| CR Drivers (delegated threads) | 3 | 4 |
| Verifiers | 2 | 2 |

So the deduction holds: about 14 × 6,102 ≈ 85 KB of `pr-template.md` read by Inspectors in one run,
of which they need the audit list only (about 1 KB). The Inspectors also search for the file
(Glob, Bash), since the card only links it by a relative path.

## What changes

### 1. `skills/chantier/references/pr-template.md`: the Driver's part only

- Keep, unchanged in substance: the opening line, "Scope and precedence", "The rules", "The
  template" (the fenced `markdown` block, byte for byte: `test_handback_text.py`'s
  `test_the_shipped_pr_template_holds_no_gap_until_a_bullet_is_added` reads it), and "A customised
  version".
- Remove "## The audit" (its nine items, its "Blocking:" line and its project-template sentence):
  they move to `pr-audit.md` (2).
- The opening line no longer says "checked by the Inspector" by its own text; it names the audit
  file: the description a CR Driver writes, audited against [pr-audit](pr-audit.md).
- "A customised version": the project's guideline and template start from this file **and**
  `pr-audit.md`; once merged, the project's version ranks above both.
- Target: about 4.5 KB (today 6,102 bytes). No rule of "The rules" is cut.

### 2. New `skills/chantier/references/pr-audit.md`: the audit list

- Holds, moved word for word from `pr-template.md` "## The audit": the nine items, the "Blocking:"
  line (a false or unproven claim, a delivered change or a gap left out, a decision invented or
  dropped, a missing ticket, the Review box checked with no recorded pass; the rest a fix named,
  never blocking), and "With a project template or PR rules, check its sections as it asks".
- One opening line: the audit of a CR's `pr-body.md`, run by the Inspector on each round and by
  the CR Driver before each post; with a project template or PR rules, those rank above it.
- About 1 KB. It names no host tool and no forge command.

### 3. Two help topics in `skills/chantier/references/topics.json`

- `pr-template`: readings `["pr-template.md"]`, roles `cr-driver` and `chief-of-staff` (its "A
  customised version"), trigger: writing `pr-body.md` from the shipped template. A root file as a
  reading is already allowed (`sync` reads `sync-checkout.md`).
- `pr-audit`: readings `["pr-audit.md"]`, roles `inspector` and `cr-driver`, trigger: auditing
  `pr-body.md`.
- Neither carries `review_by`.

### 4. The pointers that send a reader to the file

- The Inspector's pointer to the audit list, `[pr-template.md](../pr-template.md)'s audit list`,
  becomes `$CHANTIER help pr-audit`. Today it stands in `topics/inspector-audit.md`; if the CR
  "the pages every worker reads enter its card" (recheck part A, before this CR in the stack) has
  moved that sentence into `inspector.md`, the change is made there. Either way the Inspector's
  rule is otherwise unchanged (a missing `pr-body.md` blocking; a failed item blocking only as the
  "Blocking:" line or the project's rule says; the `pr-body.md: <section>: <fault>; <words to
  change>` form).
- `topics/cr-ship.md`: "title and `pr-body.md` from the project's PR template, else the shipped
  one" names the shipped one as `$CHANTIER help pr-template`; "read `pr-body.md` once against the
  template's audit list" names `$CHANTIER help pr-audit`.
- `cr-driver.md` "Rare cases" list: add `pr-template` (writing `pr-body.md`) and `pr-audit` (the
  check before each post), in the list's form.
- Left as they are, since they stay true: `concepts.md` ("Tracker issue", linking `pr-template.md`
  for `## Issues References`), `chief-of-staff.md` (its link to "A customised version"; the recheck
  keeps this card untouched on purpose, five open CRs edit it), `topics/closing.md` and
  `topics/restart.md` ("the PR template"), `release-template.md`, `evals/SCORECARD.md` J25 (the CI
  box stays in the template).
- `CONTRIBUTING.md` (the references paragraph and the tree): `pr-template.md` is the default PR
  description a CR Driver writes, `pr-audit.md` the list the Inspector and the Driver audit it
  against.

### 5. The size figures

- `skills/chantier/scripts/cli/tests/test_help_topics.py` `_FIGURES`: add `pr-template` and
  `pr-audit` at their printed size (`help <topic> --host claude`, LF); change `inspector-audit`'s
  only if its text changed (here, or already in part A).
- `test_brief_bytes.py`: the Inspector's and the CR Driver's figures move only by the pointer
  words; set them to the measure in the same PR.

## Decisions (`02-answers.md`)

- cards-template-Q1: started now on the user's word; the scope is the recheck's section for this
  CR (part D); destination the running batch, batch-35; no spec critic (card text moved and a size
  test; the recheck reviewed the scope).

## Out of scope

- Moving the audit list into `inspector.md` itself (see question 1).
- A help name `pr-body` (see question 2).
- The other parts of the recheck: A (worker pages into their cards), B (the CR Driver's path in
  one page), C (the total that guards the size).
- `chief-of-staff.md`, `release-template.md`, the release PR's form, the Verifier's
  `verifier-description` (it holds its own checks of the posted description and does not use the
  audit list).
- Any change to the template's sections, the rules or the audit items' meaning.

## Evidence

1. A test (in `test_help_topics.py`, or `test_card_homes.py` if that is where a card's content is
   pinned) reads the two shipped files at the head under test and asserts:
   - `pr-template.md` has no `## The audit` heading and still holds the fenced template and the
     sections "Scope and precedence", "The rules", "A customised version";
   - `pr-audit.md` holds the nine audit items and the "Blocking:" line, each as it stood in
     `pr-template.md` at the CR's base (the before text quoted in the test, so a lost item fails it).
2. `chantier help pr-template` and `chantier help pr-audit` print the files whole; `help --for
   inspector` lists `pr-audit`; `help --for cr-driver` lists both (the existing
   `test_every_topic_resolves_on_every_host` and `test_for_lists_only_that_roles_topics` cover the
   mechanics once the topics exist).
3. `test_card_names.py` and `test_help_topics.py` pass; no card, topic or doc links
   `pr-template.md` for its audit list (`rg "audit list" skills/chantier/references` shows only
   `pr-audit` pointers).
4. Sizes, in the PR: `pr-template.md` before and after (6,102 bytes → about 4.5 KB), `pr-audit.md`
   (about 1 KB). The read saved is checked by the batch's closing cost eval (Inspectors' reads of
   `pr-template.md` go to zero; their `help pr-audit` calls replace them).
5. `just check-changed <base>` green.

## Questions for the Chief of Staff

1. The recheck's logic for part A (text every worker reads at each start goes into its card)
   would put the 1 KB audit list straight into `inspector.md`, saving the Inspector's `help` call;
   the recheck's part D asks for its own file, which the Driver also reads. This spec follows part
   D (own file, served by `help pr-audit`). Keep that, or inline it in the Inspector's card and
   have the Driver read `help pr-audit` alone?
2. Run 11 also asked `help pr-body` once. Add `pr-body` as a second name of `pr-template`, or leave
   it to the near-miss suggestion of an unknown topic?
