# Requirements guideline: form of a requirement, scopes and standards

## Goal

`okfreq init` installs a shared guideline, `requirements.guidelines.md`, that people and agents
follow when they write requirements. It explains identities, lifecycle and markers, but says
little about what a good requirement looks like. A large project (1,336 requirement files) ended
up with statements holding several SHALLs, implementation details in titles, scopes that copied
its test groups, and requirements that specified only its additions to a standard without saying
so anywhere.

After this change the shared guideline tells an author, in any project:

- how to write a title, a statement and a user need, and where the rationale goes in each tier;
- what a scope is, and what it is not;
- what to specify, and what not to, when the product relies on a published standard.

## Decisions carried from `02-answers.md`

1. The text is edited in one place, the maintained copy
   `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`. The installed copy
   is refreshed with `okfreq init --force`, never edited.
2. The text is generic: no rule or name that belongs to Markdown OKF Studio. A project guideline
   may specialise each rule.
3. The form of a requirement is given per tier:
   - title: present tense, short, no imperative, no final period;
   - statement: one EARS sentence, one SHALL, one named subject;
   - user need: StRS only;
   - where the rationale lives in each tier;
   - no implementation detail in the title or the statement, unless it is the requirement itself.
4. A scope is a product capability, not a test group nor a process.
5. For a standard the product relies on, the library is presumed conformant, only additions and
   deviations are specified, known deviations are listed, and examples of the standard are linked
   as evidence.
6. Existing requirements do not become wrong. This is guidance for new and edited ones.
7. This CR lands before `wording-checks`, whose rules mirror this text, and `conformance-view`,
   whose fields will be named in this text later. The text describes no feature that does not
   exist yet.
8. The baseline is `origin/main` `5bfe42a` (0.21.0). Nothing here migrates Studio, and the release
   is out of scope.
9. The CR goes to the running batch, batch-03.
10. Two shipped texts that contradict the guideline are corrected here: the `title` description in
    the schema of a new project, and the "Scopes" row of the `okfreq-setup` skill. The imperative
    or noun titles in the commands people copy (README, how-to, tutorial, `operations.md`, help of
    `okfreq new`) are changed here too.
11. One sentence says that requirements about a project's own release or tooling go in a scope
    marked `apart: true`, never in a product scope.
12. The standard and its version are named in the scope's `description`. The test that runs the
    examples of the standard is linked from the project guideline. `conformance-view` later gives
    the standard its own field.
13. The reason of a SwRS is in its parent StRS, and the choice of a behaviour in `tiers/log.md`.
    The SwRS gets no rationale section.

## Today (`5bfe42a`)

In the maintained guideline:

- "While editing" says that the title is repeated as the first heading, and that EARS is the
  format of the statement, not of the title. Nothing describes the form of either.
- "Tier-specific authoring formats" lists the sections of each tier. The StRS has
  `### Rationale and constraints`. The SwRS must not have a stakeholder-constraints section, and
  nothing says where its rationale goes.
- "While editing" tells the author to choose a scope from its `description` in `config.yml`.
  Nothing says what a scope is.
- Nothing covers external standards.

Two other shipped texts say the opposite of decisions 3 and 4:

- `src/okf_schema/okfreq/core.py:525`, the schema that `okfreq init` writes into a new project,
  describes `title` as "Short, imperative summary of the requirement."
- `skills/okfreq-setup/SKILL.md:45` tells an agent to take the scopes from "test groups or suites
  if they exist, else top-level feature folders".

The commands that people and agents copy also show the old form of a title: "Export report",
"Write CSV", "Readable reports" and others, listed in section 4 of "What changes".

## What changes

### 1. The maintained guideline

Three new sections go between `## Granularity` and `## Identities`, in this order. The headings
are fixed, because the two later CRs refer to them. The wording below may be improved, but every
rule must stay and none may be added.

**`## Scopes`**

- A scope is a capability of the product, named as its users would name it. It is not a test
  group or suite, nor a process.
- Tests and scopes can be organised differently: `test_dirs` links them, and a new test group
  does not call for a new scope.
- A project that keeps requirements about its own release or tooling puts them in a scope marked
  `apart: true`, never in a product scope. This agrees with what okfreq already documents for
  `apart` (`docs/source/reference/okfreq-configuration.md:297` and the setup skill).

The existing bullet of "While editing" about choosing a scope stays where it is.

**`## Form of a requirement`**

It opens by saying that these rules guide the requirements written or edited from now on, that an
older requirement stays valid and is not rewritten only for its form, and that a project
guideline may specialise each rule (names of subjects, limits, extra sections).

| Part | StRS | SwRS |
|---|---|---|
| Title (`title`, repeated as the first heading) | Present tense, says what someone obtains: "A reader exports the selected rows" | Present tense, says what the software does: "The export writes the selected rows as CSV" |
| Statement (`description`, which `okfreq new` also writes under `### Normative behavior`) | One EARS sentence about an outcome the stakeholder observes | One EARS sentence about one observable response of the software |
| User need (`user_need` and `## User Need`) | The need behind the statement, in the stakeholder's words, without a solution | None |
| Rationale | `### Rationale and constraints` | No section of its own: see below |

Rules under the table:

- **Title:** short, not an imperative ("Export the rows"), no final period.
- **Statement:** one sentence in an EARS form (always true, `When`, `While`, `Where`, or
  `If … then`), with exactly one `SHALL` and one named subject. Use the same name for the same
  subject everywhere. Example: "When a reader requests an export, the service SHALL write the
  selected rows as UTF-8 CSV."
- **Several SHALLs:** refusals and boundaries of the same behaviour are scenarios of the SwRS. A
  second, unrelated behaviour is another requirement. This agrees with "Granularity".
- **Implementation detail:** no function, class, file or internal message name and no internal
  value in the title or the statement. Such a detail goes in the scenarios when it is observable,
  otherwise in the verification notes. It stays when it is the requirement itself, for example a
  public command name, an output format or a limit the user relies on.
- **Rationale of a SwRS:** its reason is the user need and the rationale of the StRS it derives
  from. Why a behaviour was chosen or changed goes in the `tiers/log.md` entry that names the
  SwRS. Do not add a rationale section to a SwRS.

The text gives no word or character limit: `02-answers.md` sets none, and `wording-checks` makes
the limits configurable.

**`## Standards the product relies on`**

- When a library or platform implements a published standard for the product, presume that it
  conforms. Do not restate the standard as requirements.
- Name the standard and its version in the `description` of the scope that relies on it, in
  `config.yml`.
- Specify only what the product adds to the standard and where it deviates from it.
- List the known deviations. Each is written in the requirement that describes the behaviour, and
  names the standard, its version, the section or example concerned, and what the product does
  instead. A deviation that is a defect also follows the "Known issue" rule of "Anchored to the
  code".
- Link examples of the standard as evidence: a test that runs an example of the standard carries
  the `@tests_req` marker of the requirement that specifies the addition or the deviation.
- An example that only shows plain conformance has no requirement to mark. The project guideline
  links the test that runs the examples of the standard.

Writing the deviation in the requirement follows the user's answer in `conformance-view`
(Q1, "Dans la requirement"). Here it is plain text: the guideline names no field for it, and does
not mention `follows`, a conformance view or a wording check.

**Existing sections.** "While editing" and "Tier-specific authoring formats" keep their rules.
Where they touch the same subject, they point to the new sections instead of repeating them.

### 2. The generated copies

- `requirements/guidelines/requirements.guidelines.md`: `just refresh-requirements-guideline`
  (which runs `okfreq init requirements --force`).
- `examples/okfreq-examples/requirements/guidelines/requirements.guidelines.md`:
  `just refresh-okfreq-examples`. Outside Linux, do not commit the
  `requirements-use-case-diagram.svg` that this recipe rewrites.

### 3. The two shipped texts that contradict the guideline

The project's product maintenance guideline requires the skills and scaffold defaults to agree
with the shared guide in the same change. Decision 1 says which copy of the guideline to edit; it
does not forbid these two corrections, which decision 10 confirms.

- `src/okf_schema/okfreq/core.py`: the `title` description in the schema of a new project becomes
  "Short present-tense name of the requirement: no imperative, no final period." No constraint is
  added, so validation does not change. Existing projects keep their schema, because
  `okfreq init --force` does not replace it. The example's `base.schema.yaml` follows through the
  recipe of section 2.
- `skills/okfreq-setup/SKILL.md`, row "Scopes": the scopes are the product's capabilities, as its
  users would name them. Top-level feature folders can suggest them; test groups, suites and
  processes are not scopes. The rest of the row (6 to 20 scopes, `id_token`) stays.

The other skills already send the agent to the installed guideline. They do not copy the new text.

### 4. The titles in the commands people copy

Each title below becomes present tense, without imperative or final period. The new titles are
proposals: their wording may be improved within the rules of section 1. The rest of each command
(description, user need, options) does not change.

| Place | Today | New title |
|---|---|---|
| `README.md:267` | "Export report" | "A user exports a portable report" |
| `docs/source/how-to/okfreq-build-requirement-base.md:49` | "Export report" | "A user exports a portable report" |
| `docs/source/how-to/okfreq-build-requirement-base.md:58` | "Write CSV" | "The export writes the selected rows as CSV" |
| `docs/source/tutorials/okfreq-traceability.md:187` | "Export portable reports" | "A user exports portable reports" |
| `docs/source/tutorials/okfreq-traceability.md:190` | "Serialize selected rows as CSV" | "The export returns the selected rows as CSV" |
| `docs/source/tutorials/okfreq-traceability.md:440` | "Export an empty selection" | "An empty selection returns an empty CSV string" |
| `skills/okfreq/references/operations.md:14` | "Export reports" | "A user exports portable reports" |
| `skills/okfreq/references/operations.md:17` | "Write CSV" | "The export returns CSV" |
| `src/okf_schema/okfreq/cli.py:196`, help of `okfreq new strs` and `okfreq new swrs` | "Readable reports" | "A user reads the requirement coverage" |

The tutorial repeats its three titles as the first heading of the bodies it gives (lines 217, 236
and 451). These headings change with the commands, because a heading repeats the title verbatim.

### 5. Documentation, requirements and tests

- `docs/source/how-to/okfreq-build-requirement-base.md`: the paragraph that sums up the baseline
  guideline gains the form of a requirement, the meaning of a scope and the rule on standards, in
  two or three sentences.
- `docs/source/reference/okfreq-frontmatter.md`: the `title` row says present tense, no
  imperative, no final period.
- `docs/source/explanation/project-feature-coverage.md`: the row "Single requirements guideline"
  names the new sections and their test.
- `requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-002.md`, whose marker the maintained
  guideline already carries, gains scenario S5: the installed guideline states the form of a
  requirement per tier, what a scope is and how to treat a standard. Its other text does not
  change. Generated fields come from `okfreq update-coverage`, and a dated entry goes in
  `requirements/tiers/log.md`.
- `tests/test_skill_resources.py`: a test marked `@tests_req SwRS-OKFSCHEMA-OKFREQ-002#S5` reads
  the shipped guideline and checks the three headings and the key phrase of each rule, next to
  `test_packaged_guideline_teaches_the_acceptance_paths_mode`. The setup skill's test also checks
  the new "Scopes" row.
- `tests/test_okfreq.py`: the test of the files written by `okfreq init` checks the new `title`
  description.

The pull request says why each surface it leaves alone is unaffected, as the product maintenance
guideline asks.

## Out of scope

- Any automatic check of these rules (`wording-checks`).
- Any field, configuration entry or report about a standard (`conformance-view`).
- Rewriting existing requirements: this repository's own, the example's or Studio's. Many titles
  here are imperative ("Validate OKF bundle structures") and stay as they are.
- New sections in the bodies that `okfreq new` generates.
- Rules in `requirements/guidelines/project.guidelines.md`: this repository adds none.
- The release and its notes.

## Evidence

- **C1**: the maintained guideline at the head has the three sections, in order, between
  "Granularity" and "Identities", and a reader finds each rule of decisions 3, 4, 5 and 6 in them.
  The check quotes the sentence that carries each rule.
- **C2**: the new test reads the shipped guideline and passes. It fails when the guideline of
  `5bfe42a` is put in its place.
- **C3**: the new text is generic. It holds no Studio name, scope, actor or limit, and no mention
  of a wording check, a conformance view or the `follows` entry.
- **C4**: no existing rule of the guideline is lost or contradicted. The diff against `5bfe42a`
  shows additions, and only pointers in "While editing" and "Tier-specific authoring formats".
- **C5**: `okfreq init` in an empty folder installs a guideline with the three sections and a
  `base.schema.yaml` with the new `title` description.
- **C6**: in a project created with 0.21.0, `okfreq init --force` replaces the guideline and leaves
  the schema, the configuration and the requirements byte for byte. `okfreq validate` gives the
  same result before and after, imperative titles included.
- **C7**: the repository's copy is the output of `okfreq init --force`
  (`test_repository_guideline_is_the_installed_shipped_text` passes), and the example's copy is
  identical to it.
- **C8**: the `okfreq-setup` skill, once installed by `install_skill_family`, defines scopes as
  product capabilities and no longer proposes test groups or suites.
- **C9**: under `requirements/tiers/`, only `SwRS-OKFSCHEMA-OKFREQ-002.md`, `log.md` and generated
  content differ from `5bfe42a`. `okfreq lint requirements --check --check-links --project-root .`
  and `okfreq update-coverage requirements --check` pass.
- **C10**: `just preflight` passes, the documentation build included. Any step that cannot run on
  the machine is named with its reason.

## Questions for the Chief of Staff

1. **Other texts that show the old form.** Two parts:
   - Section 3 corrects the schema description and the setup skill, which state the opposite of
     the new rules. Do you confirm? If not, section 3, C8 and the schema part of C5 go away.
   - The commands that people and agents copy still use imperative or noun titles ("Export
     report", "Write CSV", "Readable reports"): `README.md:267`,
     `docs/source/how-to/okfreq-build-requirement-base.md:49` and `:58`,
     `docs/source/tutorials/okfreq-traceability.md:187`, `:190` and `:440`,
     `skills/okfreq/references/operations.md:14` and `:17`, and the help of `okfreq new`
     (`src/okf_schema/okfreq/cli.py:196`). Should this CR change them? They are not in the
     specification today. Recommended: yes, here. `wording-checks` turns its rules on as warnings
     in new projects, where these commands could then trigger one.
2. **Requirements about the project's own release or tooling.** Decision 4 says that a scope is
   not a process, but okfreq already documents `apart: true` for a scope that "is not a product
   area, such as the project's own release" (`docs/source/reference/okfreq-configuration.md:297`
   and the setup skill). Recommended sentence: "A project that keeps requirements about its own
   release or tooling puts them in a scope marked `apart: true`, never in a product scope."
   Without it, the guideline and the documentation disagree.
3. **Where the presumption of conformance is written.** Only additions and deviations have a
   requirement, so neither the presumption nor an example that simply passes has a requirement to
   attach to. Recommended: the scope's `description` in `config.yml` names the standard and its
   version, and the project guideline links the test that runs the examples. The alternative is
   one SwRS per standard ("conforms to X, except …") that carries the markers, which bends
   decision 5.
4. **Rationale of a SwRS.** The answers ask for a place in each tier without naming it. The text
   proposed in section 1 follows the existing rules: the parent StRS for the reason, and
   `tiers/log.md` for the choice of a behaviour. Do you confirm? The alternative is an optional
   rationale section in the SwRS.
