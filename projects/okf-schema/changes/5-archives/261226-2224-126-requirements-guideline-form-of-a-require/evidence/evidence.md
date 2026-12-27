# CR-126 evidence, round 1

Windows, Python 3.12, worktree on the CR's branch (not committed by the Coder). Baseline: `5bfe42a`.

## C1: the three sections and each rule

`## Scopes`, `## Form of a requirement` and `## Standards the product relies on` sit in this order
between `## Granularity` and `## Identities` of the maintained guideline.

| Decision | Sentence that carries the rule |
|---|---|
| 3 title | "Present tense, says what someone obtains" (StRS), "Present tense, says what the software does" (SwRS); "Title: short, not an imperative (\"Export the rows\"), no final period." |
| 3 statement | "one sentence in an EARS form (always true, `When`, `While`, `Where`, or `If … then`), with exactly one `SHALL` and one named subject." |
| 3 user need | Table row "User need": StRS "The need behind the statement, in the stakeholder's words, without a solution", SwRS "None". |
| 3 rationale | Table row "Rationale": StRS "`### Rationale and constraints`"; "Rationale of a SwRS: its reason is the user need and the rationale of the StRS it derives from." |
| 3 implementation detail | "no function, class, file or internal message name and no internal value in the title or the statement." and "It stays when it is the requirement itself" |
| 4 | "A scope is a capability of the product, named as its users would name it. It is not a test group or suite, nor a process." |
| 5 | "presume that it conforms. Do not restate the standard as requirements."; "Specify only what the product adds to the standard and where it deviates from it."; "List the known deviations."; "Link examples of the standard as evidence" |
| 6 | "These rules guide the requirements written or edited from now on. An older requirement stays valid and is not rewritten only for its form." |
| 11 | "puts them in a scope marked `apart: true`, never in a product scope." |
| 12 | "Name the standard and its version in the `description` of the scope that relies on it"; "The project guideline links the test that runs the examples of the standard." |
| 13 | "Why a behaviour was chosen or changed goes in the `tiers/log.md` entry that names the SwRS. Do not add a rationale section to a SwRS." |

## C2: the new test

`test_packaged_guideline_teaches_scopes_form_and_standards` passes at the head. Run against the
guideline of `5bfe42a` (its `resources.files` pointed at a copy of that text), it raises
`AssertionError`.

## C3: generic text

The added lines of the guideline hold no Studio name, scope, actor or limit, no wording check, no
conformance view and no `follows` entry. A search for those words matches only "also follows the
"Known issue" rule" and "plain conformance".

## C4: nothing lost

`git diff 5bfe42a --numstat` of the maintained guideline: 62 added, 0 removed. Outside the three
new sections the additions are three pointers: two in "While editing", one in "Tier-specific
authoring formats".

## C5: `okfreq init` in an empty folder

The installed guideline has `## Scopes`, `## Form of a requirement` and `## Standards the product
relies on`; `base.schema.yaml` reads "Short present-tense name of the requirement: no imperative,
no final period."

## C6: a project created with 0.21.0

Created with `uvx --from okf-schema==0.21.0`, with one StRS "Export report" and one SwRS "Write
CSV". The head's `okfreq init --force` changed one file only,
`requirements/guidelines/requirements.guidelines.md` (checksums of every file before and after).
`okfreq validate` gave identical output and exit 0 before and after: 2 requirements, 0 errors,
0 warnings.

## C7: copies

`test_repository_guideline_is_the_installed_shipped_text` passes. The example's copy and the
repository's copy are identical (line endings aside).

## C8: setup skill

`test_installed_okfreq_setup_skill_is_complete_and_self_contained` installs the family with
`install_skill_family` and checks the new "Scopes" row and the absence of the old one.

## C9: requirements

Against `5bfe42a`, only `SwRS-OKFSCHEMA-OKFREQ-002.md` and `log.md` differ under
`requirements/tiers/`. `just requirements-lint` (both commands, inside preflight) passed.

## C10: `just preflight`

Exit 0: 2323 passed, 16 skipped, coverage 96.17 %, documentation build succeeded.

Not exercised on Windows:

- the 16 skipped tests of `tests/test_acceptance_*.py` ("Acceptance tests run the installed POSIX
  console scripts");
- `test_installed_wheel_commands_install_complete_families_without_source_checkout`, which returns
  early on Windows;
- `requirements-use-case-diagram.svg`, byte-exact on Linux only: the rewritten file was restored.

## C11: titles of the documented commands

The nine commands carry the titles of the specification's table, unchanged from its proposals.
`okfreq new strs --help` and `okfreq new swrs --help` both print
`okfreq new strs "A user reads the requirement coverage"`. In the tutorial the three body headings
repeat their titles, and `test_traceability_tutorial_runs_from_existing_feature_to_updated_contract`
passes (preflight).
