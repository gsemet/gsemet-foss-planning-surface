# Answers

Short name: `junction-refusal`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

Checked by the Chief of Staff on 0.21.0, Windows, Python 3.12 and 3.13: with a directory junction `tiers/swrs/ext` to a folder outside the bundle, `okfreq validate`, `lint`, `trace`, `index`, `update-coverage`, `status` and `generate-report` all exit 1 with "missing or invalid mapping frontmatter". (Python 3.13: `validate` only.) `okf-schema validate` on the same `tiers/` already refuses with exit 2, "Concept path is outside the bundle".

Decided (no user question needed, told to the user):
- Every okfreq command that reads `tiers/` gives the "outside the bundle" refusal, exit code 2, for a junction or any other directory link that leaves the bundle, before it reads anything behind it.
- Reuse okf-schema's existing check rather than a second one.
- A link that stays inside the bundle keeps today's behaviour.

Destination: running batch batch-03.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 a link to a file is refused too; Q2 the refusal alone, `--json` still prints its object; Q3 dot names: limit documented; Q4 `BundleBoundaryError` raised by the Python API, noted as a change.
Spec critic: none (one existing check reused, small and reversible).

Specification approved by the user (2026-12-26): "Les trois". The user merges the PRs.
