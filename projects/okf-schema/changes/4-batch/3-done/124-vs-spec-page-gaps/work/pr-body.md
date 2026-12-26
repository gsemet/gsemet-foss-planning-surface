## Description

Corrects the page that compares `okf-schema` with OKF 0.3 (`docs/source/reference/okf-schema-vs-spec.md`). Documentation and tests only; the tool behaves as before.

- The three quotations are now the text of OKF 0.3, each with its section number.
- Section numbers and statements about OKF are corrected. The page no longer says that every bundle passing validation is valid OKF, and it lists the cases known to pass `validate --strict` while breaking OKF 0.3, without claiming that the list is complete.
- A new section, "Rules stricter than OKF 0.3", lists the stricter codes and the two stricter rules that have no code, and sorts the other codes in force.
- The sections are reordered, lose their numbers, and "See also" comes last.
- `docs/spec/okf-schema.md` gets the same stricter list. Its bundle rule 6 and the `W4` row of its findings table now say that the `index.md` rule is for folders below the root; rule 6 also names a folder that holds only a `log.md`. The "Known gaps" sentences of the three specifications no longer name an old version.
- The page also corrects two statements about the tool: `lint` takes links from concepts only, and a `type` with no schema is accepted with `W6`, given only when the bundle has schemas. Its link to OKF now points to a fixed commit.
- New tests keep the page's quotations, section numbers and code lists in step with the shipped files.

The runtime, the agent skills, the scaffold guidance, the requirements and the examples do not change: no behaviour changes, and none of them quotes OKF 0.3 or lists the stricter rules.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at d9831ec)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (at d9831ec)

## Autonomous decisions

- The introduction lists several known cases that pass `validate --strict`, where one exception was planned: the review found that there are others.
- The `W4` row of the findings table in `docs/spec/okf-schema.md` was reworded, although that table was meant to stay unchanged.

## Known gaps

- `validate` still does not report the cases the page lists (root `index.md` frontmatter, `index.md` without a section of entries, `log.md` entries without date headings, concept frontmatter ended early by a `----` line); this change only documents them.
- "Known gaps" in `docs/spec/okf-kb.md` still names two gaps of OKF-Schema that `docs/spec/okf-schema.md` no longer lists.
- `docs/source/index.md` still says that OKF-Schema bundles are OKF-compliant.
- The `W4` row of the findings table in `docs/spec/okf-schema.md` says any folder below the root; a folder with only assets or subfolders gets no `W4` (rule 6 of the same file is exact).
- "Known gaps" of `docs/spec/okf-schema.md` does not name the cases the page lists.
- The page says that a warning fails the run only with `--strict`. That is true of `validate`; `lint --check` also fails on `W5`, and `kb validate` on `W1` and `W5`.

## Internal references

- CR-124, batch-03.
