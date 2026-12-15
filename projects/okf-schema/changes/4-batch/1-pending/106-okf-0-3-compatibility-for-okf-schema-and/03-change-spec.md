# Target OKF 0.3 in okf-schema, okfkb and okfreq, still reading 0.2

The upstream Open Knowledge Format (OKF) specification is now at version 0.3.
The three tools of this repository target 0.2. This change moves them to 0.3.

Everything below is decided, or follows from a decision. No question is open.

## Goal

The request: "Study what 0.3 changes and how OKF-schema (validation, formatting,
trust tier, schemas) and OKF-KB (the okfkb schemas and guideline) can become
compatible with it." The user then added okfreq to the scope.

After this CR:

- The tools apply the OKF 0.3 rules: path fields, trust tier, dates, bundle
  contents, supersession.
- `okf-schema init`, `okfkb init` and `okfreq init` create bundles that declare
  `"0.3"`.
- A bundle that declares 0.2 or 0.1, or no version, is still read. A declared
  version never causes a validation error; one the tools do not know gives one
  warning.
- A Markdown file that is not a concept, such as an annex, may live in a bundle.
- A bundle is self-contained: the commands that walk it refuse a link on disk that
  leaves it, with exit code 2, as `show` and `trust` do today.
- An agent that runs `lint` reads everything `validate` would report and `lint`
  did not fix, and how to fix it, without opening another document.
- The formatter changes only the values that need it, and keeps nested lists.

Code base: `main` at `867ad5b` (0.19.0). Upstream text: `SPEC.md` of
`open-knowledge-format/open-knowledge-format` at commit `527e81a`. Section
numbers (§) below are those of that text. The CR stacks on no other CR. The CR
`studio-import` lands after this one and reads the new report of okfreq (1.7).

### Inbox items this CR closes

| Item | Closed | By |
|------|--------|----|
| `nested-log-md-e6` | yes | E6 is retired: `log.md` is accepted at any level (1.2). |
| `stale-after-bare-date` | yes | A date alone means the start of that day in UTC (1.6). |
| `generated-required-by` | yes | W22 reports a `generated` with no `by`. A missing `at` becomes a warning, W3 (1.2), and the shipped schema stops requiring it (area 4). |
| `bundle-outside-symlinks` | yes | The walking commands refuse a link that leaves the bundle (1.3), and SwRS-OKFSCHEMA-CORE-010 covers them (area 6). |
| `spec-example-warnings` | in part | Done here: the W12 message prints the source id (1.8). Remains: whether W7 should exempt `sources` and `verified` written as block lists, as the specification writes them; and W13 on a scope descriptor that holds a `/`, such as `dashboards/exec-revenue`. |
| `vs-spec-page-gaps` | in part | Done here: the E5, E6 and E7 gaps vanish with the codes. Remains, in `okf-schema-vs-spec.md`: list E3 on a `log.md` with frontmatter as a stricter rule; quote "MUST NOT reject" (§4.1) where the page says "SHOULD NOT reject"; cite cross-linking as §6, not §5. |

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
| okf-03-Q12 okfreq supersession | Requirements follow the same rule as OKF-KB: `superseded_by` is one path, with `status: deprecated`, and `replaced_by` holds the list of the others. | 1.7, areas 2 to 6. |
| okf-03-Q12 Nested lists (E5) | A known gap that the code closes: OKF 0.3 says unknown keys must not be rejected. This specification has to say whether this CR closes it: **it does**, in validation and in the formatter. | 1.2, 1.9. |
| okf-03-Q13 Annex in a knowledge base | A: the warning is printed, but `okfkb validate` does not fail on it. | 1.3. |
| okf-03-Q14 Annex under `tiers/` | A: okfreq keeps its error, so a requirement that loses its frontmatter does not silently drop out of coverage. | 1.3. |
| okf-03-Q15 Nested lists in `lint` and format | A: no flattening; the list keeps its structure under every key. | 1.9, areas 2, 3, 6 and 7. |
| okf-03-Q16 Main replacement | "Let the agent decide at migration": when existing data is migrated, the migrating agent picks the main replacement, and the lint message gives it everything it needs to decide. `okfreq supersede OLD NEW [NEW...]` takes the first `NEW` as the main one by default, unless this specification finds a better reading. **It finds none:** the first `NEW` it is. | 1.7, 3. |
| okf-03-Q17 Link leaving the bundle | C: in `validate`, `list`, `index`, `backlinks` and `lint`, an error, like `show` and `trust` today. This CR closes `bundle-outside-symlinks` and updates SwRS-OKFSCHEMA-CORE-010. | 1.3, 6. |
| okf-03-Q18 W3 beside W22 | A: W3 stays as it is. W22 reports only a missing `by` and an unreadable `at`, so a missing `at` is reported once. | 1.2. |
| okf-03-Q19 What `lint` prints | A: every error, plus every warning `lint` did not fix: the same set as `validate`. | 1.8. |
| okf-03-Q20 Unknown declared version | A: the 0.3 rules, plus one warning that the declared version is not known. | 1.1, 1.2. |
| okf-03-Q21 JSON report version | A: okfreq's `format_version` becomes 3. `studio-import` lands after this CR and reads both `superseded_by` (one ID) and `replaced_by`. | 1.7, areas 2, 5 and 7. |
| okf-03-Q22 Linked directory, `_schema/` included | A, in the user's words: "a bundle must be self-contained, with no external link." Always refused, `_schema/` too. | 1.3. |
| okf-03-Q23 Exit code of the refusal | B: 2 everywhere, like `show` and `trust`. `validate` and `lint` change from 1 to 2 for this refusal. | 1.3, 1.8, areas 2, 3 and 6. |
| okf-03-Q24 Reach beyond the five commands | A: every command that shares the same bundle walk (`stats`, the `graph` API, okfkb). okfreq reports the refusal from its OKF checks, but still loads `tiers/` as today. | 1.3, 6. |
| okf-03-Q25 Exit code in okfreq | A: `okfreq validate` and `okfreq lint` exit 2 for a link that leaves the bundle, like every other command ("Oui, 2"). Their other errors stay at 1. | 1.3, areas 2, 3 and 6. |
| Confirmed proposals | The duplicate source id check is added as E8. New codes W19 to W23; E2, E6, E7 and E9 are retired. `generated` with no `at` is a warning; Q18 settles its code: W3, not W22. `superseded_by` without `status: deprecated` is a warning in every bundle. | 1.2, 1.7. |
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
  start with `.` and files reached through a link that leaves the bundle. So
  `lint` can write outside the bundle. Only `show` and `trust` refuse such a path:
  `_require_inside_bundle` (`src/okf_schema/api.py`) raises `FileNotFoundError`
  with `Concept path is outside the bundle: PATH (bundle: BUNDLE)`.
- **Linked directories.** The walk uses `rglob`. Run on Python 3.15 on Windows, it
  reads a linked file and enters a junction, but skips a symbolic link to a
  directory without a word. `load_requirements` uses the same kind of pattern.
- **Exit code of an unreadable bundle.** When the API raises `FileNotFoundError`,
  `validate`, `lint` and the okfkb commands exit 1; `list`, `index`, `stats`,
  `backlinks`, `show` and `trust` exit 2. `okfreq validate` and `okfreq lint` exit 1
  on any error.
- **Schemas.** The API function `validate_bundle` loads `_schema/` before it walks
  the bundle, so a linked `_schema/` is read even when it leaves the bundle.
- **Provenance date.** W3 warns, in every bundle, when a concept has neither
  `generated.at` nor the older `timestamp`. A `generated` with no `at` gives the
  error E7 and W3 together.
- **Supersession.** `superseded_by` is a list of IDs in the OKF-KB schemas
  `Finding`, `Experiment` and `Playbook`, and in okfreq requirements.
  `rewrite_superseded_links` (`src/okf_schema/api.py`, used by `okfkb update`)
  looks for `status: superseded`, which OKF does not define, and takes the first
  item of the list.
- **Supersession in okfreq.** `okfreq supersede OLD NEW [NEW...]` writes the list
  of IDs. `src/okf_schema/okfreq/core.py` reads it for the checks (required when
  superseded, forbidden otherwise, unknown ID, self, cycle), for `supersedes` (the
  generated inverse), `graph`, `generate-report` and `retire`. It also reads an
  older single ID, with the information finding I2. The JSON report has
  `format_version` 2 and gives `superseded_by` as a list.
- **Nested lists.** A list inside a list, under any key, gives the error E5 in
  `validate_concept` and `validate_markdown_files`. `okf-schema lint` and the API
  function `format_bundle` flatten it (`flatten_value` in
  `src/okf_schema/formatter.py`). There is no `okf-schema format` command.
- **Strict knowledge base.** `okfkb validate` exits 1 on any warning
  (`src/okf_schema/okfkb/cli.py`).
- **Files under `tiers/`.** `load_requirements` stops on a `.md` with no
  frontmatter or no `id`, other than the reserved, schema and guideline files.
- **Lint.** `okf-schema lint` prints the files it changed and the `log.md`
  findings (W5, W18). Every other finding needs `validate`.
- **Formatter.** When one key changes, the whole frontmatter is loaded and written
  again by ruamel. `lint_frontmatter` does so whenever the frontmatter holds a
  list, even one already inline.
- **`init --force`.** `okfkb init --force` overwrites the schemas, the root
  `index.md` and `log.md`. `okfreq init --force` replaces only the installed
  guideline; it never replaces an existing schema or index.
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
| Any other value, such as `"v0.2"`, `"0.2.1"`, `"1.0"` or a typo | 0.3, best effort, never refused (§12), plus the warning W24 |
| `"0.1"`, `"0.2"`, or none (no root `index.md`, no frontmatter, no key, an empty value) | 0.3, with the three differences below |

Below, "a 0.3 bundle" means the first two lines. The only differences for older
bundles are:

1. a path in `sources[].resource` is also tried from the bundle root (1.4; §6.2
   "Compatibility with v0.2" and §12.1);
2. the other path fields are not checked (1.4);
3. incomplete provenance gives no new warning (W22 and the unreadable dates of
   W21, see 1.2).

Every other rule is the same for all bundles. An older bundle can get new
warnings, a lower trust tier or a different staleness; its version alone never
gives an error. `okf-schema validate --strict` fails on warnings, and so does
`okfkb validate` except for W19 (1.3), so such a bundle can start to fail there.

**W24** is given once per bundle, on the root `index.md`. Its message gives the
value found, the versions the tool knows (`"0.1"`, `"0.2"`, `"0.3"`), says that the
0.3 rules were applied, and gives the line to write: `okf_version: "0.3"`, or the
older version the bundle was written for. It is a warning like any other: it fails
`validate --strict` and `okfkb validate`, and okfreq reports it with the other OKF
findings of `okfreq validate`.

`okf-schema validate-md` reads the version from `--bundle-root` when it is given,
and gives W24 in the same way. Without it, the files are treated as "none".

#### 1.2 Findings and codes

A code that starts with `E` stays an error, so each softened rule takes a new `W`
code. E2, E5, E6, E7 and E9 are retired and not reused.

| Today | After | Rule |
|-------|-------|------|
| E1, no frontmatter; E2, no or empty `type` | **W19** | The file is not a concept (1.3). |
| E1, unparseable frontmatter | **E1** | Unchanged: an error. Frontmatter that is not a YAML mapping is in this case. |
| E5, nested list | none | A list inside a list is accepted under any key, in every bundle (§4.1). No command that reads the frontmatter fails on one. |
| E6, nested `log.md` | none | `log.md` is accepted at any level (§9). E3, W2, W5 and W18 apply to it. |
| E8, `sources` entry with no `resource` | **W20** | The entry is ignored. |
| E8, duplicate source id (documented, not coded) | **E8** | Two `sources` entries of one file hold the same `id`: an error. |
| E9, `verified` entry with no `by` or no `at` | **W21** | The event is ignored for the trust tier. In a 0.3 bundle, W21 also reports an `at` that cannot be read. |
| E7, `generated` with no `at` | **W3** | W3 does not change: in every bundle, it reports a concept with neither `generated.at` nor `timestamp`. It is now the only finding for a missing `at`. |
| none | **W22** | In a 0.3 bundle only: `generated` with no `by`, or with an `at` that cannot be read. It never reports a missing `at`. |
| none | **W23** | `superseded_by` is not used as OKF 0.3 defines it (1.7). |
| none | **W24** | The declared version is not known (1.1). |

null, `""` and `[]` count as an absent value in all these rules (§11.2).

The rules above live in one place, used by both `validate` and `validate-md`.

A project's own JSON Schema can still require a key, or refuse a nested list, and
give E4. The schemas we ship must not require `by` or `at` (area 4).

#### 1.3 Bundle contents (§3.2)

**Files that are not concepts.**

A `.md` file that is not reserved and has no frontmatter, or no `type`, is not a
concept. It can be an annex, a `README.md` or an `AGENTS.md`.

- Validation gives it exactly one finding, W19. Its message says which of the two
  is missing, that the file is left out of the bundle's relations, and that adding
  frontmatter with a `type` makes it a concept. No other check runs on it.
- It is left out of `list`, `search`, `graph`, `backlinks`, the generated
  indexes, the okfkb navigation commands, and the concept counts of `stats`,
  which keeps its count of files without frontmatter.
- `okf-schema lint` and `okfkb update` never write `links`, `backlinks` or
  `derives_to` in it, and never list it in another file's `links` or `backlinks`.
- A concept may link to it. The link is valid for W2.
- A directory that holds only such files does not need an `index.md` (W4).
- `show` still prints it.

What each strict command does with such a file:

- `okfkb validate` (and `okf-schema kb validate`) prints W19 and does not fail on
  it. Any other warning still fails, as today. When W19 is the only finding, the
  exit code is 0, and the failure message counts only the warnings that fail.
- `okf-schema validate --strict` fails on W19, like on every warning.
- okfreq keeps its error for a `.md` under `tiers/` with no frontmatter or no
  `id`. An annex of a requirements bundle goes outside `tiers/`. The message says
  both ways out: restore the requirement's frontmatter, or move the annex.

**Dot names (§3.2, rule 4).** `collect_markdown_files` and `has_markdown_files`
leave out any file or directory below the bundle root whose name starts with `.`.
The test applies below the bundle root only, so a bundle kept in a folder whose
own path holds a dot name still works.

**Links that leave the bundle (§3.2, rule 5).** `validate`, `list`, `index`,
`backlinks` and `lint` refuse a bundle that holds a link to the outside, as `show`
and `trust` refuse such a path today:

- The link is any file or directory below the bundle root whose real path is
  outside the bundle, links followed. A Windows junction counts. A directory is
  refused whether or not it holds Markdown: looking would read outside the bundle.
- The check looks for the links itself: it cannot rely on the files that the walk
  yields, because the walk skips a symbolic link to a directory and every file that
  is not Markdown.
- There is no exception: `_schema/`, or a schema file in it, is refused like the
  rest (okf-03-Q22). A project that shares schemas between bundles copies them into
  each one, or names their directory with the option `--schema-db` of `validate`,
  which is not a link and does not change.
- This is about links on disk. URLs, Markdown links and path fields are not
  concerned (1.4). The bundle root itself may still be reached through a link.
- The command prints `Error: Concept path is outside the bundle: PATH (bundle:
  BUNDLE)`, where `PATH` is the link as seen from the bundle root. The API raises
  `FileNotFoundError` with the same text. The message also says what to do: copy
  the content into the bundle, or remove the link.
- The whole bundle is checked before anything else, the loading of `_schema/`
  included. The command prints no other result, writes no file, and reads nothing
  outside the bundle.
- The exit code is 2 everywhere (okf-03-Q23), whatever the options, `--strict`,
  `--check` and `--diff` included. So `validate`, `lint` and the okfkb commands go
  from 1 to 2 for this refusal only. Their other exit codes do not change, the one
  for a bundle that cannot be read for another reason included.
- Dot names are left out first, so a link named `.venv`, or one below it, is not
  seen. A link whose target is inside the bundle keeps working.
- The check goes with the shared walk, so every other command and API function that
  uses it refuses too (okf-03-Q24): `stats`, the API functions `graph_bundle`,
  `search_bundle` and `format_bundle`, `okfkb update`, `okfkb validate`, the okfkb
  navigation commands, and the same commands under `okf-schema kb`.
- `okfreq validate` and `okfreq lint` run the OKF checks on `tiers/`: they report
  the refusal as one of their errors, next to the others, not as a traceback.
  `okfreq lint` then writes nothing, as with any error today. Their exit code
  (okf-03-Q25):
  - 2 when the refusal is reported, alone or with other errors, whatever the
    options, `--json`, `--check` and `--diff` included;
  - 1 for every other error, as today. This includes an error that stops okfreq
    before its OKF checks run, such as a requirement that cannot be loaded: the
    refusal is then not reported until that error is fixed.
- `okfreq status` and `okfreq generate-report` count it among their errors, and
  their exit code does not change. okfreq itself still loads `tiers/`, its
  `_schema/` included, as today: the links it reads today, it still reads.
- `show` and `trust` do not change: they check the path they are given.
- `validate-md` takes the files it is given and does not change.

#### 1.4 Path fields (§6.2)

One resolver serves every path field:

- A value with a URI scheme is a URL and is not checked on disk.
- A value that starts with `/` resolves from the bundle root.
- Any other path resolves from the directory of the file that holds it.
- Percent-encoding is decoded and a `#fragment` is ignored.
- A path value that leaves the bundle, symbolic links followed, is external. The
  tool never reads or tests it on disk and reports no missing file. This is about
  a path written in a field; a link on disk that leaves the bundle is 1.3.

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
  replace the list by one item, the most important, and move the others to
  `replaced_by`. The agent that migrates picks the main one (okf-03-Q16); the tool
  proposes none, and the message says that the order of the old list means nothing.
  The message gives what the choice needs:
  - the rule of choice: the main replacement is the one a reader who follows a
    link to this document should land on, because links are rewritten to it;
  - one block per item of the list, with the item's title, description and state
    (`status`, and `kb_status` or the requirement lifecycle when there is one),
    then the two fields to paste if this item is the main one: `superseded_by`
    with its path in the `/` form, and `replaced_by` with the others as they were
    written. With one item there is one block and no `replaced_by`.

  An item is looked up as a path, as a path without `.md`, then as a file name
  without `.md`, or as a requirement ID in okfreq. One that matches no file, or
  several, is shown as such, and its block has no field to paste. `validate-md`
  without `--bundle-root` looks nothing up: it prints the items and the form to
  write.
- `superseded_by` is set and `status` is not `deprecated`. The message says to add
  `status: deprecated`.

**Schemas of existing projects.** A project's own copy of the schemas may still
declare `superseded_by` as a list, and then refuses the new form with E4, or the
equivalent okfreq error. When it does, the message of the first case, and that
error, also name the schema file and give the `superseded_by` and `replaced_by`
properties to put in it.

**Link rewriting.** `rewrite_superseded_links`, so `okfkb update`, acts on a
concept with `status: deprecated` and a `superseded_by` path. Links to it are
rewritten to that path. A path that is a list, missing or outside the bundle
leaves the links as they are and is reported as deferred, with its reason. A
deprecated concept with no `superseded_by` is simply retired: its links stay and
nothing is reported. `replaced_by` is never used to rewrite a link. The old form
(`status: superseded` with a list) is no longer read.

**okfreq.** Requirements follow the same split. Both fields are authored:

```yaml
req_lifecycle: superseded
status: deprecated
superseded_by: /swrs/core/SwRS-EXAMPLE-CORE-002.md
replaced_by: [SwRS-EXAMPLE-CORE-003]
```

- `superseded_by` is one path (1.4) to the main replacement; `/` is the bundle
  root, `tiers/`. `replaced_by` lists the others by requirement ID, the form of
  every other okfreq relation, and is absent when there is only one replacement.
- `okfreq supersede OLD NEW [NEW...] --yes` keeps its arguments and writes both
  fields. The first `NEW` goes to `superseded_by`, in the `/` form, and the others
  to `replaced_by`, in the order given. Any previous value of both fields is
  replaced, so `replaced_by` goes when there is only one `NEW`. The command help
  says that the first `NEW` is the main one, and the output names the main
  replacement and the others. This is the default of okf-03-Q16: whoever runs the
  command picks the main one by writing it first, so no option is added and
  existing calls still work.
- `superseded_by` is required when `req_lifecycle` is `superseded` and forbidden
  otherwise. `replaced_by` is allowed only beside `superseded_by`.
- These stay errors, now over both fields: a target that is not a requirement of
  the bundle, the requirement itself, the same replacement twice, a cycle.
  `okfreq retire` refuses a requirement that either field names.
- `supersedes`, the generated inverse, stays a list of IDs and covers both fields.
- `okfreq graph` and `okfreq generate-report` turn the path into the requirement's
  ID. They give `superseded_by` as one ID, `null` when there is none, and
  `replaced_by` as a list of IDs.
- The JSON report changes shape, so its `format_version` goes from 2 to 3, in every
  coverage mode, and the report schema accepts 3 only. `studio-import` lands after
  this CR and reads both fields.
- The generated Links section shows both, under "Superseded by" and "Replaced by",
  and `--check-links` resolves the path. The `x-okf-link` resolutions that a
  projection accepts today (file stem, bundle-relative) do not cover a `/` path or
  a path from the file's directory, so the resolver of 1.4 is used for this field.
- `status: deprecated` stays generated from the lifecycle. In a project that took
  `status` out of its generated fields, the second case of W23 asks for it.
- A `superseded_by` that is a list, or an ID in place of a path, is an error, as a
  malformed value is today. The message is the one of the first case of W23, with
  one block per replacement, and W23 is not given as well. The old list and the
  older single ID are no longer read, and I2 is retired.

#### 1.8 What `lint` tells (okf-03-Q10)

After its changes, `okf-schema lint` prints every error, and every warning it did
not fix: the same set, with the same codes and text, as `okf-schema validate` run
without options on the bundle it leaves. Schema errors (E4), broken links (W2),
missing recommended fields (W1) and missing indexes (W4) are in it. `okfkb update`
prints the same. `okfreq lint` already prints the findings of its validation.

- Each message names the file, the field, the value found, the rule, and the exact
  change to make, with the YAML to write when there is one. Where a rule sets no
  single change, as for a schema error or a broken link, it names the key or the
  link and what the rule expects. An agent needs neither the documentation nor the
  skill to act on it.
- `lint` leaves `sources`, `verified` and `parameters` in block form (1.9), so it
  can print W7 for one of them. W7 says today to run `lint`: for these keys its
  text gives the inline form to write by hand instead. When W7 is given does not
  change.
- `--check` and `--diff` write nothing, so they print what `validate` reports on
  the files as they are. The exit codes do not change, whatever is printed:
  `--check` fails on a pending change and on W5 or W18, as today. The one new exit
  code is the 2 of a refused bundle (1.3), where no finding is printed.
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

- This holds for `okf-schema lint`, the API function `format_bundle`,
  `okfkb update`, `okfreq lint`, `okfreq update-coverage`, and the okfreq commands
  that change one requirement.
- One shared helper in `src/okf_schema/_internal/yaml.py` does it. It replaces the
  whole dump in `formatter.py` (four places), in `project_text`
  (`projection.py`), and in `_render_frontmatter` and `update_coverage`
  (`okfreq/core.py`).
- The unit is the top-level key. When one entry of `sources` changes, the whole
  `sources` block may be written again.
- What the formatter normalizes on purpose stays: `lint` makes a block list inline
  (except `sources`, `verified` and `parameters`, as today), `timestamp` becomes
  `generated.at`, and trailing spaces are removed. A list that is already inline
  is not touched.
- No command flattens a nested list any more, under any key, `tags` included
  (okf-03-Q15). An inline `[[a, b], c]` keeps its bytes. A block list that holds
  lists becomes inline with the same nesting. `flatten_value` is removed, and the
  help and docstrings that announce the flattening change (`cli.py`, `formatter.py`).
  `format_bundle` then only moves `timestamp`.
- A second run changes nothing.

Creating a new file, `config.yml` or a schema is not concerned.

#### 1.10 New bundles

`okf-schema init`, `okfkb init` and `okfreq init` write `okf_version: "0.3"` in
the root `index.md`. No other command writes a declared version, and
`okfreq init --force` keeps an existing index. `okfkb init --force` still
overwrites the root `index.md` and `log.md`, as today, so it also resets the
version; the migration guide does not use it.

Regenerating an index keeps the root frontmatter as written, including `title`,
`description`, `license` and extension keys (§8). This works today and gets a
regression test.

### 2. Human documentation

- `docs/source/reference/validation-codes.md`: the new code table of 1.2, retired
  codes with their successor, W3 as the only code for a missing `generated.at`, W7,
  W10 to W13, W16, the trust tier and date rules, the version table of 1.1 with
  W24, the refusal of a link that leaves the bundle, the standalone scope list, and
  the examples that use E1 and E2. Its table of exit codes has only 0 and 1 today:
  it gets 2 for this refusal.
- `docs/source/reference/okf-schema-vs-spec.md`: target 0.3, current upstream
  address, the version policy, and the differences this CR creates or keeps on
  purpose, with their reason: path fields are not graph edges; the Attested
  Computation rules are not checked yet; a duplicate source id is our own error;
  `replaced_by` is our extension; a link that leaves the bundle stops the command,
  where the specification only says not to follow it. "Flatten nested lists" goes
  from its list of linter transformations. The other gaps of this page stay with
  `vs-spec-page-gaps` (see "Inbox items").
- `docs/source/reference/cli.md`, `api.md`, `kb-commands.md`: what `lint` and
  `update` print, `stale: malformed`, `[STALE?]`, `stale_malformed`, link
  rewriting, files that are not concepts, `lint` without flattening, the refusal of
  a link that leaves the bundle, `_schema/` included, with its message and exit
  code 2.
  `kb-commands.md` says today that `okfkb validate` equals
  `okf-schema validate --strict`: it now names the W19 exception, as does the help
  of the command.
- `docs/source/how-to/setup-okfkb.md` and `explanation/okfkb-choices.md`:
  `superseded_by` as one path, `replaced_by`, `status: deprecated`. The first also
  says that an annex does not fail `okfkb validate`.
- `docs/source/reference/okfreq-frontmatter.md`: "plain OKF v0.2 bundle" becomes
  0.3; the supersession sections teach the split of 1.7, `replaced_by` joins the
  field tables, and I2 goes. The text on copying property blocks into an existing
  `base.schema.yaml` gives the new types.
- `docs/source/reference/okfreq-cli.md` and `okfreq-configuration.md`: what
  `supersede` writes, with the first replacement as the main one, what `graph` and
  `generate-report` give, no more I2, where an annex may live, and the exit codes
  of `validate` and `lint`: 2 when a link leaves `tiers/`, 1 for any other error.
- `docs/source/reference/okfreq-acceptance-paths.md`: "`format_version` is `2` in
  every mode" becomes 3.
- `docs/source/how-to/validate-standalone-files.md`: codes, version wording, the
  effect of `--bundle-root` on path fields.
- `docs/source/how-to/lint-before-commit.md`: the line "Flattens nested lists"
  goes; a nested list keeps its structure.
- `docs/source/explanation/project-feature-coverage.md`: the rows that name 0.2,
  and the row on okfreq supersession.
- `README.md` and `AGENTS.md`: the target version and the reference they point to.
  `README.md` also: the three mentions of flattening nested lists go, and the
  `okfkb validate` line changes.

`CHANGELOG` is generated and is not edited by hand.

### 3. Standalone agent skills

- `skills/okf-schema/references/okf-v0.3.md`: new, the upstream 0.3 text, made the
  same way as `okf-v0.2.md`, with its source commit. The 0.2 and 0.1 references
  stay for older bundles.
- `skills/okf-schema/references/migrate-to-okf-0.3.md`: new, the migration guide.
  Steps: run `lint` and fix its findings; write paths in the `/` form or from the
  file's directory; split a `superseded_by` list, in a knowledge base and in
  requirements, where the agent picks the main replacement by the rule of 1.7 and
  not by the order of the list; verify again the content changed after its review;
  then set `okf_version: "0.3"` and run `validate`. For a knowledge base and for
  requirements, it first says how to bring in the new schemas: run `okfkb init` or
  `okfreq init` in an empty folder, then copy the changed properties into the
  project's schemas, keeping the project's own edits. It warns against
  `okfkb init --force`, which overwrites `index.md` and `log.md`, and says that
  `okfreq init --force` does not update the schemas.
- `skills/okf-schema/SKILL.md`: target version, links to both files, the code
  table, trust and staleness rules, version policy and W24, the recommendation to
  move an older bundle to 0.3 with the guide, the full set of findings that `lint`
  prints, the refusal of a link that leaves the bundle, `_schema/` included, with
  exit code 2, and no more flattening of nested lists (the linting summary, the
  `lint` row and example, the E5 row).
- `skills/okfkb/SKILL.md`, `skills/okfkb/references/finding-quality.md`,
  `skills/okfkb-distill/SKILL.md`, `skills/okfkb-gardening/SKILL.md`,
  `skills/okfkb-record-findings/SKILL.md`: one path in `superseded_by`, the others
  in `replaced_by`, `status: deprecated`, wherever they teach supersession.
  `skills/okfkb/SKILL.md` also says that an annex does not fail `okfkb validate`.
- `skills/okfreq/SKILL.md`, `skills/okfreq/references/operations.md` and
  `skills/okfreq-gardening/SKILL.md`: the same split for requirements, what
  `okfreq supersede` writes (put the main replacement first), no more I2, and
  annexes outside `tiers/`. `operations.md` also gives the exit codes of `validate`
  and `lint`: 2 when a link leaves `tiers/`, 1 for any other error.
- `skills/README.md` and `skills/okfreq/references/operations.md`: version wording.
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
  wording; `okfreq supersede` writes one path in `superseded_by` and the others in
  `replaced_by`; annexes go outside `tiers/`. Installed copies are refreshed by
  their recipe, not edited.
- The base requirement schema that `okfreq init` writes (built in
  `src/okf_schema/okfreq/core.py`): `superseded_by` becomes a string, `replaced_by`
  is added as a list of IDs, and the description of `req_lifecycle` follows.

An existing project's schemas and guidelines are not touched unless the project
runs `init --force` itself, with the effects of today (see "Current behavior").

### 5. Concrete examples

- `examples/okfkb-hw-knowledge-base`: schemas equal to the shipped ones, version
  moved to `"0.3"`, index texts about supersession refreshed.
- `examples/okfreq-examples`: version moved to `"0.3"` and base schema refreshed,
  by its recipe. The supersession scenario of `showcase.py` and the `README.md`
  show one path and `replaced_by`, and its check of `format_version` expects 3. The
  generated `dist/requirements-report.json` and `dist/requirements-report.schema.json`
  follow.
- `examples/ai-llm-knowledge-base` stays at 0.1, as a real case of an older bundle.
- Generated outputs are refreshed with their recipes.

In this repository's `requirements/tiers/`, `index.md` moves to `"0.3"` and the two
supersession properties of `_schema/base.schema.yaml` are updated. Both are done by
hand, because `okfreq init --force` leaves these files as they are. None of the
requirements is superseded today, so none needs a migration.

### 6. Requirements

Requirement identities are kept. The requirements below are in state `proposed`,
so their text can be edited.

- `SwRS-OKFSCHEMA-CORE-006` (provenance and lifecycle): title and text name 0.3.
  Current events only, dates alone in UTC, a malformed `stale_after` shown as
  such, `team:` among the actors. New scenarios: an event older than
  `generated.at`, an unreadable date, path resolution by declared version, the two
  cases of W23.
- `SwRS-OKFSCHEMA-CORE-001` (validation): the version policy, with a 0.2 bundle and
  an unknown version that gives W24; files that are not concepts; nested lists
  accepted; the remaining errors.
- `SwRS-OKFSCHEMA-CORE-003` (formatting): unchanged values keep their bytes; a
  nested list keeps its structure; `lint` prints every error and every warning it
  did not fix.
- `SwRS-OKFSCHEMA-CORE-010` (stay inside the bundle): the rule now also covers
  every command that walks a bundle (`validate`, `list`, `index`, `backlinks`,
  `lint`, `stats`, the `graph` API and okfkb), in the description and the normative
  text. One new scenario: a bundle that holds a link to the outside, `_schema/`
  included, is refused by each of them with exit code 2, nothing outside is read and
  nothing is written. The boundaries say that okfreq reports the refusal from its OKF
  checks and still loads `tiers/` as before. The
  "Known issue" that says these commands follow such links is removed, and the
  verification notes name the new tests. Scenarios S1 to S3 stay.
- `SwRS-OKFSCHEMA-CORE-004` (indexes and superseded links): the new link rewriting;
  files that are not concepts are not indexed.
- `SwRS-OKFSCHEMA-CORE-002`, and the okfkb and okfreq requirements on `init`: new
  bundles declare 0.3.
- The okfkb requirements on schemas, findings and validation: `replaced_by`, and
  W19 printed without failing `okfkb validate`.
- `SwRS-OKFSCHEMA-OKFREQ-014` (native OKF bundles): its scenario S2 gives `E6` as an
  example of a reported error, so it takes one that still exists. One new scenario:
  a link that leaves `tiers/` is reported by `okfreq validate` and `okfreq lint`
  with exit code 2, while any other error gives 1.
- `SwRS-OKFSCHEMA-CORE-005`, `-009` and `SwRS-OKFSCHEMA-OKFREQ-015`: reviewed, and
  changed only where a statement is no longer true.
- `SwRS-OKFSCHEMA-OKFREQ-012` (supersession): one path and `replaced_by`, the first
  replacement given to `supersede` being the main one. Its
  scenario S5, where the older single ID stays readable with I2, is replaced by the
  error that gives the two fields to write.
- `SwRS-OKFSCHEMA-OKFREQ-004` (graph and report), `-007` (every replacement in the
  `superseded_by` list) and `-011` (retire refuses a referenced requirement): both
  fields. The report is version 3.
- The okfreq requirement that covers loading `tiers/`: a `.md` with no frontmatter
  stays an error.
- `requirements/tiers/log.md` gets one entry with the decisions. Titles, links and
  indexes are regenerated.

### 7. Verification and packaging

Tests that pin `0.2` as the created version, the retired codes, or the old
supersession form are updated, among them `tests/test_kb_scaffold.py`,
`tests/test_skill_resources.py`, `tests/test_okf2_compliance.py`,
`tests/test_validator.py`, `tests/test_api.py`, `tests/test_kb_cli.py`,
`tests/test_okfreq.py` and `tests/test_examples.py`.
`tests/test_okfreq_acceptance_paths.py` expects `format_version` 3. The E5 cases of
`tests/conftest.py`, `tests/test_edge_cases.py`, `tests/test_integration.py` and
`tests/fixtures/bundle/invalid/e5-unflatten-list/` become cases of an accepted
list. In `tests/test_formatter.py`, the tests of `flatten_value` go, and those that
expect a flattened list expect the same nesting instead. Bundles that declare
0.2 in other tests keep it: they prove that 0.2 is still read.

## Out of scope

- The Attested Computation rules (§10): `runtime` required, shape of `parameters`
  and `computation`. They go in a separate CR. Only the missing-file check of 1.4
  touches these fields.
- Path fields as graph edges (§6.4).
- A command that converts a bundle or rewrites `okf_version`.
- Converting users' bundles, or reading the old supersession forms, in okfkb and in
  okfreq.
- Annexes under `tiers/` of a requirements bundle.
- What remains of `spec-example-warnings` and `vs-spec-page-gaps` (see "Inbox
  items").
- The reader of the new report in `studio-import`.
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
| `"0.3"`, and the unknown `"1.0"`, `"v0.2"`, `"0.2.1"` | bundle root | no error, one W13 that gives `/data/x.md` |
| each of the seven | directory of the concept | no error, no W13 |
| each of the seven | nowhere | no error, one W13 |

Two more cases run on the same seven versions: a missing file in each other path
field, and a `generated` with no `by`. They give W13 and W22 for `"0.3"` and the
three unknown versions, and neither for the others.

In every case, each unknown version gives exactly one W24, with its full text, and
the other versions give none. The number `0.3`, not quoted, gives none. With W24 as
the only finding, `validate` exits 0 and `validate --strict` exits 1.

### Other tests

- **Codes:** one case per line of the table of 1.2, through `validate` and through
  `validate-md`, with the level and the exit code. A duplicate source id gives E8;
  the same id in two files does not.
- **Provenance:** in a 0.2 and a 0.3 bundle, a `generated` with a `by` and no `at`
  gives one W3 and no W22. In a 0.3 bundle, an `at` that cannot be read gives one
  W22 and no W3.
- **Not a concept:** a file with no frontmatter and one with no `type` give W19
  alone and exit code 0. They are absent from `list`, `search`, `graph`,
  `backlinks` and the indexes, and `lint` leaves their bytes unchanged. A concept
  that links to one has no W2.
- **Strict commands:** a knowledge base whose only finding is W19 gives exit code 0
  with `okfkb validate`, and W19 is in the output; with one more warning of another
  code, exit code 1. `okf-schema validate --strict` gives 1 in both cases.
- **Annex under `tiers/`:** a `.md` with no frontmatter still fails
  `okfreq validate`, `trace` and `update-coverage`, and the message names the file
  and both ways out. The same holds for a requirement whose frontmatter is removed.
- **Nested lists:** a list in a list under `tags`, an unknown key and an `x-` key
  gives no finding, for a 0.2 and a 0.3 bundle, through `validate` and
  `validate-md`; `list`, `show`, `stats`, `search` and `index` run on it. Through
  `okf-schema lint --no-links` and `format_bundle`, an inline `[[a, b], c]` keeps
  its bytes under each of the three keys. Through `lint`, a block list that holds
  lists becomes inline and loads as the same value; a second run changes nothing.
- **Contents:** a dot file, a dot directory, and a bundle under a dot directory.
- **Links that leave the bundle:** five cases whose target is outside: a linked
  Markdown file, a linked file that is not Markdown, a linked directory with
  Markdown, one without, and a linked `_schema/`. For `validate`, `list`, `index`,
  `backlinks`, `lint`, `stats`, `okfkb update`, `okfkb validate` and each okfkb
  navigation command, through the CLI, and for each API function of 1.3: the
  message, exit code 2 on the CLI, no other result, every file inside and outside
  the bundle byte-identical, and the target never opened. `validate --strict`,
  `lint --check` and `lint --diff` give 2 as well. A bundle that cannot be read for
  another reason keeps the exit code of today. A link to a target inside the bundle
  works, and so does a bundle root reached through a link; a link under a dot
  directory is not seen.
- **Links that leave `tiers/`:** `okfreq validate`, with and without `--json`, and
  `okfreq lint`, with and without `--check` and `--diff`, report the refusal alone,
  then next to another error of the same bundle, with no traceback and exit code 2,
  and `lint` writes nothing. With the link removed, the other error gives exit
  code 1. A requirement that cannot be loaded gives 1, with or without the link.
  `status` and `generate-report` keep exit code 0. A requirement whose
  file is itself a link to the outside is still loaded by `okfreq trace`, as today.
- **Skipped link tests:** a test of the two lines above is skipped only where the
  host cannot create the link. On Windows the directory case uses a junction, which
  needs no right, and a symbolic link to a directory is tested as well where the
  host can create one.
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
- **Supersession in okfreq:** `supersede` with one and with three replacements, and
  the exact fields written, the first one in `superseded_by`; the same three in
  another order change the main one; a second call with one replacement removes
  `replaced_by`; the help and the output say which is the main one; a path in `/`
  form and a relative one; each error of 1.7 on each field; `retire` refused for a
  requirement named by either field; `supersedes`, the Links section, `graph` and
  `generate-report` for three replacements; the old list and the older single ID,
  with the full message; the result passes `okf-schema validate` with no W23.
- **Report version:** in each coverage mode, the JSON report has `format_version` 3
  and validates against the schema written with it, for a requirement with no
  replacement, with one and with three. The same report with 2 is refused.
- **Lint output:** on a bundle that holds one case of every code `validate` can give
  without options, `lint` prints the same errors and warnings as a `validate` run
  just after it, and none that it fixed. `lint --check` prints the same as a
  `validate` run just before it. The exit codes are those of 1.8.
- **Lint messages:** for each of these codes, a test reads the output of
  `okf-schema lint` and checks the file, the field and the change to make, or what
  the rule expects. W7 on a block `sources` does not say to run `lint`.
- **Choice of the main replacement:** on a list of three, the W23 text gives the
  title, description, state and fields of each item, and proposes none. Pasting
  the block of any of the three, the last one included, leaves no W23. An item
  that matches no file, and one that matches two, are shown as such. The same
  test runs on the okfreq error. With a schema that still declares a list, the
  text names the schema file, and applying its change removes the error.
- **Formatter:** a frontmatter with mixed quotes, a folded text, an unquoted date,
  odd spacing and comments. After each command of 1.9 changes one key, every line
  outside that key is byte-identical. With every list already inline, `lint
  --no-links` changes nothing.
- **Index:** regeneration keeps `title`, `description`, `license` and an `x-` key.
- **Worked example:** the `finance` bundle of Appendix A, used as a fixture and
  read with a fixed clock, never the clock of the machine, gives: income-statement
  human-reviewed and fresh; revenue human-reviewed and fresh; profit
  machine-confirmed and stale. The window goes from 2026-06-15T00:00Z up to, not
  including, 2026-12-31T00:00Z. The test reads it at the first instant, at one in
  the middle and one second before the end, and checks that the result is different
  one second before the start and at 2026-12-31T00:00Z.

### Checks on shipped files

These read the files of the head under test, not copies:

- the shipped OKF-KB schemas and guidelines, through `importlib.resources`:
  `superseded_by` is a string, `replaced_by` a list, and an entry with no `by` or
  `at` gives no E4;
- the base schema that `okfreq init` writes, read from a new bundle: the same two
  types;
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
   `okfkb validate`: exit code 0. Add an annex with no frontmatter and run
   `okfkb validate` again: exit code 0, with W19 printed.
2. On a bundle declaring 0.2 that 0.19.0 validates with no error, run
   `okf-schema validate`: exit code 0. Add a `notes.md` with no frontmatter and a
   nested `log.md`: exit code 0, with one W19 and nothing about `log.md`. Declare
   `"v0.2"`: exit code 0, with one W24. Add a linked directory that points outside
   the bundle and run `validate`, `list`, `index`, `backlinks`, `lint` and `stats`:
   each one refuses, names the link and exits 2, and `git status` shows no change it
   made. Do the same with a linked `_schema/` in its place.
3. On a concept with a `human:` event, run `okf-schema trust`: `human-reviewed`.
   Set `generated.at` to a later date: `unverified`. Set `stale_after: tomorrow`:
   `stale: malformed`.
4. In the knowledge base of step 1, give a Finding a `superseded_by` list of three
   Findings. Run `okf-schema lint`, pick one that is not the first, and apply the
   printed text with no other source. Run `okfkb update` and `okfkb validate`: exit
   code 0, and links to the old Finding point to the chosen one.
5. Two separate copies, each committed in a repository of its own:
   - (a) a copy of one example: add one Markdown link between two of its concepts
     and run `okf-schema lint`;
   - (b) a copy of this repository's `requirements/`, with the sources and tests it
     scans: make one generated field out of date and run `okfreq update-coverage`.

   In each, `git diff` shows only the keys that changed, and in (a) the added link.
6. In the requirements bundle of step 1, create four requirements with `okfreq new`
   and run `okfreq supersede` on the first with the three others, then
   `okfreq lint` and `okfreq validate`: the first holds one path, to the first
   replacement named, two IDs in `replaced_by` and `status: deprecated`, with no
   finding about supersession. Add a linked directory under `tiers/` that points
   outside it: `okfreq validate` and `okfreq lint` name the link and exit 2. Replace
   it by an annex with no frontmatter: `okfreq validate` names the annex and exits 1.
7. Run `okf-schema validate` on the repository's own requirements and on each
   example: no new error compared with 0.19.0.

### Project checks

- `okfreq update-coverage requirements`
- `okfreq validate requirements --prose --check-links --project-root .`
- `okfreq lint requirements --prose --check-links --project-root .`
- `okfreq trace requirements --json`
- `just preflight`, with its generated changes reviewed

## Questions for the Chief of Staff

None. okf-03-Q22 to Q25 settle the last four.
