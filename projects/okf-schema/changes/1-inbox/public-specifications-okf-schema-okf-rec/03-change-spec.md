# docs: public specifications for OKF-schema, OKF-KB and OKF-REC

## Goal

Three public specifications, written as Markdown in `docs/spec/`, tell an agent exactly what to do
for each format: OKF-schema, OKF-KB and OKF-REC. They are technical and carry precise examples.
Beside them, the Sphinx documentation (`docs/source/`) gains one section per specification for
human readers: why it exists, a short presentation, separate sections and concrete examples, in
plain human language.

This is a documentation change. No command, schema, message, validation code or packaged file
changes its behaviour.

Code base: `main` at 867ad5b (0.19.0). `docs/spec/` does not exist there.

**Names.** The request says OKF-schema, OKF-KB and OKF-REC. The commands are `okf-schema`, `okfkb`
(also `okf-schema kb`) and `okfreq` (also `okf-schema req`). Each document gives its format's
name and its command once at the top, then uses the command name only for the command.

**Working choices.** Text marked *(working choice, Qn)* is not decided by the request or the
answers. It is the recommendation of question Qn at the end, written in so the text can be read
whole. It must be confirmed before the CR is coded.

## Decisions (from the grill)

| Answer | Decision | Where it applies |
|---|---|---|
| public-specs-Q1, Complete | The OKF-schema specification says what OKF-schema adds to OKF 0.2 (why, what, benefit) and points to OKF 0.2 for the rest. | Area 1 |
| public-specs-Q2, Language | English everywhere: the specifications and the human pages. | Areas 1 to 4 |
| public-specs-Q4, Humanizer | The human pages are edited with `blader/humanizer` (MIT), installed as the user skill `~/.claude/skills/humanizer`. | Area 4 |
| public-specs-Q3, Style source | The coding agent reads agent-plugins.org online and takes its structure and tone. | Area 4 |

From the request itself: OKF-KB and OKF-REC are both self-contained; the OKF-REC human section has
a part on tracing in code; everything stays in this repository for now.

## What changes

### Common to the three specifications

Files *(working choice, Q4)*: `docs/spec/okf-schema.md`, `docs/spec/okf-kb.md`,
`docs/spec/okf-rec.md`.

Each one:

- is plain Markdown that reads correctly on GitHub: no MyST directive, no Sphinx role;
- opens with its name, its command, the OKF version it builds on and the `okf-schema` version it
  describes;
- defines how it uses MUST, SHOULD and MAY (RFC 2119), and its terms, before the first rule;
- describes what the code does at the head of this CR, checked against the source and the JSON
  Schemas rather than copied from the existing pages *(working choice, Q2)*;
- states each rule so that an agent can act on it: the field or file, the accepted values, who
  writes it (author or tool), the command that checks it, and the code or message reported when it
  is broken;
- gives at least one complete valid example and one invalid example for each document type or
  mechanism it defines, with the exact finding the invalid one causes;
- ends with a conformance checklist, then the reasons for the main choices;
- is not added to the wheel or to the skills: the skills stay usable without `docs/`.

An example that a test runs has an HTML comment just above its code fence, such as
`<!-- example: finding-valid -->`. GitHub does not show it, and the tests find the block by it.

### 1. `docs/spec/okf-schema.md`: what OKF-schema adds to OKF 0.2

It links directly to the OKF 0.2 text. *(working choice, Q1)* The link is pinned to the upstream
revision that the bundled copy `skills/okf-schema/references/okf-v0.2.md` matches, whitespace
aside:
`https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/62432a095456147ee71e70ac6e4dc0d2dea3ac30/okf/SPEC.md`.
A link to `main` would change meaning when upstream moves.

It does not restate OKF 0.2; it names the section concerned. For each addition it gives three
things: why it exists, what it is, and what it brings. The additions to cover:

1. **Schema selection.** `type` selects `_schema/<type>.schema.yaml`, `.json` or `.json5`. A
   schema violation is E4; an unregistered type is W6, which fails only with `--strict`. Unknown
   fields are accepted or refused by the schema's `additionalProperties`. Schema files that yield
   no schema are I1 or W17.
2. **Formatting by `okf-schema lint`.** Nested lists are flattened and block lists become inline;
   comments, key order and quotes are kept. `--check` and `--diff`.
3. **Managed links.** Generated `links` and `backlinks`, `--no-links`, and the preference for
   relative links.
4. **File references, `x-okf-link`.** The five `resolution` values (`document-relative`,
   `bundle-relative`, `project-relative`, `bundle-relative-stem`, `filename-stem`), the two
   `syntax` values (`plain`, `wikilink`), and the opt-in check: `--check-links`, `--project-root`,
   `--bundle-root`.
5. **Projection for plain OKF readers.** `link-projection` and the generated section between
   `<!-- okf:links:start -->` and `<!-- okf:links:end -->`; `x-okf-status-projection` and the OKF
   `status` values `draft`, `stable` and `deprecated`.
6. **Provenance, trust and staleness checks** on `generated`, `sources`, `verified` and
   `stale_after`, and `okf-schema trust`.
7. **Reserved files.** The checks on `index.md` and `log.md`.
8. **Findings.** The full list of codes, E0 to E11, W0 to W18 and I1, each with its level and the
   rule it reports. `docs/source/reference/validation-codes.md` stays the detailed reference.
9. **Where OKF-schema is stricter than OKF 0.2, or differs from it.** One table: the OKF 0.2
   section, what OKF says, what OKF-schema does, the code. It includes at least the known cases:
   E7 asks for `generated.at`, while OKF 0.2 requires `by`; E6 refuses a nested `log.md` that OKF
   0.2 allows; E3 and E5 refuse what OKF 0.2 does not; and W7 and W13 warn on the upstream
   specification's own example. Each is re-checked against the code at the CR's head: a case fixed
   by then is left out.

### 2. `docs/spec/okf-kb.md`: OKF-KB, self-contained

A reader needs no other document, the OKF specification included, to write a valid OKF-KB
document. The few OKF rules it relies on (frontmatter, `type`, `index.md`, `log.md`, `generated`,
`sources`, `verified`, `status`, `stale_after`) are restated briefly. It covers:

- the bundle layout, and the seven layers with their nine types and folders:

  | Layer | Types | Folders |
  |---|---|---|
  | Storage | Finding | `findings/` |
  | Testing | Hypothesis, Experiment | `hypotheses/`, `experiments/` |
  | Semantic | Concept, Structure | `concepts/`, `structures/` |
  | Governance | Principle | `principles/` |
  | Operational | Playbook | `playbooks/` |
  | Planning | Outcome | `outcomes/` |
  | Lookup | Reference | `reference/` |

- how to choose the type, as a decision an agent can follow, with the "do not use it for" cases;
- the common fields (`type`, `title` and `description` are required), then for each type its
  required and optional fields and its `kb_status` values, taken from
  `src/okf_schema/data/kb/_schema/*.schema.yaml`, with a complete valid document;
- the difference between `status` (OKF) and `kb_status` (internal to the knowledge base);
- the rule that a Finding's claim and body never change: a correction is a new Finding with
  `contradicts` or `supersedes`, and the old one receives only `kb_status`, `contradicted_by` or
  `superseded_by`;
- `derived_from`, written by the author as bundle-relative paths without extension; `derives_to`,
  generated by `okfkb update`; W14 when the graph is stale or invalid;
- who may do what: a Principle needs human agreement, and promoting a Hypothesis to a Concept or
  a Structure is a human decision;
- the order in which an agent reads the bundle, and the `okfkb` commands of the workflow.

Where the packaged guideline
(`src/okf_schema/data/kb/guidelines/knowledge-base.guidelines.md`) asks for more than the schemas
enforce, the text says which is which. Example: the guideline lists `generated.at` among the
required fields of a Finding; the Finding schema does not require `generated`.

### 3. `docs/spec/okf-rec.md`: OKF-REC, self-contained

The same rule: no other document is needed to write requirements, trace them and read the result.
It covers:

- the layout: `config.yml`, `guidelines/`, and `tiers/` with `_schema/`, `index.md`, `log.md`,
  `strs/` and `swrs/`; scopes with their source and test folders;
- StRS and SwRS, their IDs and the rule that an ID is never reused, `derives_from`, `depends_on`,
  `relates_to`, `superseded_by`;
- every frontmatter field with who writes it. The generated ones are `derived_by`, `supersedes`,
  `implemented_in_files`, `tested_in_files`, `accepted_in_files`, `default_owner_email`, `status`
  and `verified`;
- the lifecycle `req_lifecycle` and its projection on `status`: `draft` gives `draft`; `proposed`
  and `approved` give `stable`; `deprecated` and `superseded` give `deprecated`; and approval as
  the owner's decision;
- `scenarios: [{id: S1, title: ...}]` and the matching scenario headings in the body;
- the three values of `strs_test_coverage_mode`: `linked-swrs` (default),
  `linked-swrs-and-validation-test`, `linked-swrs-and-acceptance-paths`;
- the traceability markers, as exact rules:

  | Link | Marker, with the default prefixes | Read in |
  |---|---|---|
  | A source points to the requirement it implements | `@implements_req <SwRS-ID>` | `source_dirs` |
  | A test traces a software requirement, or one of its scenarios | `@tests_req <SwRS-ID>` or `@tests_req <SwRS-ID>#S<n>` | `test_dirs` |
  | A test traces a path of a stakeholder requirement | `@tests_req <StRS-ID>#S<n>` | `test_dirs` |
  | An acceptance test accepts a path of a stakeholder requirement | `@accepts_req <StRS-ID>#S<n>` | `test_dirs` |
  | A software requirement points to its stakeholder requirement | `derives_from` in the frontmatter | the requirement file |

  A marker starts its line, after optional indentation and an optional comment opener (`#`, `//`,
  `/*`, `*` or `<!--`). A marker after code on the same line is not read. One marker names one
  ID. Prefixes and the ID pattern can be changed in `config.yml`;
- what each mistake produces: an unknown ID, a source marker on a StRS, an undeclared or missing
  scenario fragment, `@accepts_req` on a SwRS, W003 and W004;
- the fact that a marker is a link and does not prove that a test ran or passed. Reports say so
  with `execution_evidence: not_collected`;
- the `okfreq` workflow: create, link, `update-coverage`, `lint`, validate, report, supersede,
  retire.

### 4. Human pages in the Sphinx sources

One section per specification, in a new `docs/source/specifications/` folder *(working choice,
Q4)*: `index.md`, `okf-schema.md`, `okf-kb.md` and `okf-rec.md`.

**Structure and tone.** The coding agent first reads agent-plugins.org online: the home page,
`/specification`, and the guides `/plugin-authors/build-an-agent-plugin` and
`/client-implementers/implement-an-agent-plugins-client`. If the site cannot be read, it says so
in its hand-back instead of imitating it from memory. At the time of writing, the home page
explains the problem before the solution, shows the package as a directory tree followed by short
explanations, then offers paths by reader. The guides show code first, then the rules, then the
next steps. The pages take that structure and tone; they copy no text.

Each page has, in this order:

1. why: the problem a reader has without it;
2. a brief presentation: what it is, in a few sentences, and a small directory tree;
3. separate sections, one idea each, each with a concrete example;
4. where to go next: the full specification, the tutorial, the command reference.

**OKF-REC: "Tracing in code".** This section follows one small feature from end to end, with the
real file content at each step:

- a stakeholder requirement with one path, `S1`, and a software requirement derived from it;
- a source file that points to the software requirement (`@implements_req`);
- a test that traces the software requirement, then one of its scenarios (`@tests_req`);
- a test that traces the stakeholder path (`@tests_req <StRS-ID>#S1`);
- an acceptance test that accepts the same path (`@accepts_req <StRS-ID>#S1`);
- what `okfreq` then reports, and what it reports when one link is missing.

The request says "an accepting test points to a test". No marker links a test to another test
today: `@accepts_req` names a stakeholder path. The page therefore shows how the two tests meet
through the same path ID, and does not claim a direct link *(working choice, Q3)*.

**Language.** English. Once the content is right, each page is edited with the `humanizer` skill.
The edit keeps code blocks, commands, identifiers, field names, codes, numbers and quotations
exactly as they were. The specifications in `docs/spec/` do not go through it: the request asks
for it on the human pages only.

**Links to the specifications.** `docs/spec/` is outside the Sphinx source folder, so a relative
link to it would fail the build (`sphinx-build -W`). The pages link to
`https://github.com/gsemet/okf-schema/blob/main/docs/spec/<file>`.

### 5. Navigation and the project's other surfaces

- `docs/source/index.md`: one card and one entry in the hidden table of contents for the new
  section.
- `README.md`: one short link to each specification and to the human section.
- `docs/source/reference/okf-schema-vs-spec.md`: a link to `docs/spec/okf-schema.md`. Its known
  errors belong to another CR (see "Out of scope").
- `docs/source/explanation/project-feature-coverage.md`: one row for the public specifications and
  the tests that check them.
- `requirements/`: no new requirement and no new marker, because no behaviour changes. The
  specifications and human pages are added to the authored `documentation_files` of the SwRS whose
  contract they describe, at least SwRS-OKFSCHEMA-CORE-009 (projection), SwRS-OKFSCHEMA-OKFKB-003
  (Findings) and SwRS-OKFSCHEMA-OKFREQ-008 (requirements guidance). Generated fields and indexes
  are refreshed by `okfreq`, not by hand. `requirements/tiers/log.md` gets one entry.
- Not affected, with the reason to give in the pull request: the runtime (no behaviour change);
  `skills/` (they must work without `docs/`, and no command changes); scaffold data in
  `src/okf_schema/data/` (no rule changes); `examples/` (the new examples live in the documents and
  are run from there); packaging and CI (the wheel and sdist do not ship `docs/`, and the new tests
  run with the existing suite).

A fault found in the code while writing is reported in the hand-back, not fixed here.

## Out of scope

- Moving each specification to its own Git project, with a small website. The request puts it
  later.
- Any change to the code, the JSON Schemas, the messages or the packaged guidelines, including a
  new marker that would link a test to a test.
- Correcting the deviations from OKF 0.2. Other CRs of this project's inbox own them:
  `vs-spec-page-gaps`, `nested-log-md-e6`, `generated-required-by`, `spec-example-warnings`,
  `scaffold-teaches-timestamp`, `stale-after-bare-date`, `index-drops-authored-sections`.
- Compatibility with OKF 0.3: CR `okf-03` (see Q1).
- Rewriting the existing tutorials and reference pages.
- Translations.

## Evidence

New file `tests/test_public_specs.py`. Every test reads the real files of the repository at the
head under test, `docs/spec/*.md` and `docs/source/specifications/*.md`, never a copy of their
text. Bundles are built in a temporary folder from the blocks read there.

1. **Examples are true.** Each block marked `<!-- example: ... -->` is written into a temporary
   bundle and run through the real commands or API. Valid examples give no error and no warning,
   unless the text announces one. Each invalid example gives exactly the code or message the text
   states. The test fails if a specification has no marked valid example or no marked invalid one.
2. **OKF-schema is complete.** The codes listed in `docs/spec/okf-schema.md` are the same set as
   those in `docs/source/reference/validation-codes.md`. The `resolution` and `syntax` values
   listed are those the code accepts.
3. **OKF-KB matches its schemas.** For each of the nine types, the required fields and the
   `kb_status` values in `docs/spec/okf-kb.md` are those of
   `src/okf_schema/data/kb/_schema/*.schema.yaml`.
4. **OKF-REC matches the tool.** The documented markers, coverage modes, lifecycle values and
   generated fields are those of a project created by `okfreq init`. The source, test and
   acceptance files shown are scanned by `okfreq`, and the report holds the links the text
   describes. The same is done for the human "Tracing in code" section.
5. **Links hold.** Every relative link and anchor in `docs/spec/` resolves. Every link from the
   human pages to `docs/spec/` names a file that exists in the repository. Tests make no network
   call.
6. **Self-contained.** `docs/spec/okf-kb.md` and `docs/spec/okf-rec.md` define every field and
   command they use. This is a reading check: the reviewer, given only that file, writes one valid
   document of each type and traces one requirement, then validates the result with the CLI.
7. **The documentation builds.** `sphinx-build -W -b html docs/source docs/_build/html` ends
   without a warning, and the three pages are reachable from the home page.
8. **Style.** The hand-back names the agent-plugins.org pages read and confirms the humanizer pass
   on each human page. A comparison before and after that pass shows no change in code blocks,
   commands or identifiers.
9. **The project's gate.** `just preflight` passes, and the diffs it generates are reviewed.

What is documented does not depend on the host, so there is no host matrix. The new tests must
pass on the systems of the existing CI (Linux, macOS, Windows): they read files as UTF-8 and
compare paths in POSIX form.

## Questions for the Chief of Staff

- **Q1. Which OKF version, and in what order with `okf-03`?** The answers of this CR say OKF 0.2.
  The CR `okf-03` is sent to the same batch, batch-02, and its answers make OKF 0.3 the target
  while 0.2 bundles stay readable. If `okf-03` lands first, a specification that says "adds to OKF
  0.2" is out of date on the day it is published; if it lands second, it must update these files.
  Recommendation: keep 0.2 as answered, land this CR first, and have `okf-03` update the
  specifications. The other choice is to land after `okf-03` and write for 0.3, which changes
  answer public-specs-Q1. In both cases, is a link pinned to an exact upstream revision right?
- **Q2. Do the specifications describe today's behaviour, deviations included?** Several inbox CRs
  will change rules that the OKF-schema specification must state. Recommendation: describe the code
  at this CR's head, list the deviations in one table, and let each later CR update the
  specification with the code. The other choice is to wait for those CRs. Related: when a
  specification and the code disagree later, which one is right?
- **Q3. What does "an accepting test points to a test" mean?** Today `@accepts_req` points to a
  stakeholder path (`StRS-ID#S<n>`), and nothing links a test to a test. Recommendation: document
  what exists, two tests meeting on the same path. If the user wants a direct link, it is a new
  feature and needs its own CR.
- **Q4. File names and place in the documentation.** Recommendation: `docs/spec/okf-schema.md`,
  `okf-kb.md` and `okf-rec.md`, and a new top-level section "Specifications" in
  `docs/source/specifications/`. Is that right, and is "OKF-REC" the public name, beside the
  command `okfreq`?
- **Q5. Does each specification have its own version number?** Recommendation: not yet; each names
  the `okf-schema` version it describes, and gets its own number when it moves to its own project.
- **Q6. Is an intent file missing?** The CR folder has no `01-intent.md`. This text relies on
  `intake/request.md` and `02-answers.md` only. Is there an intent recorded elsewhere that should
  be taken into account?
