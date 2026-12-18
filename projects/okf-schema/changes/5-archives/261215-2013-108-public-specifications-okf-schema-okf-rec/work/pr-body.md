## Description

Adds three public specifications, written for agents, in `docs/spec/`, and a "Specifications" section for human readers in the Sphinx documentation (`docs/source/specifications/`, with a "Tracing in code" walk-through for OKF-REC): OKF-schema (`okf-schema`), OKF-KB (`okfkb`) and OKF-REC (`okfreq`). Each states what the format should be relative to OKF 0.3, with valid and invalid examples, a conformance checklist, the reasons for the main choices and a list of known gaps between the specification and the tool at 0.19.0. `tests/test_public_specs.py` runs the examples and checks the specifications against the schemas, the validation codes and the CLI.

No command, schema, message, validation code or packaged file changes.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Surfaces reviewed

- Human documentation: new Specifications section, home page card, `okf-schema-vs-spec` link, `project-feature-coverage` row.
- README: links to the specifications. Requirements: the three specification files and the human pages are added to `documentation_files` of SwRS-OKFSCHEMA-CORE-009, SwRS-OKFSCHEMA-OKFKB-003 and SwRS-OKFSCHEMA-OKFREQ-008, with one entry in `requirements/tiers/log.md`; no new requirement.
- Runtime, `skills/`, scaffold data, `examples/`, packaging, CI: not affected (documentation and tests only; `docs/` is not shipped in the wheel).

## Known gaps

- The human pages link to the specifications on `main`; those links return 404 until this PR is merged.
- The human pages were edited by hand against the humanizer skill's rules; the skill itself could not be invoked in this environment.
- The specifications list the gaps they know of at 0.19.0 (W7 on block lists of mappings, W13 on scope resources, the `init` schema declaring `timestamp`, index entries that keep old descriptions, no check of `Attested Computation` fields, `index` rewriting authored sections; and, in OKF-KB, no check of finding immutability, of the status of a superseded finding, or of `replaced_by` targets).

## Checklist

- [x] I have run `just preflight` and all checks pass (at d7b2872)
- [x] I have added tests that prove my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (`sphinx-build -W` clean)

<details>
<summary>Internal references</summary>

CR-108, batch-02. Verified at d7b2872; local `just preflight` passed at d7b2872; no CI check listed at d7b2872.

</details>
