# docs: correct the OKF-Schema vs spec page against OKF 0.3

## Goal

A reader of `docs/source/reference/okf-schema-vs-spec.md` learns exactly where `okf-schema`
differs from OKF 0.3: every quotation is the text of OKF 0.3, every section number is right,
every rule that is stricter than OKF 0.3 is listed, and the sections come in a readable order.

Documentation only: no change of behaviour. The change ships as one pull request.

## Baseline and source of truth

- Text and code baseline: `origin/main` 5bfe42a (0.21.0).
- OKF text: `skills/okf-schema/references/okf-v0.3.md`, the copy shipped with the skill. It is
  never edited. Below, "§" always means a section of that text.
- Codes in force: the `### <code>: <title>` headings of
  `docs/source/reference/validation-codes.md` whose title is not `Retired`. There are 33:
  E0, E1, E3, E4, E8, E10, E11, W0 to W24 and I1.

## What changes

### 1. Quotations of the page

The page has three block quotations. None is in OKF 0.3. Each is replaced by this text, copied
from the shipped file, with its section number:

| Page section | Wrong today | OKF 0.3 text to quote |
|---|---|---|
| Frontmatter, `type` (line 36) | "Type values are **not** registered centrally. Producers SHOULD pick…" | §4.1: "OKF does not register type values centrally. Consumers MUST accept unknown types. Usually, a consumer treats an unknown type as a generic concept." |
| Frontmatter, extra keys (line 42) | "…SHOULD NOT reject documents with unrecognized fields." | §4.1, the start of **Extensions**: "Producers MAY add keys at any level, also inside mappings that this specification defines (for example a `sources` entry, `generated`, a `verified` entry, `executor`, or `attester`). Consumers MUST NOT reject documents that contain unknown keys. A producer that modifies an existing file MUST keep the keys that it does not know." |
| Links (line 256) | "The specific kind of relationship is conveyed by the surrounding prose…" | §6.1: "A link from concept A to concept B asserts a *relationship*. The text near the link tells the specific kind (references, joins-with, depends-on). The link itself does not." |

Rules for every quotation of the page, kept or added:

- A block quotation holds one continuous extract of OKF 0.3 and nothing else. Only line breaks
  may differ. No ellipsis, no added emphasis.
- The line directly above or below it names the section, in the form `OKF 0.3 §4.1`.
- A sentence that is not an exact extract is written as a paraphrase, with no quotation marks
  and no `>`.

### 2. Section numbers and statements about OKF

- Cross-linking is cited as §6.1, not §5 (line 250).
- "Path fields are not graph edges" keeps §6.2 for the definition of a path field and adds §6.4,
  the section that makes a path field an edge. That is the rule `okf-schema` does not follow.
- "Version policy" (line 13) cites §12.1 for the fallbacks of older bundles, which a consumer
  MAY apply, and §12 for an unknown version, which a consumer SHOULD NOT refuse. Today it says
  that §12 asks a consumer to read 0.2 and 0.1.
- The statements with no number today get one: only `type` is required (§4.1), a concept at the
  root (§3), files that are not Markdown (§3.2), both link forms valid (§6).
- The two sentences of the introduction on validity (lines 6 to 8) are corrected. "Every bundle
  that passes `okf-schema` validation is a valid OKF bundle" is false on the baseline:
  - a `log.md` with the heading `## July 6` breaks §9 and passes with the warning W5;
  - a root `index.md` whose frontmatter is not readable YAML breaks §11.1, and `validate` gives
    no finding, even with `--strict`.

  The page says what is true: `okf-schema` checks conformance and more; run `--strict` to make
  the warnings count; the root `index.md` frontmatter is the known exception.
- In the summary table, "Must match a schema file in `_schema/`" for `type` is corrected. A type
  with no schema is accepted with the warning W6, and W6 is given only when the bundle has
  schemas.
- The link to the OKF specification (line 4) goes to `SPEC.md` at the commit
  `527e81aff55992be21507e97004286789126f88c`, as in `docs/spec/` and `docs/source/specifications/`,
  and no longer to the `main` branch, which can move away from the quotations.
- "Scan" (line 278) says that every `.md` file except `index.md` and `log.md` is read. It is corrected:
  `lint` takes the links of the concepts only. `index.md`, `log.md`, a `.md` file that is not a concept
  (W19), and any file or folder whose name starts with `.` are left out.

Every other section number of the page is checked against the shipped text. The numbers in
"Differences kept on purpose" for `superseded_by` (§5.4, to add) and for a link that leaves the
bundle (§3.2, to complete with §6) are part of this check.

### 3. The complete list of stricter rules

The page gets a section "Rules stricter than OKF 0.3". It says first what "stricter" means:
`okf-schema` reports something that OKF 0.3 accepts or does not ask for. Then it gives one table
row per code, with the code, what `okf-schema` reports, what OKF 0.3 says and its section.

| Code | Reported by okf-schema | OKF 0.3 |
|---|---|---|
| E4 | The frontmatter breaks the project's own schema. This includes an unknown key when the schema sets `additionalProperties: false`, and a single value where the schema wants a list | No schema language; unknown keys are never a reason to reject (§4.1); one item is accepted as a list of one (§11.2) |
| E8 | Two `sources` entries with the same `id` | Not stated (§5.1 only calls `id` a stable key) |
| W1 | No `title` or no `description` | Both optional (§4.1) |
| W2 | A Markdown link to a file that does not exist | Accepted, "not malformed" (§6.1) |
| W3 | No `generated.at` | The family is optional (§5), and only `generated.by` is REQUIRED in it (§5.2) |
| W4 | A folder of concepts with no `index.md` | Optional (§8, §11.2) |
| W5 | Any level-2 heading of `log.md` that is not exactly a date, such as `## Notes` | Only date headings must have the `YYYY-MM-DD` form (§9). For a date in another form, W5 follows OKF |
| W6 | A `type` with no schema, in a bundle that has schemas | Unknown types are accepted (§4.1) |
| W7 | A block-style list in the frontmatter | Any YAML mapping (§4); the examples of §5.1 use block lists |
| W8 | The legacy `timestamp` key | Replaced by `generated.at` (Appendix B.1); an unknown key is accepted (§4.1) |
| W10 | A `verified[].by` in no known actor form. The name before `/` or `:` must start with a letter and hold only letters, digits, `.`, `_` and `-` | Two actor forms, with no limit on these characters (§7) |
| W12 | A footnote whose label is no `sources` id, an ordinary footnote `[^1]` included | Footnotes are part of the body syntax (§4.2); only a footnote that attributes a claim uses a source `id` (§5.1) |
| W13 | A path field that names a missing file. A scope descriptor that holds a `/` or a `.` is read as a path | No rule requires the file to exist, apart from `computation`, which is then missing (§10.3); a scope descriptor is not a path (§6.2) |

Two stricter rules have no code, and the same section states them:

- A bundle that holds a link to the outside is refused with exit code 2. OKF only says not to
  follow it (§3.2) and not to read outside the root (§6).
- `--strict` makes every warning fail the run, also for things that §11.2 says are no reason to
  reject a bundle (missing optional fields, unknown types, broken links, a missing `index.md`).

So that no code looks forgotten, the page then lists the 20 other codes in two short groups:

- **Follow OKF 0.3**: E1 (§4, §11.1), E3 (§8 and §9), W9 (§4.2), W11 and W16 (§5.5), W18 (§9),
  W19 (§3.2), W20 (§5.1, §11.2), W21 (§5.2, §11.2), W22 (§5, §5.2), W23 (§5.4), W24 (§12).
  E3 on a `log.md` belongs here: §9 says `log.md` has no frontmatter.
- **About the tool's own features or arguments, not about OKF**: E0, E10, E11, W0, W14, W15,
  W17, I1.

E5, E6 and E7 are retired. Nothing is added for them.

Each row links or points to [Validation codes](validation-codes) for the detail; the page does not
copy that reference.

### 4. Order of the page

"See also" is in the middle of the page (line 93), sections 3 to 5 are apart, and the linter
section comes before the section on links that explains it. The new order:

1. Introduction, then version policy
2. Frontmatter is validated against JSONSchema
3. Additional properties are schema-controlled
4. Root concepts and attachments
5. Relative paths are preferred over bundle-relative paths
6. `links` and `backlinks`: managed link metadata
7. Rules stricter than OKF 0.3 (new)
8. Differences kept on purpose with OKF 0.3
9. Summary of differences
10. What the linter does
11. See also, last

The page's own headings lose their numbers, so that "§3" can only mean the OKF text. The internal
reference "(see §3 below)" becomes a link to the section. "Differences kept on purpose" no longer
repeats what the new section says (E8, the link that leaves the bundle, W19): a rule is explained
once, and the other place points to it. Text that only moves keeps its words, its examples and its
commands.

### 5. The same mistakes elsewhere

- `docs/spec/okf-schema.md`, "Where okf-schema is stricter than OKF 0.3" (line 840): the list omits
  W2, W5, W6, W8, W13, the refusal with exit code 2 and `--strict`. It is completed to the same
  13 codes and two rules as the page, with the same reasons in one line each. The findings table,
  the examples, their markers and the tool version of the header do not change.
- `docs/spec/okf-schema.md`, "Known gaps" (line 880): the entries are said to be those "at version
  0.19.0", but the header says 0.21.0. The sentence refers to the tool version of the header, with no
  number of its own, so that it cannot fall behind again. The three gaps stay: the tests of the file
  check at each run that they are still real.
- `docs/spec/okf-kb.md`, `docs/spec/okf-rec.md` and the four pages of
  `docs/source/specifications/`: read on the baseline, they hold no quotation of OKF and no wrong
  section number. They do not change, unless the coder finds one of these mistakes there. The version
  named by "Known gaps" in the first two is the open question at the end.

### 6. A guard against the next drift

`.github/guidelines/product-maintenance.guidelines.md` asks each change to review the tests. Three
tests are added to `tests/test_public_specs.py`, in the style of the file (pytest functions, no
class). They read the shipped files of the repository, not copies:

- each block quotation of the page is in `okf-v0.3.md`, inside the section named beside it, once
  the white space is normalised;
- each `§` number of the page is a section of `okf-v0.3.md`;
- the codes of the page's three groups are, together and with no code twice, the codes in force of
  `validation-codes.md`; and the stricter codes are the same in the page and in
  `docs/spec/okf-schema.md`.

The row "Public specifications" of `docs/source/explanation/project-feature-coverage.md` names the
page and these tests.

## Decisions carried from `02-answers.md`

- The page is corrected against the shipped OKF 0.3 text, not against 0.2 as the request asked.
- Every quotation verbatim, every section number right, every rule stricter than 0.3 listed from the
  codes in force, sections in a readable order.
- "SHOULD NOT reject" becomes the MUST NOT of §4.1 and §11.2; cross-linking is §6.1.
- E5, E6 and E7 are retired: nothing to add. E3 on a `log.md` is no longer stricter than OKF.
- The same mistakes are fixed in `docs/source/specifications/` and `docs/spec/` where they exist.
- Documentation only: no change of behaviour. Nothing migrates Studio. The release is out of scope.
- The unreadable root `index.md` is filed as its own inbox item, `validate-unreadable-root-index`; this
  change only documents it.
- The three tests of part 6 are added.
- The page's link to the OKF text goes to the fixed commit.
- Both outdated facts are fixed in this change: the files that `lint` reads (part 2) and the version
  named by "Known gaps" of `docs/spec/okf-schema.md` (part 5).

## Out of scope

- Any change under `src/`, `skills/`, `examples/` or `requirements/`, any new or changed finding, and
  any change of severity.
- The unreadable root `index.md` that `validate` does not report: this change only documents it. The
  correction of the tool is its own inbox item, `validate-unreadable-root-index`.
- `validate` calling a bundle with W5 "conformant": the page tells the truth about it, the tool does
  not change.
- The Studio migration, the release, its notes and the version number.
- `validation-codes.md`: its section numbers were checked and are right.

## Surfaces reviewed

Human documentation, the repository specification and the tests change. The runtime, the agent skills,
the scaffold guidance, the requirements and the examples do not: no behaviour changes, and none of
them quotes OKF 0.3 or lists the stricter rules. The pull request says so.

## Evidence

Every check reads the files at the head under test. The only prepared texts are the disposable bundles
of C4, C5 and C12 and the broken copies of C7, which the shipped files cannot hold.

The commands need the project's environment (`just dev`). On the machine where this was written, the
default Python 3.15 cannot build `librt` 0.12.0, a dependency of `mypy`, so `uv run` stops before any
check. Python 3.12, which CI uses, is installed there and runs the tool. The full environment on 3.12
(`uv sync --python 3.12 --all-groups --all-extras`) was not tried.

- **C1**: each block quotation of `okf-schema-vs-spec.md` is found in
  `skills/okf-schema/references/okf-v0.3.md`, in the section named beside it (white space
  normalised). The page no longer holds "SHOULD NOT reject", "registered centrally. Producers" or
  "conveyed by the surrounding prose".
- **C2**: each `§` number of the page exists in `okf-v0.3.md`, and a reader confirms, one by one, that
  the section says what the page attributes to it. The list of numbers and verdicts is in the report.
  Cross-linking is §6.1.
- **C3**: the page's three groups hold the 33 codes in force of `validation-codes.md`, each once, and
  none of E2, E5, E6, E7, E9. The 13 stricter codes are those of the table above, and
  `docs/spec/okf-schema.md` lists the same 13.
- **C4**: the stricter rows are true of the tool. On disposable bundles outside the repository,
  `okf-schema validate` gives the code named for: an ordinary footnote `[^1]` (W12), a heading
  `## Notes` in `log.md` (W5), a `type` with no schema beside a `_schema/` (W6), and none without
  `_schema/`, a missing `resource` file in a 0.3 bundle (W13), the actor `tool x/1` (W10), and
  `tags: one` against a schema that wants an array (E4).
- **C5**: the introduction is true of the tool: a bundle with `## July 6` in `log.md` exits 0, and 1 with
  `--strict`; a bundle whose root `index.md` has unreadable frontmatter exits 0 in both cases.
- **C6**: the headings of the page follow the order of part 4, "See also" is the last one, no heading
  of the page has a number, and no example or command of the old page is lost (compare the fenced
  blocks before and after).
- **C7**: the new tests fail when they should: on a scratch copy, one changed word in a quotation, one
  `§99` and one removed code each turn one test red. On the head, `uv run -- pytest
  tests/test_public_specs.py` is green.
- **C8**: the documentation builds with no warning (`uv run -- sphinx-build -W -b html docs/source
  docs/_build/html`), and the rendered page shows the tables and the internal links working.
- **C9**: `git diff --stat origin/main...HEAD -- src skills examples requirements` is empty.
- **C10**: `just preflight` passes, and its generated diffs were reviewed.

- **C11**: the page's link to the OKF specification is the one of the commit
  `527e81aff55992be21507e97004286789126f88c`, the same as in `docs/spec/okf-schema.md`, and the page
  holds no link to `SPEC.md` on `main`.
- **C12**: the two outdated facts are corrected. The "Scan" step of the page is true of the tool: on a
  disposable bundle, a `.md` file with no `type` that links to a concept adds no `backlinks` entry to
  that concept when `okf-schema lint` runs. "Known gaps" of `docs/spec/okf-schema.md` no longer names
  0.19.0, and the tests of the known gaps are green.

## Questions for the Chief of Staff

The first four questions are settled in `02-answers.md` and written in the parts above. Checking the
fourth one again on the baseline showed one more:

1. **The same "0.19.0" in the two sibling specifications.** The settled answer covers "Known gaps" of
   `docs/spec/okf-schema.md` only. `docs/spec/okf-kb.md` (line 812) and `docs/spec/okf-rec.md` (line
   559, "None known at version 0.19.0") have the same outdated version, under a header that says 0.21.0.
   Correct these two lines in this change too? Recommendation: yes, one line in each file. Without a
   yes, they stay as they are.

## Addendum (Chief of Staff, 2026-12-26)

The last open question is answered yes: the "version 0.19.0" sentences of `docs/spec/okf-kb.md` and `docs/spec/okf-rec.md` are corrected in the same way as the one of `docs/spec/okf-schema.md`, and check C12 covers the three files.
