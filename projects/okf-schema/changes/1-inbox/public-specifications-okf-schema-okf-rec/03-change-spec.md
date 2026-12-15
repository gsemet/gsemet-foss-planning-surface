# docs: public specifications for OKF-schema, OKF-KB and OKF-REC

## Goal

Three public specifications, written as Markdown in `docs/spec/`, tell an agent exactly what to do
for each format: OKF-schema, OKF-KB and OKF-REC. They are technical and carry precise examples.
Beside them, the Sphinx documentation (`docs/source/`) gains one section per specification for
human readers: why it exists, a short presentation, separate sections and concrete examples, in
plain human language.

The specifications describe the target: what each format should be, relative to OKF 0.3. Where the
code does not do it yet, the code catches up in other CRs, and the specification names the gap.

This is a documentation change. No command, schema, message, validation code or packaged file
changes its behaviour.

**Names.** OKF-schema, OKF-KB and OKF-REC are the public names. The commands are `okf-schema`,
`okfkb` (also `okf-schema kb`) and `okfreq` (also `okf-schema req`). Each document gives its name
and its command once at the top, then uses the command name only for the command.

## Order: after `okf-03`

This CR starts once the CR `okf-03` (folder `okf-0-3-compatibility-for-okf-schema-and`, same
batch) is merged, and its branch starts from a `main` that holds it. `okf-03` moves the three
tools to OKF 0.3.

The code was read for this text at `main` 867ad5b (0.19.0), before `okf-03`. The coding agent
therefore reads again, at its own base, every name, code number and message used below. In
particular, `okf-03` may renumber the validation codes, so this text names the rules and gives
today's numbers only as a help.

What `okf-03` decided, and these specifications state as the rule:

- a `.md` file with no frontmatter or no `type` gives a warning, not an error: it may live in the
  bundle without being a concept. Frontmatter that cannot be parsed, and a duplicate source id,
  stay errors;
- a `log.md` below the bundle root is accepted;
- a missing `resource`, `by` or `at` in the provenance and trust fields is a warning;
- `superseded_by` is one path, used with `status: deprecated`. OKF-KB and `okfreq` add
  `replaced_by`, a list, for a document or requirement replaced by several: `superseded_by` holds
  the most important replacement and `replaced_by` the others;
- a `stale_after` that cannot be read is shown as malformed, never as fresh;
- an unreadable date can only lower the trust tier. Incomplete provenance, and a path field that
  names a missing file, are warned about only in a bundle that declares 0.3;
- path fields do not become edges of the graph; only Markdown links do;
- `lint` leaves unchanged values as written, and its messages say how to repair a file.

Three points were still unsettled in the `okf-03` specification when this text was written: whether
that CR closes the nested-list gap (E5), whether an annex makes `okfkb validate` fail (okf-03-Q13),
and what `okfreq` does with an annex under `tiers/` (okf-03-Q14). The specifications state what the
merged `okf-03` does on the last two. The first one only decides whether the gap is still listed.

If the merged `okf-03` differs from the list above, its merged behaviour wins and the hand-back says
where. This does not apply to the answers of this CR: on nested lists and on replacement in
OKF-REC, the target stays as decided here, and a difference in the code is a known gap.

## Decisions (from the grill)

| Answer | Decision | Where it applies |
|---|---|---|
| public-specs-Q1, Complete, as changed by Q5 | The OKF-schema specification says what OKF-schema adds to OKF 0.3 (why, what, benefit) and points to OKF 0.3 for the rest. | Area 1 |
| public-specs-Q2, Language | English everywhere: the specifications and the human pages. | Areas 1 to 4 |
| public-specs-Q3, Style source | The coding agent reads agent-plugins.org online and takes its structure and tone. | Area 4 |
| public-specs-Q4, Humanizer | The human pages are edited with `blader/humanizer` (MIT), installed as the user skill `~/.claude/skills/humanizer`. | Area 4 |
| public-specs-Q5, Version and order | Land after `okf-03`; write for OKF 0.3. | "Order", all areas |
| public-specs-Q6, What is described | The ideal target; the code catches up. No table of deviations from today's code; the deviations that remain are listed as known gaps. | "Target and known gaps", areas 1 to 3 |
| public-specs-Q7, Accepting test points to a test | Both tests meet on the same requirement path. No new marker. | Areas 3 and 4 |
| public-specs-Q8, Names | `docs/spec/okf-schema.md`, `okf-kb.md`, `okf-rec.md`; a "Specifications" section in `docs/source/specifications/`; OKF-REC is the public name beside `okfreq`. | All areas |
| public-specs-Q9, Nested lists (E5) | A known gap that the code must close, because OKF 0.3 says unknown keys must not be rejected. Not a deliberate restriction of the target. | "Target and known gaps", area 1 |
| public-specs-Q10, `superseded_by` in OKF-REC | As in OKF-KB: one path, plus `replaced_by` for the list. `okfreq` requirements follow the same rule (okf-03-Q12). | Area 3 |
| public-specs-Q11, Link to OKF 0.3 | Pinned to an exact upstream commit. | Area 1 |
| Defaults, no question | No version number per specification yet: each names the okf-schema version it describes. No `01-intent.md`: the request and the answers are the source. | Areas 1 to 3 |

From the request itself: OKF-KB and OKF-REC are both self-contained; the OKF-REC human section has
a part on tracing in code; everything stays in this repository for now.

## What changes

### Common to the three specifications

Files: `docs/spec/okf-schema.md`, `docs/spec/okf-kb.md`, `docs/spec/okf-rec.md`.

Each one:

- is plain Markdown that reads correctly on GitHub: no MyST directive, no Sphinx role;
- opens with its name, its command, OKF 0.3 as its base, and the `okf-schema` version it
  describes: the version that `pyproject.toml` holds at this CR's head;
- defines how it uses MUST, SHOULD and MAY (RFC 2119), and its terms, before the first rule;
- states each rule so that an agent can act on it: the field or file, the accepted values, who
  writes it (author or tool), the command that checks it, and the code or message reported when it
  is broken;
- gives at least one complete valid example and one invalid example for each document type or
  mechanism it defines, with the exact finding the invalid one causes;
- ends with a conformance checklist, the reasons for the main choices, then its known gaps;
- is not added to the wheel or to the skills: the skills stay usable without `docs/`.

An example that a test runs has an HTML comment just above its code fence: `<!-- valid: <name> -->`,
`<!-- invalid: <name> -->` or `<!-- gap: <name> -->`. GitHub does not show it, and the tests find
the block by it.

### Target and known gaps

The body of each specification states the target only, as the rule. The target is, in order:

1. what the answers of this CR and of `okf-03` decided;
2. what OKF 0.3 requires;
3. the additions that OKF-schema, OKF-KB and OKF-REC make on purpose, as their schemas, guidelines
   and reference pages define them.

A rule is never invented to fill a hole. If these three do not settle a point, the specification
does not state a rule for it and the hand-back names the point.

The last section, "Known gaps", is a short list. Each entry says which rule is concerned, what the
tool does instead at the described version, and what an agent should do until then. An empty list is
written as "None". When a specification and the code disagree on something not listed there, the
specification is right and the code has a defect.

Gaps known today, to check again at this CR's base. One that is closed by then is left out:

| Rule of the target | Tool at 867ad5b | Inbox item |
|---|---|---|
| A frontmatter value may hold a list inside a list; it is never an error (OKF 0.3 sections 4.1 and 11.2) | E5, an error, on any nested list. Until then, an agent writes a flat list, or a list of mappings such as `[{row: [1, 2]}, {row: [3, 4]}]`, which E5 accepts | none yet, unless `okf-03` closes it |
| In OKF-REC, `superseded_by` is one path and `replaced_by` holds the other replacements | `superseded_by` is a list of requirement IDs, written by `okfreq supersede`; `replaced_by` does not exist | `okf-03` (okf-03-Q12) |
| `generated.by` is required in `generated`; `at` is not | E7 asks for `at` and nothing asks for `by`; the OKF-KB `Base.schema.yaml` does the same | `generated-required-by`, partly `okf-03` |
| The list-of-mappings fields `sources`, `verified` and `parameters` may be block lists, as in the OKF examples | W7 warns on them, although `lint` leaves them as blocks | `spec-example-warnings` |
| An index entry gives the `description` of its concept | an existing entry keeps its old text | `index-stale-descriptions` |
| A new bundle teaches `generated`, not `timestamp` | the schema written by `okf-schema init` declares `timestamp` | `scaffold-teaches-timestamp` |
| `Attested Computation` concepts follow OKF 0.3 section 10 | no check of their fields | left to a separate CR by `okf-03` |

`okf-schema index` also drops hand-written sections of an index (inbox item
`index-drops-authored-sections`). OKF 0.3 only requires the root frontmatter to be kept, so the
specification does not promise more. It tells the agent that the body of an index is rewritten.

A further gap found while writing is added to the list and reported in the hand-back, so that a CR
can be filed. It is not fixed here.

### 1. `docs/spec/okf-schema.md`: what OKF-schema adds to OKF 0.3

It links directly to the OKF 0.3 text, pinned to an exact upstream commit, never to a branch. The
commit is the one of the bundled copy `skills/okf-schema/references/okf-v0.3.md` that `okf-03`
adds, written in full. `okf-03` was specified on `527e81aff55992be21507e97004286789126f88c`, which
gives:
`https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md`.
Any other link to the OKF text, in the three specifications or the human pages, uses the same
commit.

It does not restate OKF 0.3; it names the section concerned. For each addition it gives three
things: why it exists, what it is, and what it brings. The additions to cover:

1. **Schema selection.** `type` selects `_schema/<type>.schema.yaml`, `.json` or `.json5`. A
   schema violation is an error (E4); an unregistered type is a warning (W6), which fails only with
   `--strict`. Unknown fields are accepted unless the project's own schema refuses them through
   `additionalProperties`. Schema files that yield no schema are reported (I1, W17).
2. **Formatting by `okf-schema lint`.** Lists of plain values become inline; comments, key order,
   quotes and unchanged values are kept. `--check` and `--diff`. What the target says about the
   flattening of nested lists is open *(public-specs-Q12)*.
3. **Managed links.** Generated `links` and `backlinks`, `--no-links`, and the preference for
   relative links, where OKF 0.3 accepts both forms equally.
4. **File references, `x-okf-link`.** The five `resolution` values (`document-relative`,
   `bundle-relative`, `project-relative`, `bundle-relative-stem`, `filename-stem`), the two
   `syntax` values (`plain`, `wikilink`), and the opt-in check: `--check-links`, `--project-root`,
   `--bundle-root`.
5. **Projection for plain OKF readers.** `link-projection` and the generated section between
   `<!-- okf:links:start -->` and `<!-- okf:links:end -->`; `x-okf-status-projection` and the OKF
   `status` values `draft`, `stable` and `deprecated`.
6. **Provenance, trust and staleness checks** on `generated`, `sources`, `verified` and
   `stale_after`, and `okf-schema trust`: what OKF-schema reports, and how it shows the result.
7. **Version declared by the bundle.** Which checks depend on `okf_version`, and how a bundle that
   declares an older version, or none, is read.
8. **Reserved files.** The checks on `index.md` and `log.md`.
9. **Findings.** The full list of codes, each with its level and the rule it reports. A code that
   exists only because of a known gap, such as E5, is marked so and links to the gap.
   `docs/source/reference/validation-codes.md` stays the detailed reference.
10. **Where OKF-schema is stricter than OKF 0.3, on purpose.** A list of design choices, each with
    the OKF 0.3 section and the reason. This is not the known-gaps list: these rules are part of the
    target. It includes the schema rules of point 1 and the fact that path fields are not edges of
    the graph (section 6.4; decided by `okf-03`). The refusal of nested lists is not in it: it is a
    known gap.

### 2. `docs/spec/okf-kb.md`: OKF-KB, self-contained

A reader needs no other document, the OKF specification included, to write a valid OKF-KB
document. The few OKF 0.3 rules it relies on (frontmatter, `type`, `index.md`, `log.md`,
`okf_version`, `generated`, `sources`, `verified`, `status`, `stale_after`, `superseded_by`) are
restated briefly. It covers:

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
  `contradicts` or `supersedes`, and the old one receives only lifecycle fields: `kb_status`,
  `contradicted_by`, and the replacement fields below (`status`, `superseded_by`, `replaced_by`);
- replacement: `superseded_by` holds one path, with `status: deprecated`. When several documents
  replace one, it holds the most important, and `replaced_by` lists the others, as identifiers or
  paths. The text gives an example of a document that moves from the old list form to these two
  fields;
- `derived_from`, written by the author as bundle-relative paths without extension; `derives_to`,
  generated by `okfkb update`; the warning when the graph is stale or invalid (W14);
- who may do what: a Principle needs human agreement, and promoting a Hypothesis to a Concept or
  a Structure is a human decision;
- the order in which an agent reads the bundle, and the `okfkb` commands of the workflow.

Where the packaged guideline
(`src/okf_schema/data/kb/guidelines/knowledge-base.guidelines.md`) asks for more than the schemas
enforce, the text says which is which. Example at 867ad5b: the guideline lists `generated.at`
among the fields of a Finding; the Finding schema does not require `generated`.

### 3. `docs/spec/okf-rec.md`: OKF-REC, self-contained

The same rule: no other document is needed to write requirements, trace them and read the result.
It covers:

- the layout: `config.yml`, `guidelines/`, and `tiers/` with `_schema/`, `index.md`, `log.md`,
  `strs/` and `swrs/`; scopes with their source and test folders;
- StRS and SwRS, their IDs and the rule that an ID is never reused, `derives_from`, `depends_on`
  and `relates_to`;
- replacement, by the same rule as OKF-KB: `superseded_by` holds one path to the requirement that
  replaces this one, with `status: deprecated`; when there are several, it holds the most
  important, and `replaced_by` lists the others. In a requirement, `status` is generated from the
  lifecycle value `superseded`. The text shows one requirement replaced by one, one replaced by
  several, and the `okfreq supersede` command that writes it;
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
- how an accepting test and another test relate: no marker links a test to a test. Both name the
  same path, `<StRS-ID>#S<n>`, one with `@accepts_req` and the other with `@tests_req`, and the
  report shows them together under that path;
- what each mistake produces: an unknown ID, a source marker on a StRS, an undeclared or missing
  scenario fragment, `@accepts_req` on a SwRS, W003 (no declared scenarios) and W004 (no acceptance
  test);
- the fact that a marker is a link and does not prove that a test ran or passed. Reports say so
  with `execution_evidence: not_collected`;
- the `okfreq` workflow: create, link, `update-coverage`, `lint`, validate, report, supersede,
  retire.

### 4. Human pages in the Sphinx sources

A section titled "Specifications" in a new `docs/source/specifications/` folder: `index.md`,
`okf-schema.md`, `okf-kb.md` and `okf-rec.md`.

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

The examples on these pages work with the tool as it is at this CR's head. A page that needs a rule
from the known-gaps list says so in one sentence and links to the list.

**OKF-REC: "Tracing in code".** This section follows one small feature from end to end, with the
real file content at each step:

- a stakeholder requirement with one path, `S1`, and a software requirement derived from it;
- a source file that points to the software requirement (`@implements_req`);
- a test that traces the software requirement, then one of its scenarios (`@tests_req`);
- a test that traces the stakeholder path (`@tests_req <StRS-ID>#S1`);
- an acceptance test that accepts the same path (`@accepts_req <StRS-ID>#S1`), and how the two
  tests meet on it;
- what `okfreq` then reports, and what it reports when one link is missing.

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
- `docs/source/reference/okf-schema-vs-spec.md`: a link to `docs/spec/okf-schema.md`. Its content
  belongs to `okf-03` and to the inbox item `vs-spec-page-gaps`.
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

## Out of scope

- Moving each specification to its own Git project, with a small website. The request puts it
  later.
- A version number of its own for each specification.
- Any change to the code, the JSON Schemas, the messages or the packaged guidelines, including a
  new marker that would link a test to a test. Closing a known gap is the work of other CRs; each
  one updates the specification with the code.
- The move of the tools to OKF 0.3: CR `okf-03`.
- Rewriting the existing tutorials and reference pages.
- Translations.

## Evidence

New file `tests/test_public_specs.py`. Every test reads the real files of the repository at the
head under test, `docs/spec/*.md` and `docs/source/specifications/*.md`, never a copy of their
text. Bundles are built in a temporary folder from the blocks read there.

1. **Examples are true.** Each marked block is written into a temporary bundle that declares OKF
   0.3 and is run through the real commands or API. A `valid` example gives no error and no
   warning. An `invalid` example gives exactly the code or message the text states. The test fails
   if a specification has no `valid` example or no `invalid` one.
2. **Known gaps are real.** A gap that a command can show has a `gap` example, and the test checks
   that the tool still does what the entry says. When the code catches up, this test fails, and the
   CR that closes the gap removes the entry. A gap that no example can show says so in its entry.
   If E5 still exists at this CR's base, its `gap` example is an unknown key that holds a nested
   list, and the list of mappings the entry advises gives no E5.
3. **OKF-schema is complete.** The codes listed in `docs/spec/okf-schema.md` are the same set as
   those in `docs/source/reference/validation-codes.md`. The `resolution` and `syntax` values
   listed are those the code accepts.
4. **OKF-KB matches its schemas.** For each of the nine types, the required fields and the
   `kb_status` values in `docs/spec/okf-kb.md` are those of
   `src/okf_schema/data/kb/_schema/*.schema.yaml`, except a difference listed as a known gap.
5. **OKF-REC matches the tool.** The documented markers, coverage modes, lifecycle values and
   generated fields are those of a project created by `okfreq init`, except a difference listed as a
   known gap. The source, test and acceptance files shown are scanned by `okfreq`, and the report
   holds the links the text describes, with the two tests under the same path. The same is done for
   the human "Tracing in code" section. The replacement examples are compared with what
   `okfreq supersede` writes for one and for several replacements.
6. **Links hold.** Every relative link and anchor in `docs/spec/` resolves. Every link from the
   human pages to `docs/spec/` names a file that exists in the repository. `docs/spec/okf-schema.md`
   links to the OKF text, and every link to it, in the specifications and the human pages, holds the
   full 40-character commit, the one `skills/okf-schema/references/okf-v0.3.md` names as its source.
   Tests make no network call; the coding agent opens the link once by hand.
7. **The target is OKF 0.3.** Each specification names OKF 0.3 and the `okf-schema` version of
   `pyproject.toml` at the CR's head. The version is checked once, by hand, and no test ties it to
   later releases: a release does not change what the text describes.
8. **Self-contained.** `docs/spec/okf-kb.md` and `docs/spec/okf-rec.md` define every field and
   command they use. This is a reading check: the reviewer, given only that file, writes one valid
   document of each type and traces one requirement, then validates the result with the CLI.
9. **The documentation builds.** `sphinx-build -W -b html docs/source docs/_build/html` ends
   without a warning, and the three pages are reachable from the home page.
10. **Style.** The hand-back names the agent-plugins.org pages read and confirms the humanizer pass
    on each human page. A comparison before and after that pass shows no change in code blocks,
    commands or identifiers.
11. **The project's gate.** `just preflight` passes, and the diffs it generates are reviewed.

What is documented does not depend on the host, so there is no host matrix. The new tests must
pass on the systems of the existing CI (Linux, macOS, Windows): they read files as UTF-8 and
compare paths in POSIX form.

## Questions for the Chief of Staff

One question is open. The earlier ones are answered by public-specs-Q9 to Q11.

- **public-specs-Q12. Does `lint` still flatten nested lists in the target?** public-specs-Q9 says
  that a nested list must not be rejected. It does not say what the formatter does with one. Today
  `okf-schema lint` and `format` turn `[[1, 2], [3, 4]]` into `[1, 2, 3, 4]`, which loses the
  author's structure, and the `okf-03` specification (1.9) keeps this on purpose.
  - *A, recommended:* no. The target says that `lint` keeps a nested list as written, and the
    flattening joins the same known gap as E5. Accepting a value and then changing its meaning
    would make the acceptance useless.
  - *B:* yes. Flattening stays a stated formatting rule of OKF-schema, with a warning to the author
    that a nested list does not survive `lint`.

  Without an answer, the specification states no rule on it, and "Known gaps" says what `lint` does
  today.
