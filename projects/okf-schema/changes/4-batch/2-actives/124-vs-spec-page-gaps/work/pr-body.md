## Description

Corrects the page that compares `okf-schema` with OKF 0.3 (`docs/source/reference/okf-schema-vs-spec.md`). Documentation and tests only; the tool behaves as before.

- The three quotations are now the text of OKF 0.3, each with its section number.
- Section numbers and statements about OKF are corrected. The page no longer says that every bundle passing validation is valid OKF, and it names the known exception: an unreadable frontmatter in the root `index.md`.
- A new section, "Rules stricter than OKF 0.3", lists the stricter codes and the two stricter rules that have no code, and sorts the other codes in force.
- The sections are reordered, lose their numbers, and "See also" comes last.
- `docs/spec/okf-schema.md` gets the same stricter list. The "Known gaps" sentences of the three specifications no longer name an old version.
- New tests keep the page's quotations, section numbers and code lists in step with the shipped files.

The runtime, the agent skills, the scaffold guidance, the requirements and the examples do not change: no behaviour changes, and none of them quotes OKF 0.3 or lists the stricter rules.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [ ] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- An unreadable frontmatter in the root `index.md` is still not reported by `validate`; this change only documents it.
- "Known gaps" in `docs/spec/okf-kb.md` still names two gaps of OKF-Schema that `docs/spec/okf-schema.md` no longer lists.
- `docs/source/index.md` still says that OKF-Schema bundles are OKF-compliant.

## Internal references

- CR-124, batch-03.
