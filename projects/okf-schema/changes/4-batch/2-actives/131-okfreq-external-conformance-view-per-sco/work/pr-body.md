## Description

A project can name the published standard a scope follows (`follows` in `config.yml`) and write a known deviation in the requirement that describes the behaviour (`known_deviation`). The reports then gather the deviations of the scope under the name of the standard:

```text
Follows GFM 0.29: 1 known deviation
  SwRS-MD-014  Nested lists   A list item indented by one space stays in the parent paragraph.
```

Both fields are optional. okfreq reports what the project wrote: it does not check conformance.

### Changes

- `config.yml`: `scopes.NAME.follows` with `name`, and optionally `version` and `url`; `okfreq validate` and `lint` report wrong values.
- Requirements: `known_deviation`, a one- or two-sentence text in inline Markdown. An empty or non-text value is an error. A new warning `W008` reports the field in a scope that follows no standard.
- Reports: HTML site, chunks and manifest, one-page report, Markdown summary and JSON report (new optional keys; format numbers unchanged).
- Shared guideline: names the two fields, and allows adding only `known_deviation` to an approved requirement.
- Docs (the okfreq configuration, frontmatter, CLI and report format references), the packaged skills `okfreq`, `okfreq-setup` and `okfreq-gardening`, the new requirement `SwRS-OKFSCHEMA-OKFREQ-023` and the okfreq example (rebuilt with `just refresh-okfreq-examples`) follow; the published specification page gains a short section on a standard and its deviations. okf-schema's own scope `core` now follows OKF 0.3, with five known deviations.

### Impacts

A project that uses neither field sees no change in its reports, apart from the published JSON Schemas, which declare the new optional keys. Existing projects need no migration.

**Blast radius:** low. Both fields are optional and every new output key is an addition.

### Deliverables

- `examples/okfreq-examples`: the scope `Core` follows RFC 4180, with one real deviation.

In the two "before" pictures of the example's pages, the commit in the footer is that of the folder that held the copy of the example, not 011a1c0.

**Area page of the example**

Before (011a1c0):

![Area page of the example, before](https://github.com/user-attachments/assets/89dae353-d9e6-4c03-b187-d183a5d86e65)

After (f49f4bd):

![Area page of the example, after](https://github.com/user-attachments/assets/27efd7f9-d9d0-408e-8dc0-c836cb558681)

**Requirement page**

Before (011a1c0):

![Requirement page, before](https://github.com/user-attachments/assets/04c3f174-ab73-4083-bc59-a59dcca63749)

After (f49f4bd):

![Requirement page, after](https://github.com/user-attachments/assets/365c0cea-6b99-4786-91a5-3ae8d2b9122f)

**One-page report**

Before (011a1c0):

![One-page report, before](https://github.com/user-attachments/assets/31b90365-1a48-4bea-ab32-5a8ce8ab5d7d)

After (f49f4bd):

![One-page report, after](https://github.com/user-attachments/assets/ee20e086-1979-486b-a7bf-415230234514)

**okf-schema's own scope `core`, five deviations (f49f4bd)**

![Area page of core with five deviations](https://github.com/user-attachments/assets/afdc25d4-e150-43d1-9f3e-883e9ac01869)

### Human decisions

- A deviation is written in the requirement that describes the behaviour; `config.yml` names the standard of the scope.
- The field is `known_deviation`, one text per requirement.
- `version` is optional in `follows`.
- okf-schema uses the feature on its own requirements in this change.

### Known gaps

- The Markdown summary keeps a deviation's Markdown as written, so raw HTML or a `javascript:` link in that field reaches the `.md` file. A host that renders the file as HTML must sanitize it.
- The macOS check did not run at f49f4bd: no runner took the job, and it was cancelled.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at f49f4bd)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings
- [x] Review passed (at f49f4bd)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
