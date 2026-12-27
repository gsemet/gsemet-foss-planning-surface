# validate: warn about four breaks of OKF 0.3 that pass silently

## Goal

A user who runs `okf-schema validate` learns of the files that OKF 0.3 refuses. Today four cases
pass without a word, even with `--strict`. Each one gives a warning that names the file and says
what to change. No project that is valid today starts to fail, except with `--strict`.

The documentation stops listing these cases as unseen, and its four wrong statements about
conformance and warnings are corrected.

The change ships as one pull request.

## Baseline

- Code and text: `main` at 6d01bc2 (0.22.0). Every behaviour called "today" was run on it.
- OKF text: `skills/okf-schema/references/okf-v0.3.md`, never edited. "§" means a section of it.
- Last code in use: `W24`. Retired codes are never reused.
- `okf-schema validate` and `lint`, `okfkb validate` and `update`, and `okfreq validate` and `lint`
  all call `validate_bundle` in `src/okf_schema/validator.py`. A check written there reaches them all.

## Decisions kept from the answers

1. Warn everywhere. All new codes are warnings (`W`), never errors.
2. New codes follow the last one in use. Each message names the file and the change to make.
3. The checks are in the shared base checks, so `okf-schema`, `okfkb` and `okfreq` report them, in
   `validate` and in `lint`. One exception: `okfreq` leaves W27 out, as it does W4, because
   `okfreq lint` writes the indexes itself.
4. The new codes fail only `validate --strict` (and `validate-md --strict`). The codes that make
   `okfkb validate` or `lint --check` fail today do not change.
5. `lint` reports the new codes and does not rewrite the text for them.
6. The other rules of §8, §9 and §11.1 that `validate` does not check are listed below. The ones of
   the same kind that need no choice from the user are part of the new codes. The rest is out of scope.
7. A bundle made by `okf-schema init`, `okfkb init` or `okfreq init`, and this repository's own
   bundles and examples, get none of the new warnings.
8. The documentation leftovers of `intake/request.md` are all in scope.

## What changes: the four codes

| Code | Case | OKF 0.3 | Files |
|---|---|---|---|
| `W25` | The frontmatter of the root `index.md` cannot be read | §4, §8.1, §11.1 | root `index.md` |
| `W26` | A line that opens or closes the frontmatter is not exactly `---` | §4, §11.1 | concepts and other non-reserved `.md` files, root `index.md`, files of `validate-md` |
| `W27` | An `index.md` has no section of links | §8 | every `index.md` |
| `W28` | A `log.md` has entries and no date heading | §9 | every `log.md` |

There is one code per case because each has its own correction. The messages below fix the content;
the coder may adjust the wording, not drop a part.

### W25: unreadable frontmatter of the root index.md

Given once, on the root `index.md`, for any of these causes. The message holds the cause:

| Cause | Today | Cause in the message | Fix in the message |
|---|---|---|---|
| Invalid YAML, a key written twice included | silent | the parser's problem and the line number in the file | correct the YAML at that line |
| Valid YAML that is not a mapping (a list, a text) | silent | what was found | write `key: value` lines, such as `okf_version: "0.3"` |
| A date that does not exist, such as `2026-13-45` | traceback | the parser's problem | correct the value |
| The first line is `---`, the next non-blank line is a `key:` line, and no line closes the block | silent | the block is never closed | add a line `---` after the last key |
| A byte order mark stands before the first `---` | silent | the byte order mark | save the file as UTF-8 without it |

Message: `File '<path>' has frontmatter that cannot be read: <cause>. Its keys, 'okf_version'
included, are ignored. Fix: <fix>.`

- An empty block, or one with only comments, stays an empty mapping: no finding.
- An index that only starts with a `---` rule, with no `key:` line after it, has no frontmatter: no
  finding.
- `bundle_version` still returns `None` for such a file, so the bundle keeps the rules of a bundle with
  no version. W25 and W24 therefore never come together.
- The finding is added where W24 is (`_report_unknown_version`, called by `validate_bundle` and
  `validate_markdown_files`), so `validate-md --bundle-root` gives it too, once.
- The nonexistent date raises `ValueError`, which nothing catches. Here it is caught for the root
  `index.md` only. A concept with such a date keeps its traceback: the change request
  `non-utf8-file-traceback` holds that part.

### W26: a frontmatter line that is not exactly `---`

`extract_frontmatter` ends the block at the first line that starts with `---`, and opens it on a first
line that starts with `---`. That reading does not change, so no concept gets a new `E1`.

- One finding for each such line: `----`, `---text`, or `---` followed by spaces or tabs.
- Message: `File '<path>' line <n> is '<line>' and <opens|closes> the frontmatter. OKF 0.3 takes only a
  line that is exactly '---'. Fix: write '---' alone on that line.` For a closing line it adds:
  `Everything below it is read as the body: if the frontmatter goes on, remove the line.` The quoted
  line keeps its trailing spaces and is cut at 40 characters.
- It is given beside `E1`, and beside `W19`: with a `type` written below the `----`, the tool sees a
  file with no `type`, and W26 is what explains it. `W19` is otherwise still the only finding of a
  file that is not a concept.
- A nested `index.md` or a `log.md` with frontmatter keeps `E3` alone, because the block must go.
- A file with Windows line endings is read as today: `---` followed by CRLF is exact.
- `lint` already removes trailing spaces when it rewrites a concept, so `--- ` can disappear after
  `lint`. That stays. `lint` never changes a `----` line.

### W27: an index.md with no section of links

A section of links is a heading with at least one link somewhere below it.

- Heading: `#` to `######`, or a text underlined with `===` or `---`. A link is an inline link, a
  reference link, an autolink `<https://…>` or an HTML `<a href>`. Fenced code and HTML comments
  do not count.
- It is given when the body is empty, holds only prose, or lists links with no heading above.
- It is **not** given when the folder has nothing to list: no concept in it or in a folder below it.
  This is what keeps the root index of `okf-schema init` (no body), `okfkb init` (`# knowledge`) and
  `okfreq init` (`# Requirements`) free of the warning.
- Message: `File '<path>' has no section of links: OKF 0.3 groups the entries of an index under a
  heading. Fix: write a heading such as '# Contents' and list the links below it. 'okf-schema index'
  or 'okfkb update' writes the list; when the file holds text with no heading, add the
  heading by hand above the list.`
- The last part is needed: on an index that holds only prose, `okf-schema index` adds its zone at the
  end and no heading, so the command alone does not end the warning. `index` itself does not change.
- A new concept in a fresh bundle gives W27 on the root index until the index is generated.

### W28: a log.md with entries and no date heading

- Given once when the file has text other than headings, and no heading that is exactly a valid
  `YYYY-MM-DD` date. The heading may have any level, be indented by up to three spaces, or be
  underlined with `===` or `---`: OKF states no level. Fenced code and HTML comments do not count.
- It is not given when `W5` is given for the same file, because the correction is the same one.
- An empty `log.md`, or one with only a title, has no entry to date: no finding.
- `W5` and `W18` keep their exact behaviour, and `log_heading_findings` its result.
- Message: `log.md '<path>' has entries and no date heading. OKF 0.3 groups them by date, newest first.
  Fix: put each entry under a heading '## YYYY-MM-DD'.`

## What changes: the commands

| Command | With only new codes |
|---|---|
| `okf-schema validate`, `validate-md` | printed, exit 0 |
| `okf-schema validate --strict`, `validate-md --strict` | printed, exit 1 |
| `okf-schema lint`, `lint --diff`, `lint --check` | printed; they add no failure. `--check` still fails on a pending change, `W5` and `W18` only |
| `okfkb validate`, `okf-schema kb validate` | printed, exit 0, like `W19` |
| `okfkb update` | printed with the other remaining findings, exit code unchanged |
| `okfreq validate`, `okfreq lint`, `okfreq lint --check` | W25, W26 and W28 printed as warnings, for the `tiers/` folder; exit code unchanged |

- `src/okf_schema/okfkb/cli.py`: `okfkb validate` fails today on every warning except `W19`
  (`NOT_A_CONCEPT_CODE`). The exemption becomes the set `W19`, `W25`, `W26`, `W27`, `W28`. Any other
  warning still fails it, and the failure line still counts only the failing ones.
- Its success line does not change when there is no finding, or when `W19` is the only code. With a
  new code it reads `Validation passed (0 errors, 0 failing warnings, <n> warning(s) that do not
  fail).`, because the bundle does break OKF 0.3.
- The last line of `okf-schema validate`, with no error and without `--strict`, says today
  `Bundle is conformant (<n> warning(s)).`. When one of the new codes is present it reads
  `No errors, but the bundle does not follow OKF 0.3 (<n> warning(s)).` Otherwise the line does not
  change, and `--strict` keeps its own line. `validate-md` keeps `Validation passed: <n> warning(s).`
- `src/okf_schema/okfreq/core.py`: W27 joins `_OKF_IGNORED_CODES`, for the reason W4 is there. `okfreq`
  reports the three others.

## What changes: documentation, skills and requirements

### The leftovers of the request

1. `docs/source/index.md`, "OKF-Schema bundles are OKF-compliant": replaced by a true statement.
   `okf-schema` checks many rules of OKF 0.3, not all of them; the link to the vs-spec page stays.
2. `docs/spec/okf-kb.md`, "Known gaps": the introduction no longer names "the `init` schema" and "the
   index body", which `docs/spec/okf-schema.md` does not list. It says that the gaps of OKF-schema
   apply to a KB bundle too, with the link and without copying the list.
3. `docs/spec/okf-schema.md`, "Known gaps": the four cases are now reported, so they are not gaps. Two
   entries are added for what stays unseen beside them, each with its `gap` marker and its check in
   `tests/test_public_specs.py`: an index whose only link under a heading is inside prose, and a log
   with entries above its first date heading.
4. `docs/spec/okf-schema.md`, the `W4` row: "A folder below the root that holds a concept or a `log.md`
   has no `index.md`".
5. The sentence that a warning fails the run only with `--strict` is corrected in
   `docs/source/reference/okf-schema-vs-spec.md` ("Rules stricter than OKF 0.3") and in
   `docs/spec/okf-schema.md` ("Where okf-schema is stricter"). It is true of `okf-schema validate`.
   `lint --check` also fails on `W5` and `W18`. `okfkb validate` fails on every warning except `W19`
   and `W25` to `W28`.

6. `docs/source/how-to/bootstrap-knowledge-base.md` shows `okfkb validate --strict`, an option that does not
   exist: the command loses the option.

### The vs-spec page

- "These cases are known, and there can be others" drops the four cases. It keeps only what still
  passes `validate --strict`: a link in prose counts as a section of links; log entries above the first
  date heading; and, in a log that has a date heading, a date written another way (`# July 6`,
  `### July 6`, underlined or indented), whose form and order are not checked.
- `W25` (§4, §8.1, §11.1), `W26` (§4, §11.1), `W27` (§8) and `W28` (§9) join "Follow OKF 0.3". None joins the
  table of stricter rules.

### The rest of the surfaces

- `docs/source/reference/validation-codes.md`: one section per code (when, example, fix, which commands
  fail), the heading "W0–W28", the `W19` section (W26 can come with it; `okfkb validate` has more
  exemptions), and "Validation Scope" for both commands.
- `docs/source/reference/okfreq-cli.md`: the base findings on `tiers/` (its exceptions gain W27).
  `docs/source/how-to/validate-standalone-files.md`: W25 and W26 in the code table and in the paragraph on
  `--bundle-root`. `docs/source/specifications/okf-schema.md`: its copy of the sentence of leftover 5.
  `docs/source/reference/api.md`: the codes named on the report of the Python API.
- `docs/spec/okf-schema.md`: four rows in "Findings", the rules in "Bundle and documents", and one
  `invalid` example per code. `docs/spec/okf-kb.md`: each statement that `W19` is the only exemption.
- `docs/source/reference/kb-commands.md`, `docs/source/how-to/setup-okfkb.md` and `README.md`: the
  exemptions of `okfkb validate`. `docs/source/reference/cli.md`: what `lint --check` fails on stays.
- Skills: `skills/okf-schema/SKILL.md` (code table and its heading), `skills/okfkb/SKILL.md` (exemptions),
  `skills/okfreq/references/operations.md` (W25, W26 and W28 on `tiers/`; W27 left out like W4).
- Scaffold: `src/okf_schema/data/kb/guidelines/knowledge-base.guidelines.md` where it speaks of `W19`.
  The scaffolds themselves do not change.
- Docstrings: the code list of `validator.py`, `validate_index`, `validate_log`, `validate_concept`,
  `validate_bundle`, `validate_markdown_files`, and the `lint` and `okfkb validate` help.
- Requirements: a new scenario in `SwRS-OKFSCHEMA-CORE-001` for the four codes, and its S6 amended for
  W26; a new scenario in `SwRS-OKFSCHEMA-OKFKB-004` for the exemptions; `SwRS-OKFSCHEMA-OKFREQ-014` S2
  names W25, W26 and W28, and W27 as left out. Tests carry the markers with the fragment, `okfreq update-coverage` refreshes
  the generated fields, and `requirements/tiers/log.md` gets an entry.
- `docs/source/explanation/project-feature-coverage.md`: the row of the OKF 0.3 findings.
- Walkthroughs that end in `validate --strict` already run `index` or `okfkb update` before it, so
  their text stays true.
- Release notes are written by the version pull request, not here.

### Tests to adapt

Test bundles with a concept and an `index.md` that holds only a title now get W27. This includes several
folders of `tests/fixtures/bundle/invalid/`, and `ROOT_INDEX` and `add_indexes` in
`tests/test_public_specs.py`. Give these indexes a real entry; do not filter W27 out of the
assertions. `tests/test_okf03_lint_output.py` lists every code in `EVERY_CODE`: W25 needs a second
bundle there, since it cannot come with W24.

`skills-evals/fixtures/init-structure-trap` gets W27. It is broken on purpose and stays as it is.

## The other rules of §8, §9 and §11.1

| Rule | Decision |
|---|---|
| §11.1, §4: a root block that is never closed, or stands behind a byte order mark | joins, W25 |
| §11.1, §4: an opening line that is not exactly `---`, and the lines of the root `index.md` | joins, W26 |
| §8: an entry SHOULD have the description of its concept | out: a recommendation, and `index` writes an entry without one when the concept has none |
| §8: each section holds entries | out: a title followed by sections is common, and flagging it is a choice |
| §8: an entry is a list item, not a link in a sentence | out: telling them apart is a choice |
| §8.1: `okf_version` is a quoted string | out: the tool reads `0.3` as `"0.3"` on purpose (`SwRS-OKFSCHEMA-CORE-001` S5) |
| §8.1: a root `index.md` with `okf_version` SHOULD exist | out: every bundle with no version would warn |
| §8.1: `title`, `description` and `license` have the right form | out: a license is an SPDX expression or a path, and telling them apart is a choice |
| §9: entries above the first date heading | out: an introduction may hold a list |
| §9: a date in another form beside correct headings | out: a sub-heading may be a topic |

Already checked: frontmatter of a nested `index.md` or of a `log.md` (`E3`), unreadable concept
frontmatter (`E1`), heading form and order (`W5`, `W18`). The rule that a tool keeps the root frontmatter
when it regenerates the index binds the tool, not the bundle.

## Out of scope

- The rows marked "out" above.
- Any new error, any change to an existing code, and any change to how frontmatter is delimited.
- Any repair by `lint` or `index` of what the new codes report.
- A `.md` file that is not valid UTF-8: it stops `validate` with a traceback today. It has its own change
  request, `non-utf8-file-traceback`.

## Evidence

Each check runs the real commands on files written by the test. A check on a shipped file reads
that file at the head under test. The bundles of broken inputs are prepared texts, because no
shipped bundle may hold them; C9 and C10 are their pair on the shipped files.

- **C1**: W25. For each cause of its table, `okf-schema validate` prints one W25 on the root `index.md`
  with the path, the cause and the fix, exits 0, and exits 1 with `--strict`. There is no traceback. An
  empty block, a block of comments and an index that starts with a `---` rule give none.
- **C2**: W25 comes once from `validate-md --bundle-root`, and never with W24.
- **C3**: a root `index.md` with the date `2026-13-45` gives W25 and no traceback in `okf-schema validate`,
  `lint`, `index` and `list`, `okfkb validate` and `okfkb update`.
- **C4**: W26 for a closing `----`, a closing `---` with a trailing space, an opening `--- ` and a root
  `index.md` closed by `----`, with the right line number. It comes with W19 when `type` is below the
  `----`, and `validate-md` gives it too. A CRLF file with exact `---` lines gives none.
- **C5**: W27 for an empty index, one with only prose and one with a list and no heading, at the root
  and in a subfolder. None for a heading with a link below it, nor for a folder with no concept at
  any depth. After `okf-schema index` on an index of prose, the warning stays; with a heading added
  above the list, it ends.
- **C6**: W28 for a log of prose, one with `# July 6` and one with `### July 6`. None for an empty log, a
  title alone, `### 2026-07-06`, or `2026-07-06` underlined with `---`. A log with `## July 6` gives W5
  and no W28.
- **C7**: exit codes. For a bundle with only new codes, each row of the table of commands holds.
  `okfkb validate` still exits 1 when a `W1` is added. Its success line is unchanged with no finding
  and with `W19` alone.
- **C7b**: with one of the new codes and no error, the last line of `okf-schema validate` is the new one and does
  not hold the word `conformant`; with other warnings only, it is that of the base.
- **C7c**: after `okfreq init` and a first `okfreq new strs`, `okfreq validate`, `lint` and `lint --check` print no
  W27, while `okf-schema validate` on `tiers/` does until the index is written. W25, W26 and W28 are
  printed by the three.
- **C8**: `lint` prints the four codes with the text of `validate`, and leaves the bytes of the root
  `index.md` with unreadable frontmatter, of the prose, and of the `----` line as they were.
- **C9**: fresh bundles made by `okf-schema init`, `okfkb init` and `okfreq init` give none of the four
  codes with `okf-schema validate`, `okfkb validate` and `okfreq validate`.
- **C10**: `requirements/tiers`, `examples/ai-llm-knowledge-base`, `examples/okfkb-hw-knowledge-base` and
  `examples/okfreq-examples/requirements/tiers` give none of the four codes.
- **C11**: documentation. The six leftovers are corrected in the shipped files.
  `tests/test_public_specs.py` passes: every code in force is in the findings table and in one group
  of the vs-spec page, each new `invalid` example gives its code, and each gap has its check.
- **C12**: the vs-spec page lists none of the four cases, and each case it still lists does pass
  `validate --strict` with no finding.
- **C13**: no code that existed before changes its severity, its message or the commands it fails.
- **C14**: `just preflight` passes, `okfreq lint requirements --check --check-links --project-root .` and
  `okfreq update-coverage requirements --check` included. CI is green on Linux and Windows.
