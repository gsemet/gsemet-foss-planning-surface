# Answers

Short name: `conformance-view`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

conformance-view-Q1. Where is a known deviation written?
User: "Dans la requirement (Recommande)", after a mockup: `config.yml` names the standard of the scope (`follows: {name, version}`), the deviation is written in the requirement that describes the behaviour, and the report gathers those of the scope under the standard's name ("Suit GFM 0.29 - 1 ecart connu", then one line per requirement).

Decided by the Chief of Staff:
- `follows` is optional and also takes a `url`. Both fields are optional: without them, no output changes.
- Shown in the HTML site, the chunks and the Markdown summary, and present in the JSON report as an addition. The one-page report follows if it already shows scopes.
- A deviation on a requirement whose scope follows no standard is a warning. A requirement no longer in force is not listed.
- On an approved requirement, adding the field alone is allowed as `scenarios:` is.
- The report's own words stay in English.
- Lands after `guideline-form`, whose section on standards then names these fields.

Destination: running batch batch-03.
The section on standards is specified in `guideline-form`: `../requirements-guideline-form-of-a-require/03-change-spec.md`; this change then moves the standard from the scope description to `follows`.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 A `known_deviation`, one text; Q2 A `version` optional; Q3 A okf-schema uses it on its own requirements (scope `core` follows OKF 0.3), so this CR lands after CR-124. The other choices are accepted.
`guideline-form` is CR-126, `gardening-audit` CR-127: cite them by number. No question is left: update the specification to say so.
Spec critic: none (optional fields, nothing changes without them).

Specification approved by the user (2026-12-26): "Les quatre". The user merges the PRs.
