## Description

A project can name the published standard a scope follows (`follows` in `config.yml`) and write a known deviation in the requirement that describes the behaviour (`known_deviation`). The reports then gather the deviations of the scope under the name of the standard:

```text
Follows GFM 0.29: 1 known deviation
  SwRS-MD-014  Nested lists   A list item indented by one space stays in the parent paragraph.
```

Both fields are optional. okfreq reports what the project wrote: it does not check conformance.

### Changes

- `config.yml`: `scopes.NAME.follows` with `name`, and optionally `version` and `url`; `okfreq validate` and `lint` report wrong values.
- Requirements: `known_deviation`, a one or two sentence text in inline Markdown. A new warning `W008` reports it in a scope that follows no standard.
- Reports: HTML site, chunks and manifest, one-page report, Markdown summary and JSON report (new optional keys; format numbers unchanged).
- Shared guideline: names the two fields, and allows adding only `known_deviation` to an approved requirement.
- Docs, packaged skills, requirements and the okfreq example follow; the published specification page gains a short section on a standard and its deviations. okf-schema's own scope `core` now follows OKF 0.3, with five known deviations.

### Impacts

A project that uses neither field sees no change in its reports, apart from the published JSON Schemas, which declare the new optional keys. Existing projects need no migration.

**Blast radius:** low. Both fields are optional and every new output key is an addition.

### Deliverables

- `examples/okfreq-examples`: the scope `Core` follows RFC 4180, with one real deviation.

### Human decisions

- A deviation is written in the requirement that describes the behaviour; `config.yml` names the standard of the scope.
- The field is `known_deviation`, one text per requirement.
- `version` is optional in `follows`.
- okf-schema uses the feature on its own requirements in this change.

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
