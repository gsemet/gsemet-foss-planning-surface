# An agentic security review at the end of the development loop

## Origin

Relayed by the Chief of Staff of the project markdown-okf-schema-studio on 2026-12-01, on the
owner's word: issue gsemet/markdown-okf-schema-studio#556, question sec-scan-ci-Q4, answered
« A. Demande chantier » (the option: a separate request in chantier, where the Verifier runs a
security skill). Not grilled.

## Asked

An agentic security review at the end of the development loop: the Verifier (or a step after it)
runs a security skill on the CR's diff, for what static tools cannot judge:

- is a flagged secret real?
- is a dynamic execution reachable with untrusted input?
- unsafe instructions in a `SKILL.md`.

## Context

The HOL registry scan of that project's plugin
(https://hol.org/registry/plugins/gsemet%2Fmarkdown-okf-schema-studio#trust) flagged two false
positives that a static scanner could not tell apart: a test fixture token read as a hardcoded
secret, and Playwright's `page.$$eval` in a QA script read as a dangerous dynamic execution.

The static part is done on the project's side, by a CI job (its CR `security-scan-ci-job`).

## Read in chantier (2026-12-01, b600ec4f, not run)

A project can already add a review step of its own in the `chantier` section of its `AGENTS.md`
(`skills/chantier/references/review-step.md`, `docs/agents-and-models.md`): it runs after the
Inspector approves and answers with the same verdict. The grill settles what chantier should add
to that, and where the step sits (the Verifier, or a step after it).