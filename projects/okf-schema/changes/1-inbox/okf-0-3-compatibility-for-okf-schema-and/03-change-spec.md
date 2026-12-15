# Target OKF 0.3 in okf-schema, okfkb and okfreq, still reading 0.2

The upstream Open Knowledge Format (OKF) specification is now at version 0.3.
The three tools of this repository target 0.2. This change moves them to 0.3 and
keeps 0.2 bundles readable.

Some points are not settled by the grill. They are listed at the end as Q1 to Q8
and named where they matter. Nothing marked "Q<n>" is decided.

## Goal

The request: "Study what 0.3 changes and how OKF-schema (validation, formatting,
trust tier, schemas) and OKF-KB (the okfkb schemas and guideline) can become
compatible with it." The user then added okfreq to the scope.

After this CR:

- A bundle that declares `okf_version: "0.3"` is read by the 0.3 rules: path
  fields, trust tier, dates, bundle contents.
- A bundle that declares 0.2 or 0.1, or declares no version, is still read. A
  bundle that had no error before this CR has none after it.
- `okf-schema init`, `okfkb init` and `okfreq init` create bundles that declare
  `"0.3"`.
- The documentation, the skills and the requirements name 0.3 as the target and
  say how 0.2 bundles are read.

Code base: `main` at `867ad5b` (0.19.0). Upstream text: `SPEC.md` of
`open-knowledge-format/open-knowledge-format` at commit `527e81a`. Section
numbers (§) below are those of that text. The CR stacks on no other CR.

## Decisions carried from `02-answers.md`

| Id | Decision | Where it lands |
|----|----------|----------------|
| okf-03-Q1 Type | Direct change, no preliminary study (user). | The CR delivers code, documentation and requirements, not a report. |
| okf-03-Q2 Version policy | A: target OKF 0.3, still read 0.2 bundles without a blocking error. | Areas 1.1 to 1.6 and the version matrix in the evidence. |
| okf-03-Q3 Scope | okf-schema, OKF-KB and okfreq (requirements) are all in scope, one CR. Destination: running batch `batch-02`. | Areas 1 to 7 cover the three tools. |

## Current behavior (read in the code at `867ad5b`)

- **Version.** `validate_bundle` (`src/okf_schema/validator.py`) never reads
  `okf_version`. The three `init` commands write `0.2`: `src/okf_schema/cli.py`,
  `src/okf_schema/okfkb/scaffold.py`, `src/okf_schema/okfreq/core.py`.
- **Path fields.** `_check_resource_path` (W13) checks `sources[].resource` only.
  It tries the bundle root, then the file's directory, for every bundle. It
  mishandles a path starting with `/`, does not percent-decode, and does not stop
  at the bundle root.
- **Trust tier.** `_derive_trust_tier` counts every `verified` entry with a `by`.
  It ignores `verified[].at` and `generated.at`, so a review older than the
  current content still gives `human-reviewed`.
- **Staleness.** `_is_stale` compares a date-only `stale_after` with the local
  day. A value it cannot parse gives "not stale", with warning W16.
- **Bundle contents.** `collect_markdown_files` and `has_markdown_files`
  (`src/okf_schema/_internal/utils.py`) take every `*.md`, including names
  starting with `.` and files reached through a link that leaves the bundle.
- **Supersession.** `superseded_by` is a list of IDs in the OKF-KB schemas
  `Finding`, `Experiment` and `Playbook` and in okfreq requirements. OKF 0.3
  defines it as one path.
- **Already compatible, to keep:** `index_bundle` keeps the root `index.md`
  frontmatter as written; unknown keys are accepted; `team:` actors are accepted
  and never count as human.

## What changes

### 1. Runtime

#### 1.1 Declared version

Validation and every command that derives a value from a bundle read
`okf_version` from the frontmatter of the root `index.md`.

| Declared version | Rules |
|------------------|-------|
| `"0.3"` | 0.3 |
| `"0.1"`, `"0.2"`, or none (no root `index.md`, no frontmatter, no key) | 0.3, plus the path fallback of 1.2 |
| Any other value | 0.3, best effort; never refused (§12) |

A value written as a YAML number (`0.3`) is read like the quoted one. The path
fallback is the only rule that depends on the version, unless Q4 or Q6 adds one.

`okfkb validate` fails on warnings, not only on errors. So this CR adds no
warning that a bundle declaring 0.2 or lower, or no version, did not have before. One exception: W11 (stale) can appear or go
away some hours earlier or later, because the day is now counted in UTC (1.4).

`okf-schema validate-md` uses `--bundle-root` when given to find the version. With
no bundle root it behaves as "none".

#### 1.2 Path fields (§6)

One resolver serves the path-field checks:

- A value with a URI scheme is a URL and is not checked on disk.
- A value starting with `/` resolves from the bundle root.
- Any other path resolves from the directory of the file that holds it.
- With a declared version of 0.2 or lower, or none, a path that does not exist
  there is tried from the bundle root. If it exists there it is accepted with no
  finding, as today. In a 0.3 bundle it is reported by W13.
- Percent-encoding is decoded, and a `#fragment` is ignored.
- A path that leaves the bundle, symbolic links followed, is external. The tool
  never reads or tests it on disk and reports no missing file.

W13 keeps its code and severity (warning). Its message names the directory the
path was resolved from; in a 0.3 bundle, when the file exists from the bundle
root, it suggests the `/` form. A `sources[].resource` that is a scope
descriptor and not a path stays unreported, as today.

W13 keeps checking `sources[].resource` only. The other path fields of §6 are Q6.

#### 1.3 Trust tier (§5.3)

`_derive_trust_tier` uses only current `verified` events:

- An event counts when it has both `by` and `at`, and its `at` is not earlier
  than `generated.at`. With no `generated`, every complete event is current.
- Tier names and the actor rule do not change: a current `human:<id>` event gives
  `human-reviewed`; any other current actor gives `machine-confirmed`; otherwise
  `unverified`.
- A bare mapping in `verified` reads as a list of one event.

This applies to every bundle: §12.1 gives no fallback for older versions, and the
tier can only go down. It reaches `okf-schema show`, `okf-schema trust` and the
API (`show_bundle`). No error or warning is added for an event that is no longer
current. Dates that cannot be parsed are Q4.

okfreq requirements keep their tier: they write a `verified` event from the
approval and no `generated` block, so the event is always current.

#### 1.4 Dates (§5, §5.5)

- `generated.at`, `verified[].at` and `stale_after` accept a date-time with an
  offset, or a date alone, which means the start of that day in UTC. Quoted and
  native YAML values read the same.
- A concept is stale when the current instant is at or after `stale_after`. The
  result no longer depends on the time zone of the machine.
- An empty or null `stale_after` is the same as none.
- A `stale_after` that cannot be parsed, including a date-time with no offset, is
  never presented as fresh. W16 stays a warning and its text says so. How `trust`,
  `list` and the API show it is Q3.
- `okfreq` uses the same parser (`src/okf_schema/okfreq/core.py` imports
  `_parse_stale_after`) and follows the same rules.

#### 1.5 Bundle contents (§3)

`collect_markdown_files` and `has_markdown_files` leave out:

- any file or directory under the bundle whose name starts with `.`;
- any file whose real path is outside the bundle, symbolic links followed.

The test applies to the path below the bundle root, so a bundle kept in a folder
whose own path contains a dot name still works. Non-Markdown files remain
assets. Markdown files that are not concepts are Q1.

#### 1.6 Empty and single values (§11.2)

- null, `""` and `[]` count as an absent field in the provenance, trust and
  lifecycle checks.
- A single item is accepted where `tags`, `sources` or `verified` expects a list.
  A text `tags` value is one tag, never split at commas; `stats_bundle`, which
  ignores it today, counts it.
- Values outside a vocabulary are kept as written and never give an error from
  okf-schema's own rules. No output presents an unknown `status` as `stable`.
  A project's own JSON Schema can still refuse a value.

#### 1.7 Messages

- W10 names OKF 0.3 and lists the `human:`, `team:` and `process:` forms next to
  `<producer>/<version>`.
- The W12 message prints the source id. Today it prints the literal text
  `{ref_id}`, because one fragment is not an f-string.
- Other messages and docstrings that name "OKF 0.2" as the target name 0.3
  (`validator.py`, `projection.py`, `okfkb/navigate.py`).

#### 1.8 New bundles

`okf-schema init`, `okfkb init` and `okfreq init` write `okf_version: "0.3"` in
the root `index.md`. They change no version in an index that already exists.

Regenerating an index keeps the root frontmatter as written, including `title`,
`description`, `license` and extension keys (§8). This works today and gets a
regression test.

### 2. Human documentation

- `docs/source/reference/validation-codes.md`: W10, W11 (stale), W12, W13, W16, the trust
  tier and the date rules; a table of the version policy of 1.1.
- `docs/source/reference/okf-schema-vs-spec.md`: target 0.3, current upstream
  address, the version policy, and each remaining difference from 0.3 with its
  reason (the answers to Q1, Q2, Q5, Q6 and Q8 land here).
- `docs/source/reference/okfreq-frontmatter.md`: "plain OKF v0.2 bundle" becomes
  0.3; the `superseded_by` sections follow Q2.
- `docs/source/how-to/validate-standalone-files.md`: version wording and the
  effect of `--bundle-root` on path fields.
- `docs/source/explanation/project-feature-coverage.md`: the feature and evidence
  rows that name 0.2.
- `README.md` and `AGENTS.md`: the target version and the reference file they
  point to.
- A short upgrade note in the version-policy section tells a bundle owner what
  can change on an existing bundle: a lower trust tier when the review is older
  than the content, staleness counted in UTC, and the path rule once the bundle
  declares 0.3.

`CHANGELOG` is generated and is not edited by hand.

### 3. Standalone agent skills

- `skills/okf-schema/references/okf-v0.3.md`: new, the upstream 0.3 text, made the
  same way as `okf-v0.2.md`, with its source commit. The 0.2 and 0.1 references
  stay for older bundles.
- `skills/okf-schema/SKILL.md`: target version, link to the new reference, code
  table, trust and staleness rules, version policy.
- `skills/README.md` and `skills/okfreq/references/operations.md`: version wording.
- The new reference ships in the package and is reachable from `SKILL.md`.

### 4. Scaffold guidance

- `src/okf_schema/data/kb/_schema/Base.schema.yaml` and `Finding.schema.yaml`:
  descriptions name 0.3. Dates and actors are described by the rules above.
- `src/okf_schema/data/kb/guidelines/knowledge-base.guidelines.md`: target version,
  and one rule: after editing verified content, update `generated.at`, and expect
  the trust tier to drop until it is verified again.
- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`: version
  wording. The installed copies are refreshed by their recipes, not edited.
- The `superseded_by` type in `Finding`, `Experiment` and `Playbook` changes only
  if Q2 says so.

An existing project's schemas and guidelines are not touched without its own
`init --force`, as today.

### 5. Concrete examples

- `examples/okfkb-hw-knowledge-base/_schema/{Base,Finding}.schema.yaml` stay equal
  to the shipped schemas.
- Generated example outputs are refreshed with their recipes.
- The version declared by existing examples is Q7.

### 6. Requirements

Requirement identities are kept. `SwRS-OKFSCHEMA-CORE-006` and `-001` are in state
`proposed`, so their text can be edited.

- `SwRS-OKFSCHEMA-CORE-006` (provenance and lifecycle): title and text name 0.3.
  S1 takes current events only; S2 reads a date alone as the start of the day in
  UTC; S3 no longer says that an unusable `stale_after` is "not reported stale"
  without a signal (Q3); S5 lists `team:`. New scenarios cover an event older than
  `generated.at`, and path resolution by declared version.
- `SwRS-OKFSCHEMA-CORE-001` (validation): a scenario for the version policy, with
  a 0.2 bundle and an unknown version. S2 follows Q1 and Q4.
- `SwRS-OKFSCHEMA-CORE-002`, and the okfkb and okfreq requirements on `init`: new
  bundles declare 0.3.
- `SwRS-OKFSCHEMA-CORE-004`, `-005`, `-009` and `-010`: reviewed for the bundle
  contents of 1.5, and changed only where a statement is no longer true.
- `requirements/tiers/log.md` gets one entry with the decision. Titles and links
  in indexes and parent requirements are regenerated.

### 7. Verification and packaging

Tests that pin `0.2` as the created version are updated
(`tests/test_kb_scaffold.py`, `tests/test_skill_resources.py`). Tests that read a
0.2 bundle are kept as they are: they prove the compatibility.

## Out of scope

- Converting existing bundles of users. No command rewrites `okf_version` unless
  Q7 asks for one.
- Running a computation or an attester.
- The items that §12.2 of the specification defers to a later version.
- Commenting on a ticket, releasing, or publishing a new version.
- Any extra scope the answers to Q1 to Q8 leave out.

## Evidence

### Version matrix

Parametrized test, one case per line. Each bundle holds one concept in `a/` with
`sources[].resource: data/x.md`.

| Declared version | File exists at | Expected |
|------------------|----------------|----------|
| `"0.1"` | bundle root | no error, no W13 |
| `"0.2"` | bundle root | no error, no W13 |
| none | bundle root | no error, no W13 |
| `"0.3"` | bundle root | no error, one W13 suggesting `/data/x.md` |
| `"0.9"` (unknown) | bundle root | no error, one W13, not refused |
| each of the five | directory of the concept | no error, no W13 |
| each of the five | nowhere | no error, one W13 |

### Other tests

- **Paths:** `/` form, percent-encoded name, fragment, URL, scope descriptor. A
  path that leaves the bundle gives no finding, and a test proves the file system
  is not queried for it.
- **Trust:** event before, equal to and after `generated.at`; no `generated`;
  event without `at`; a human event that is out of date next to a current machine
  event gives `machine-confirmed`; date alone against date-time.
- **Dates:** the same concept gives the same staleness with the machine set to
  UTC-11 and UTC+14, at one instant on each side of midnight UTC.
- **Contents:** a dot file, a dot directory, a bundle under a dot directory, and a
  link that leaves the bundle (skipped only where the host cannot create one).
- **Values:** null, `""`, `[]`, a text `tags`, and a bare mapping in `verified`.
- **Messages:** W10 names `team:`; W12 prints the id.
- **Index:** regeneration keeps `title`, `description`, `license` and an `x-` key.
- **Worked example:** the `finance` bundle of Appendix A, used as a fixture and
  read at a date from 2026-06-15 to 2026-12-31, gives: income-statement
  human-reviewed and fresh; revenue human-reviewed and fresh; profit
  machine-confirmed and stale.

### Checks on shipped files

These read the files of the head under test, not copies:

- the shipped OKF-KB schemas and guidelines, through `importlib.resources`;
- `skills/okf-schema/references/okf-v0.3.md` is in the built wheel and linked from
  `SKILL.md`;
- the example schemas equal the shipped ones;
- no shipped file still names 0.2 as the target. Mentions about reading older
  bundles are allowed.

### Scenario for the Driver

With the package built from the head and installed in a new environment:

1. Run `okf-schema init`, `okfkb init` and `okfreq init` in three empty folders.
   Each root `index.md` declares `"0.3"`, and each bundle passes its own
   validation.
2. On a bundle declaring 0.2 that 0.19.0 validates with no error, run
   `okf-schema validate`: still no error, exit code 0.
3. On a concept with a `human:` event, run `okf-schema trust`: `human-reviewed`.
   Set `generated.at` to a later date and run it again: `unverified`.
4. On a knowledge base declaring 0.2 that 0.19.0 accepts with `okfkb validate`,
   run `okfkb validate`: still accepted, exit code 0, no new warning.
5. Run `okf-schema validate` on the repository's own requirements and on each
   example: no new error compared with 0.19.0.

### Project checks

- `okfreq update-coverage requirements`
- `okfreq validate requirements --prose --check-links --project-root .`
- `okfreq lint requirements --prose --check-links --project-root .`
- `okfreq trace requirements --json`
- `just preflight`, with its generated changes reviewed

## Questions for the Chief of Staff

None of these is decided. Each has a recommendation.

**Q1. Do our stricter errors stay, where 0.3 says the bundle is conformant?**
Today these are errors: a `.md` with no frontmatter (E1) or no `type` (E2), a
`log.md` below the root (E6), a `sources` entry with no `resource` (E8), a
`verified` entry with no `by` or `at` (E9). OKF 0.3 skips or ignores them, with a
warning; it accepts a nested `log.md` outright. *Recommended:* drop E6, and make
the others warnings for all bundles; `okf-schema validate --strict` and
`okfkb validate` still fail on them. Frontmatter that is present but cannot be
parsed stays an E1 error, and so does a duplicate source id (E8). The catch: a
project that relies on the plain exit code to find a missing `type` must add
`--strict`.

**Q2. What happens to `superseded_by`?** OKF 0.3 wants one path, used with
`status: deprecated`. OKF-KB and okfreq store a list of IDs. *Recommended:*
okf-schema accepts and checks the one-path form; `okf-schema update` rewrites
links for it too; OKF-KB and okfreq keep their lists, documented as a local
difference. *Alternative:* rename the local field and write the OKF path next to
it, which is exact but migrates every existing knowledge base and requirement.

**Q3. How is an unparseable `stale_after` shown?** The API field `stale` is true
or false today. *Recommended:* keep `stale` as it is, add a field that says the
value is malformed, print `stale: malformed` in `trust` and `[STALE?]` in `list`.

**Q4. What do incomplete or unparseable provenance values do?** OKF 0.3 requires
`generated.by`, but our own `lint` creates `generated` with only `at` when it
migrates an old `timestamp`. *Recommended:* a missing `generated.by` is a
warning, only in bundles that declare 0.3, because `okfkb validate` fails on
warnings. The migration stays as it is, since it cannot know the author. For
the tier, an event whose `at` cannot be parsed, or that is compared with a
`generated.at` that cannot be parsed, is not current: the tier goes down, never
up. A missing `generated.at` (E7, an error today) follows the answer to Q1, and
leaves complete events current.

**Q5. Do path fields become edges of the graph in this CR?** §6.4 counts them next
to body links. Today `graph`, `backlinks` and the links written by `lint` use body
links only. *Recommended:* add them to `graph` and `backlinks`, and leave the
links written by `lint` alone, so existing files do not change.

**Q6. Does this CR add checks that do not exist today?** Two are possible. (a) The
missing-file warning W13 for the other path fields of §6: `resource`,
`computation`, `executor.resource`, `attester.resource`, `superseded_by`. (b) The
`Attested Computation` rules: `runtime` required, shape of `parameters` and
`computation`. *Recommended:* (a) yes, only in bundles that declare 0.3, since the
resolver exists; (b) no, in a separate CR, with the gap listed in
`okf-schema-vs-spec.md`.

**Q7. How do existing bundles move to 0.3?** *Recommended:* by hand, with the
upgrade note, and no new command. This repository's `requirements/tiers/index.md`,
the OKF-KB example and the okfreq example move to `"0.3"`. The
`ai-llm-knowledge-base` example stays at 0.1, as a real case of an older bundle.

**Q8. Does formatting stop rewriting values that did not change?** 0.3 says a tool
SHOULD NOT do it. Today the formatter writes the whole frontmatter again when one
value changes, keeping comments and quotes. *Recommended:* out of scope, listed as
a known difference, because it needs a different way of writing YAML.
