# Target OKF 0.3 in okf-schema, okfkb and okfreq, still reading 0.2

The upstream Open Knowledge Format (OKF) specification is now at version 0.3.
The three tools of this repository target 0.2. This change moves them to 0.3.

Three points are still open: okf-03-Q12 to Q14, at the end. They are named where
they matter. Everything else below is decided.

## Goal

The request: "Study what 0.3 changes and how OKF-schema (validation, formatting,
trust tier, schemas) and OKF-KB (the okfkb schemas and guideline) can become
compatible with it." The user then added okfreq to the scope.

After this CR:

- The tools apply the OKF 0.3 rules: path fields, trust tier, dates, bundle
  contents, supersession.
- `okf-schema init`, `okfkb init` and `okfreq init` create bundles that declare
  `"0.3"`.
- A bundle that declares 0.2 or 0.1, or no version, is still read. Its version
  never causes an error.
- A Markdown file that is not a concept, such as an annex, may live in a bundle.
- An agent that runs `lint` reads what is wrong, and how to fix it, without
  opening another document.
- The formatter changes only the values that need it.

Code base: `main` at `867ad5b` (0.19.0). Upstream text: `SPEC.md` of
`open-knowledge-format/open-knowledge-format` at commit `527e81a`. Section
numbers (§) below are those of that text. The CR stacks on no other CR.

## Decisions carried from `02-answers.md`

| Id | Decision | Where it lands |
|----|----------|----------------|
| okf-03-Q1 Type | Direct change, no preliminary study (user). | The CR delivers code, documentation and requirements, not a report. |
| okf-03-Q2 Version policy | A: target OKF 0.3, still read 0.2 bundles without a blocking error. | 1.1, version matrix. |
| okf-03-Q3 Scope | okf-schema, OKF-KB and okfreq are all in scope, one CR. Destination: running batch `batch-02`. | Areas 1 to 7. |
| okf-03-Q4 Stricter errors | A, soften. No frontmatter (E1) and no `type` (E2): warnings only; a `.md` may live in the bundle without being part of its OKF relations (annex and the like). Nested `log.md` (E6): the error goes. Missing `resource`, `by`, `at` (E8, E9): warnings. Unparseable frontmatter and a duplicate source id stay errors. | 1.2, 1.3, scaffold schemas. |
| okf-03-Q5 Supersession | `superseded_by` stays the OKF 0.3 form: one path, with `status: deprecated`. OKF-KB, which replaces a piece of knowledge by several, gets a separate field `replaced_by` beside it: a list of identifiers or paths. | 1.7, 3, 4. |
| okf-03-Q6 Unparseable `stale_after` | A: `stale: malformed` in `trust`, `[STALE?]` in `list`, a new API field. | 1.6. |
| okf-03-Q7 Incomplete provenance | A: a warning only in bundles that declare 0.3; an unreadable date can only lower the trust tier. | 1.2, 1.5. |
| okf-03-Q8 Graph | B, no: path fields do not become graph edges; only Markdown links. | 1.4, out of scope. |
| okf-03-Q9 New checks | A: a warning when a file cited by a path field is missing, only in bundles that declare 0.3. The Attested Computation rules go in a separate CR. | 1.4, out of scope. |
| okf-03-Q10 Moving existing bundles | By hand, no new command. The skill may recommend updating the declared version and may hold a migration guide. `lint` must give every piece of information an agent needs to fix things alone. | 1.8, 3. |
| okf-03-Q11 Formatter | B: in this CR, the formatter stops rewriting unchanged values. | 1.9. |
| General word | "No backward compatibility needed, you may renumber the codes; we are still experimental and may break with the past." | The constraint of Q2 gives way wherever it costs complexity. Codes change in 1.2; old forms are not kept in 1.7. |

## Current behavior (read in the code at `867ad5b`)

- **Version.** `validate_bundle` (`src/okf_schema/validator.py`) never reads
  `okf_version`. The three `init` commands write `0.2`: `src/okf_schema/cli.py`,
  `src/okf_schema/okfkb/scaffold.py`, `src/okf_schema/okfreq/core.py`.
- **Duplicate rules.** `validate_concept` and `validate_markdown_files` each hold
  their own copy of the E1, E2, E4, E5 and W checks.
- **Duplicate source id.** `skills/okf-schema/SKILL.md` and
  `docs/source/how-to/validate-standalone-files.md` say E8 reports it. The code
  does not: `_validate_okf2_sources` collects the ids in a set. The error that
  "stays" has to be written.
- **Path fields.** `_check_resource_path` (W13) checks `sources[].resource` only,
  from the bundle root, then from the file's directory. It mishandles a leading
  `/`, does not percent-decode, and does not stop at the bundle root.
- **Trust tier.** `_derive_trust_tier` counts every `verified` entry with a `by`
  and ignores the dates, so a review older than the content still gives
  `human-reviewed`.
- **Staleness.** `_is_stale` compares a date-only `stale_after` with the local
  day. A value it cannot parse gives "not stale", with warning W16.
- **Bundle contents.** `collect_markdown_files` and `has_markdown_files`
  (`src/okf_schema/_internal/utils.py`) take every `*.md`, including names that
  start with `.` and files reached through a link that leaves the bundle.
- **Supersession.** `superseded_by` is a list of IDs in the OKF-KB schemas
  `Finding`, `Experiment` and `Playbook`, and in okfreq requirements.
  `rewrite_superseded_links` (`src/okf_schema/api.py`, used by `okfkb update`)
  looks for `status: superseded`, which OKF does not define, and takes the first
  item of the list.
- **Lint.** `okf-schema lint` prints the files it changed and the `log.md`
  findings (W5, W18). Every other finding needs `validate`.
- **Formatter.** When one key changes, the whole frontmatter is loaded and written
  again by ruamel. `lint_frontmatter` does so whenever the frontmatter holds a
  list, even one already inline.
- **Already compatible, to keep:** `index_bundle` keeps the root `index.md`
  frontmatter as written; unknown keys are accepted; `team:` actors are accepted
  and never count as human.

## What changes

### 1. Runtime

#### 1.1 Declared version

Validation, `lint` and every command that derives a value from a bundle read
`okf_version` from the frontmatter of the root `index.md`. A YAML number (`0.3`)
reads like the quoted value.

| Declared version | Rules |
|------------------|-------|
| `"0.3"` | 0.3 |
| Any other value that is not `"0.1"` or `"0.2"` | 0.3, best effort; never refused (§12) |
| `"0.1"`, `"0.2"`, or none (no root `index.md`, no frontmatter, no key) | 0.3, with the three differences below |

Below, "a 0.3 bundle" means the first two lines. The only differences for older
bundles are:

1. a path in `sources[].resource` is also tried from the bundle root (1.4, §12.1);
2. the other path fields are not checked (1.4);
3. incomplete provenance gives no new warning (W22 and the unreadable dates of
   W21, see 1.2).

Every other rule is the same for all bundles. An older bundle can get new
warnings, a lower trust tier or a different staleness; its version alone never
gives an error. `okf-schema validate --strict` and `okfkb validate` fail on
warnings, so such a bundle can start to fail there.

`okf-schema validate-md` reads the version from `--bundle-root` when it is given.
Without it, the files are treated as "none".

#### 1.2 Findings and codes

A code that starts with `E` stays an error, so each softened rule takes a new `W`
code. E2, E6, E7 and E9 are retired and not reused.

| Today | After | Rule |
|-------|-------|------|
| E1, no frontmatter; E2, no or empty `type` | **W19** | The file is not a concept (1.3). |
| E1, unparseable frontmatter | **E1** | Unchanged: an error. Frontmatter that is not a YAML mapping is in this case. |
| E6, nested `log.md` | none | `log.md` is accepted at any level (§9). E3, W2, W5 and W18 apply to it. |
| E8, `sources` entry with no `resource` | **W20** | The entry is ignored. |
| E8, duplicate source id (documented, not coded) | **E8** | Two `sources` entries of one file hold the same `id`: an error. |
| E9, `verified` entry with no `by` or no `at` | **W21** | The event is ignored for the trust tier. In a 0.3 bundle, W21 also reports an `at` that cannot be read. |
| E7, `generated` with no `at` | **W22** | In a 0.3 bundle only: `generated` with no `at`, with no `by`, or with an `at` that cannot be read. |
| none | **W23** | `superseded_by` is not used as OKF 0.3 defines it (1.7). |

null, `""` and `[]` count as an absent value in all these rules (§11.2).

The rules above live in one place, used by both `validate` and `validate-md`.

A project's own JSON Schema can still require a key and give E4. The schemas we
ship must not do so for these keys (area 4).

#### 1.3 Files that are not concepts (§3.2)

A `.md` file that is not reserved and has no frontmatter, or no `type`, is not a
concept. It can be an annex, a `README.md` or an `AGENTS.md`.

- Validation gives it exactly one finding, W19. Its message says which of the two
  is missing, that the file is left out of the bundle's relations, and that adding
  frontmatter with a `type` makes it a concept. No other check runs on it.
- It is left out of `list`, `search`, `graph`, `backlinks`, the generated
  indexes, the okfkb navigation commands, and the concept counts of `stats`,
  which keeps its count of files without frontmatter.
- `lint`, `format` and `okfkb update` never write `links`, `backlinks` or
  `derives_to` in it, and never list it in another file's `links` or `backlinks`.
- A concept may link to it. The link is valid for W2.
- A directory that holds only such files does not need an `index.md` (W4).
- `show` still prints it.

These files keep failing `okf-schema validate --strict` and `okfkb validate`,
which fail on every warning. This is what the accepted option said; okf-03-Q13
asks whether it should hold for the knowledge base. What okfreq does with such a
file under `tiers/` is okf-03-Q14.

`collect_markdown_files` and `has_markdown_files` also leave out (§3):

- any file or directory below the bundle root whose name starts with `.`;
- any file whose real path is outside the bundle, symbolic links followed.

The first test applies below the bundle root only, so a bundle kept in a folder
whose own path holds a dot name still works.

#### 1.4 Path fields (§6)

One resolver serves every path field:

- A value with a URI scheme is a URL and is not checked on disk.
- A value that starts with `/` resolves from the bundle root.
- Any other path resolves from the directory of the file that holds it.
- Percent-encoding is decoded and a `#fragment` is ignored.
- A path that leaves the bundle, symbolic links followed, is external. The tool
  never reads or tests it on disk and reports no missing file.

W13 (a warning) reports a file that does not exist:

| Field | Checked in |
|-------|------------|
| `sources[].resource` | every bundle, as today. In an older bundle a path is also tried from the bundle root, and accepted there with no finding. |
| `resource`, `computation`, `executor.resource`, `attester.resource`, `superseded_by` | 0.3 bundles only |

The message names the field, the value and the directory it was resolved from.
When the file exists from the bundle root, the message gives the `/` form to
write. A `sources[].resource` that is a scope descriptor, not a path, stays
unreported, as today.

Path fields do not become graph edges. `graph`, `backlinks` and the `links` and
`backlinks` written by `lint` keep using Markdown links of the body only.

#### 1.5 Trust tier (§5.3)

`_derive_trust_tier` uses only current `verified` events, in every bundle:

- An event counts when it has `by` and a readable `at`, and its `at` is not
  earlier than `generated.at`.
- With no `generated`, or a `generated` with no `at`, every complete event is
  current.
- When `generated.at` is present but cannot be read, no event is current. An
  unreadable date can only lower the tier.
- Tier names and the actor rule do not change: a current `human:<id>` event gives
  `human-reviewed`; any other current actor gives `machine-confirmed`; otherwise
  `unverified`.
- A bare mapping in `verified` reads as a list of one event.

This reaches `okf-schema trust` and the API (`show_bundle`). No finding is added
for an event that is only out of date.

Approved okfreq requirements keep their tier: okfreq writes the `verified` event
from the approval and writes no `generated` block.

#### 1.6 Dates, staleness and other values (§5, §5.5, §11.2)

- `generated.at`, `verified[].at` and `stale_after` accept a date-time with an
  offset, or a date alone, which means the start of that day in UTC. Quoted and
  native YAML values read the same. A date-time with no offset cannot be read.
- A concept is stale when the current instant is at or after `stale_after`. The
  result no longer depends on the time zone of the machine.
- An empty or null `stale_after` is the same as none.
- A `stale_after` that cannot be read is never presented as fresh:
  - `okf-schema trust` prints `stale: malformed`;
  - `okf-schema list` prints `[STALE?]` where it prints `[STALE]` today;
  - `ConceptSummary` and `ConceptDetail` get a boolean field `stale_malformed`.
    `stale` keeps its meaning and is `False` in this case;
  - W16 stays a warning, and its text says that the concept is not considered
    fresh.
- okfreq uses the same parser (`src/okf_schema/okfreq/core.py` imports
  `_parse_stale_after`) and follows the same rules.
- A single item is accepted where `tags`, `sources` or `verified` expects a list.
  A text `tags` value is one tag, never split at commas; `stats_bundle`, which
  ignores it today, counts it.
- No output presents an unknown `status` as `stable`.

#### 1.7 Supersession (§5.4)

**OKF form.** `superseded_by` holds one path (1.4) to the concept that replaces
this one, and goes with `status: deprecated`.

**OKF-KB field.** `replaced_by` is a list of identifiers or paths, in the same
forms as `supersedes` and `contradicted_by`. When one document replaces another,
`superseded_by` is enough. When several do, `superseded_by` holds the most
important one and `replaced_by` the others. `kb_status: superseded` stays the
knowledge-base state and is written together with `status: deprecated`.

**W23** (warning, every bundle) has two cases:

- `superseded_by` is a list. The message says that OKF 0.3 takes a single path:
  replace the list by one item, the most important, written as a path such as
  `/findings/<name>.md`, and move the others to `replaced_by`. It prints the two
  fields ready to paste, with the first item of the list as the proposed one and
  the instruction to choose another if it is not the most important.
- `superseded_by` is set and `status` is not `deprecated`. The message says to add
  `status: deprecated`.

**Link rewriting.** `rewrite_superseded_links`, so `okfkb update`, acts on a
concept with `status: deprecated` and a `superseded_by` path. Links to it are
rewritten to that path. A path that is a list, missing or outside the bundle
leaves the links as they are and is reported as deferred, with its reason. A
deprecated concept with no `superseded_by` is simply retired: its links stay and
nothing is reported. `replaced_by` is never used to rewrite a link. The old form
(`status: superseded` with a list) is no longer read.

**okfreq.** Its `superseded_by` is an authored list of requirement IDs, written by
`okfreq supersede OLD NEW...` and used by the cycle checks, the graph and the
report. The answer to Q5 names OKF-KB only. What okfreq does is okf-03-Q12.

#### 1.8 What `lint` tells (okf-03-Q10)

After its changes, `okf-schema lint` prints every finding about an OKF rule that
it did not fix itself: E1, E3, E8, W5, W8 to W13, W16 and W18 to W23. They have
the same code and text as in `validate`. `okfkb update` prints the same.
`okfreq lint` already prints the findings of its validation.

- Each of these messages names the file, the field, the value found, the rule, and
  the exact change to make, with the YAML to write when there is one. An agent
  needs neither the documentation nor the skill to act on it.
- `--check` and `--diff` print them too. The exit codes do not change: `--check`
  fails on a pending change and on W5 or W18, as today.
- W10 names OKF 0.3 and lists the `human:`, `team:` and `process:` forms next to
  `<producer>/<version>`.
- W12 prints the source id. Today it prints the literal text `{ref_id}`, because
  one fragment is not an f-string.
- Messages and docstrings that name OKF 0.2 as the target name 0.3
  (`validator.py`, `projection.py`, `okfkb/navigate.py`).

#### 1.9 Unchanged values are not rewritten (§4)

When a tool edits the frontmatter of an existing file, only the lines of the keys
it changes are written again. Every other frontmatter line keeps its exact bytes:
quotes, spacing, line breaks of long texts, number and date forms, comments, key
order.

- This holds for `okf-schema format` and `lint`, `okfkb update`, `okfreq lint`,
  `okfreq update-coverage`, and the okfreq commands that change one requirement.
- One shared helper in `src/okf_schema/_internal/yaml.py` does it. It replaces the
  whole dump in `formatter.py` (four places), in `project_text`
  (`projection.py`), and in `_render_frontmatter` and `update_coverage`
  (`okfreq/core.py`).
- The unit is the top-level key. When one entry of `sources` changes, the whole
  `sources` block may be written again.
- What the formatter normalizes on purpose stays: a nested list is flattened, a
  block list becomes inline, `timestamp` becomes `generated.at`, and trailing
  spaces are removed. A list that is already inline is not touched.
- A second run changes nothing.

Creating a new file, `config.yml` or a schema is not concerned.

#### 1.10 New bundles

`okf-schema init`, `okfkb init` and `okfreq init` write `okf_version: "0.3"` in
the root `index.md`. They change no version in an index that already exists, and
no command rewrites a declared version.

Regenerating an index keeps the root frontmatter as written, including `title`,
`description`, `license` and extension keys (§8). This works today and gets a
regression test.

### 2. Human documentation

- `docs/source/reference/validation-codes.md`: the new code table of 1.2, retired
  codes with their successor, W10 to W13, W16, the trust tier and date rules, the
  version table of 1.1, the standalone scope list, and the examples that use E1
  and E2.
- `docs/source/reference/okf-schema-vs-spec.md`: target 0.3, current upstream
  address, the version policy, and each remaining difference with its reason:
  path fields are not graph edges; the Attested Computation rules are not checked
  yet; a duplicate source id is our own error; `replaced_by` is our extension.
- `docs/source/reference/cli.md`, `api.md`, `kb-commands.md`: what `lint` and
  `update` print, `stale: malformed`, `[STALE?]`, `stale_malformed`, link
  rewriting, files that are not concepts.
- `docs/source/how-to/setup-okfkb.md` and `explanation/okfkb-choices.md`:
  `superseded_by` as one path, `replaced_by`, `status: deprecated`.
- `docs/source/reference/okfreq-frontmatter.md`: "plain OKF v0.2 bundle" becomes
  0.3. Its `superseded_by` sections follow okf-03-Q12.
- `docs/source/how-to/validate-standalone-files.md`: codes, version wording, the
  effect of `--bundle-root` on path fields.
- `docs/source/explanation/project-feature-coverage.md`: the rows that name 0.2.
- `README.md` and `AGENTS.md`: the target version and the reference they point to.

`CHANGELOG` is generated and is not edited by hand.

### 3. Standalone agent skills

- `skills/okf-schema/references/okf-v0.3.md`: new, the upstream 0.3 text, made the
  same way as `okf-v0.2.md`, with its source commit. The 0.2 and 0.1 references
  stay for older bundles.
- `skills/okf-schema/references/migrate-to-okf-0.3.md`: new, the migration guide.
  Steps: run `lint` and fix its findings; write paths in the `/` form or from the
  file's directory; split a `superseded_by` list; verify again the content changed
  after its review; then set `okf_version: "0.3"` and run `validate`. For a
  knowledge base, it also says how to bring in the new schemas
  (`okfkb init --force`, then review the diff to keep the project's own edits).
- `skills/okf-schema/SKILL.md`: target version, links to both files, the code
  table, trust and staleness rules, version policy, and the recommendation to move
  an older bundle to 0.3 with the guide.
- `skills/okfkb/SKILL.md`, `skills/okfkb/references/finding-quality.md`,
  `skills/okfkb-distill/SKILL.md`, `skills/okfkb-gardening/SKILL.md`,
  `skills/okfkb-record-findings/SKILL.md`: one path in `superseded_by`, the others
  in `replaced_by`, `status: deprecated`, wherever they teach supersession.
- `skills/README.md` and `skills/okfreq/references/operations.md`: version wording.
  The supersession text of the second follows okf-03-Q12.
- Both new references ship in the package and are reachable from `SKILL.md`.

### 4. Scaffold guidance

- `src/okf_schema/data/kb/_schema/Finding.schema.yaml`, `Experiment.schema.yaml`
  and `Playbook.schema.yaml`: `superseded_by` becomes one path (a string) and
  `replaced_by` is added as a list of strings. `Principle.schema.yaml`: its
  description follows.
- `Base.schema.yaml`: descriptions name 0.3. `generated` no longer requires `at`
  and `verified` no longer requires `by` and `at`. Otherwise these keys would
  still give an error (E4) in a knowledge base, against okf-03-Q4.
- `src/okf_schema/data/kb/guidelines/knowledge-base.guidelines.md`: target version;
  `replaced_by` and `status: deprecated` join the lifecycle edits allowed on a
  Finding; how to fill `superseded_by` and `replaced_by`; and one rule: after
  editing verified content, update `generated.at`, and expect the trust tier to
  drop until it is verified again.
- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`: version
  wording; supersession follows okf-03-Q12. Installed copies are refreshed by
  their recipe, not edited.

An existing project's schemas and guidelines are not touched without its own
`init --force`, as today.

### 5. Concrete examples

- `examples/okfkb-hw-knowledge-base`: schemas equal to the shipped ones, version
  moved to `"0.3"`, index texts about supersession refreshed.
- `examples/okfreq-examples`: version moved to `"0.3"`, by its recipe.
- `examples/ai-llm-knowledge-base` stays at 0.1, as a real case of an older bundle.
- Generated outputs are refreshed with their recipes.

This repository's `requirements/tiers/index.md` also moves to `"0.3"`, by hand.

### 6. Requirements

Requirement identities are kept. The requirements below are in state `proposed`,
so their text can be edited.

- `SwRS-OKFSCHEMA-CORE-006` (provenance and lifecycle): title and text name 0.3.
  Current events only, dates alone in UTC, a malformed `stale_after` shown as
  such, `team:` among the actors. New scenarios: an event older than
  `generated.at`, an unreadable date, path resolution by declared version, the two
  cases of W23.
- `SwRS-OKFSCHEMA-CORE-001` (validation): the version policy, with a 0.2 bundle and
  an unknown version; files that are not concepts; the remaining errors.
- `SwRS-OKFSCHEMA-CORE-003` (formatting): unchanged values keep their bytes; `lint`
  prints what it cannot fix.
- `SwRS-OKFSCHEMA-CORE-004` (indexes and superseded links): the new link rewriting;
  files that are not concepts are not indexed.
- `SwRS-OKFSCHEMA-CORE-002`, and the okfkb and okfreq requirements on `init`: new
  bundles declare 0.3.
- The okfkb requirements on schemas and findings: `replaced_by`.
- `SwRS-OKFSCHEMA-CORE-005`, `-009`, `-010` and `SwRS-OKFSCHEMA-OKFREQ-014`:
  reviewed, and changed only where a statement is no longer true.
- `SwRS-OKFSCHEMA-OKFREQ-004`, `-007` and `-012` follow okf-03-Q12.
- `requirements/tiers/log.md` gets one entry with the decisions. Titles, links and
  indexes are regenerated.

### 7. Verification and packaging

Tests that pin `0.2` as the created version, the retired codes, or the old
supersession form are updated, among them `tests/test_kb_scaffold.py`,
`tests/test_skill_resources.py`, `tests/test_okf2_compliance.py`,
`tests/test_validator.py`, `tests/test_api.py` and `tests/test_kb_cli.py`. Bundles
that declare 0.2 in other tests keep it: they prove that 0.2 is still read.

## Out of scope

- The Attested Computation rules (§10): `runtime` required, shape of `parameters`
  and `computation`. They go in a separate CR. Only the missing-file check of 1.4
  touches these fields.
- Path fields as graph edges (§6.4).
- A command that converts a bundle or rewrites `okf_version`.
- Converting users' bundles, or reading the old supersession form.
- Running a computation or an attester.
- The items that §12.2 of the specification defers to a later version.
- Commenting on a ticket, releasing, or publishing a new version.

## Evidence

### Version matrix

Parametrized test. Each bundle holds one concept in `a/` with
`sources[].resource: data/x.md`.

| Declared version | File exists at | Expected |
|------------------|----------------|----------|
| `"0.1"`, `"0.2"`, none | bundle root | no error, no W13 |
| `"0.3"`, `"0.9"` (unknown) | bundle root | no error, one W13 that gives `/data/x.md` |
| each of the five | directory of the concept | no error, no W13 |
| each of the five | nowhere | no error, one W13 |

Two more cases run on the same five versions: a missing file in each other path
field, and a `generated` with no `by`. They give W13 and W22 for `"0.3"` and
`"0.9"`, and nothing for the others.

### Other tests

- **Codes:** one case per line of the table of 1.2, through `validate` and through
  `validate-md`, with the level and the exit code. A duplicate source id gives E8;
  the same id in two files does not.
- **Not a concept:** a file with no frontmatter and one with no `type` give W19
  alone and exit code 0. They are absent from `list`, `search`, `graph`,
  `backlinks` and the indexes, and `lint` leaves their bytes unchanged. A concept
  that links to one has no W2.
- **Contents:** a dot file, a dot directory, a bundle under a dot directory, and a
  link that leaves the bundle (skipped only where the host cannot create one).
- **Paths:** `/` form, percent-encoded name, fragment, URL, scope descriptor. A
  path that leaves the bundle gives no finding, and a test proves the file system
  is not queried for it.
- **Trust:** event before, equal to and after `generated.at`; no `generated`;
  `generated` with no `at`; event with no `at`; unreadable date on each side; an
  out-of-date human event next to a current machine event gives
  `machine-confirmed`; date alone against date-time.
- **Dates:** the same concept gives the same staleness with the machine set to
  UTC-11 and UTC+14, at one instant on each side of midnight UTC. A malformed value
  gives `stale: malformed`, `[STALE?]` and `stale_malformed`.
- **Values:** null, `""`, `[]`, a text `tags`, and a bare mapping in `verified`.
- **Supersession:** both cases of W23, with their full text; link rewriting for one
  path in `/` form and one relative path; each deferred reason; a retired concept
  with no replacement.
- **Lint messages:** for each code listed in 1.8, a test reads the output of
  `okf-schema lint` and checks the file, the field and the change to make. One test
  follows the W23 text literally on a list of three and then gets no W23.
- **Formatter:** a frontmatter with mixed quotes, a folded text, an unquoted date,
  odd spacing and comments. After each command of 1.9 changes one key, every line
  outside that key is byte-identical. With every list already inline, `lint
  --no-links` changes nothing.
- **Index:** regeneration keeps `title`, `description`, `license` and an `x-` key.
- **Worked example:** the `finance` bundle of Appendix A, used as a fixture and
  read at a date from 2026-06-15 to 2026-12-31, gives: income-statement
  human-reviewed and fresh; revenue human-reviewed and fresh; profit
  machine-confirmed and stale.

### Checks on shipped files

These read the files of the head under test, not copies:

- the shipped OKF-KB schemas and guidelines, through `importlib.resources`:
  `superseded_by` is a string, `replaced_by` a list, and an entry with no `by` or
  `at` gives no E4;
- `okf-v0.3.md` and `migrate-to-okf-0.3.md` are in the built wheel and linked from
  `SKILL.md`;
- the example schemas equal the shipped ones;
- no shipped file still names 0.2 as the target, or a retired code as current.
  Mentions about reading older bundles are allowed.

### Scenario for the Driver

With the package built from the head and installed in a new environment:

1. Run `okf-schema init`, `okfkb init` and `okfreq init` in three empty folders.
   Each root `index.md` declares `"0.3"`, and each bundle passes its own
   validation. In the knowledge base, run `okfkb new-finding`, `okfkb update` and
   `okfkb validate`: exit code 0.
2. On a bundle declaring 0.2 that 0.19.0 validates with no error, run
   `okf-schema validate`: exit code 0. Add a `notes.md` with no frontmatter and a
   nested `log.md`: exit code 0, with one W19 and nothing about `log.md`.
3. On a concept with a `human:` event, run `okf-schema trust`: `human-reviewed`.
   Set `generated.at` to a later date: `unverified`. Set `stale_after: tomorrow`:
   `stale: malformed`.
4. In the knowledge base of step 1, give a Finding a `superseded_by` list of three
   Findings. Run `okf-schema lint` and apply the printed text with no other source.
   Run `okfkb update` and `okfkb validate`: exit code 0, and links to the old
   Finding point to the chosen one.
5. In a committed copy of `requirements/`, add one Markdown link between two
   concepts of an example and run `okf-schema lint` on that example; run
   `okfreq update-coverage` on the requirements. `git diff` shows only the keys
   that changed.
6. Run `okf-schema validate` on the repository's own requirements and on each
   example: no new error compared with 0.19.0.

### Project checks

- `okfreq update-coverage requirements`
- `okfreq validate requirements --prose --check-links --project-root .`
- `okfreq lint requirements --prose --check-links --project-root .`
- `okfreq trace requirements --json`
- `just preflight`, with its generated changes reviewed

## Questions for the Chief of Staff

None of these is decided. Each has a recommendation.

**okf-03-Q12. What does okfreq do with its `superseded_by` list?** Q5 adds
`replaced_by` for OKF-KB and does not name okfreq, whose list of requirement IDs
does not follow OKF 0.3 either. With no answer, W23 would appear on every
superseded requirement.

- *A, recommended:* the authored list of IDs is renamed `replaced_by` and keeps
  all its rules (required when superseded, no cycle, one or several IDs).
  `superseded_by` becomes a generated field, the path of the first replacement,
  as `status: deprecated` is already generated. `okfreq supersede` keeps its
  arguments. Superseded requirements must be edited by hand, guided by the message
  of `okfreq lint`. The catch: `replaced_by` holds all the replacements in okfreq,
  and only the others in OKF-KB.
- *B:* exactly the OKF-KB split: one authored path, the others in `replaced_by`.
  The same meaning everywhere, but the main replacement is a path while every
  other okfreq relation is an ID.
- *C:* okfreq keeps its list, W23 is silent there, and the difference is
  documented. No migration, but these bundles declare 0.3 without following it.

**okf-03-Q13. May an annex live in a knowledge base without failing
`okfkb validate`?** The accepted option for Q4 says that strict validation still
fails on these warnings. `okfkb validate` is always strict, so one annex would make
every run fail, although the answer says a `.md` may live in the bundle.
*Recommended:* W19 alone does not fail `okfkb validate`; it is still printed.
`okf-schema validate --strict` keeps failing on it. *Alternative:* keep it as
written in 1.3.

**okf-03-Q14. May an annex live under `tiers/` of an okfreq bundle?** Today
`load_requirements` stops with an error on a `.md` with no frontmatter or no `id`,
so every okfreq command fails. *Recommended:* keep this error, because a
requirement whose frontmatter is lost must not vanish silently from the coverage;
annexes go outside `tiers/`. *Alternative:* skip a file with no frontmatter, with
W19.
