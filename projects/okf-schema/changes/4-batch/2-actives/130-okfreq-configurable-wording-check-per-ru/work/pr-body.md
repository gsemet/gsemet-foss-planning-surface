## Description

`okfreq validate` and `okfreq lint` can now check how requirements are worded. A project chooses, rule by rule under `wording` in `config.yml`, whether a rule is off, a warning (`W007`, exit 0) or an error (exit 1, and `lint` writes nothing).

| Rule | What it reports |
|---|---|
| `one_shall` | a description without exactly one `SHALL` |
| `description_length` | a description longer than the word limit (60) |
| `implementation_detail` | inline code, or a number with a unit, in a title or description |
| `title_length` | a title longer than the character limit (70) |
| `title_imperative` | a title that starts with one of the listed verbs |
| `subject` | a description whose subject is not in the project's list |
| `actors` | an StRS title that names no actor of the project's list |
| `sections` | a mandatory section of the tier missing or out of order |
| `scenario_kind` | a scenario heading without a known kind |
| `use_case_diagram` | a use case diagram in a SwRS |

- An existing project gets no wording finding until it lists a rule; `okfreq init --force` does not add them.
- One difference without any rule: a scenario heading with text in parentheses before the colon, such as `### Scenario S1 (nominal): X` or `### Scenario (empty file): Rows`, is now read without that text (S1 titled X; Rows) in the `scenarios:` block that `W003` suggests.
- A project newly created by `okfreq init` gets the rules as warnings. `subject` and `actors` wait for their list of names.
- Where `scenario_kind` is on and its `kinds` include `nominal` and `boundary`, `okfreq new swrs` writes these two kinds in the scenario headings.
- Draft, proposed and approved requirements are checked; deprecated and superseded ones are not.
- `--prose`, `W001` and `W002` behave as before.

The checks read the form of a text, not its meaning: a text without a finding can still be a bad requirement. The verbs are English, and `SHALL` is the only keyword read.

This repository turns on, as warnings, the four rules its requirements already meet: `implementation_detail`, `title_length`, `sections`, `use_case_diagram`. The shipped guideline, the skills, the documentation, the public specification, the example and a new requirement (`SwRS-OKFSCHEMA-OKFREQ-021`, proposed) follow.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at c4f26d4, Windows, Python 3.12)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

A new project now gets `W007` on texts that break a rule, which is the intent of the change.

## Autonomous decisions

- Four more refusal messages cover settings of the wrong shape, such as `wording` that is not a mapping.
- A scenario kind is compared case-sensitively.
- An unknown tier under `sections.tiers` is refused only when `tiers` is written.

## Human decisions

- The rules are off for existing projects; new projects get them as warnings.
- A new project gets 60 words and 70 characters as limits.
- The actor is read in the StRS title.
- No exemption for a single requirement in this change.

## Known gaps

- **UNVERIFIED:** the Linux byte comparison of the example use case diagram; only its `aria-label` was edited, and it could not be run on Windows.
- **UNVERIFIED:** the Linux CI jobs, which do not run while this pull request targets another branch than `main`.
- `okfreq config-merge` writes a wrong `wording` value taken from the source file, and the next command refuses it, as other settings already do.

## Internal references

CR-130 of batch-03. Stacked on the branch of CR-127 (#107).
