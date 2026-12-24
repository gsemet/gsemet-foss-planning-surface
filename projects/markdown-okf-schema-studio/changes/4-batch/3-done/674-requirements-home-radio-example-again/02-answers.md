# Answers

Short name: `home-example`

- 2026-12-17, the owner (CR-625): the home page example of the requirements site is the radio choice list requirement, with its code and test excerpts.
- 2026-12-23, the owner, asked how to restore it: "Réglage dans okfreq (Recommended)": an okfreq setting, then a small Studio CR.
- 2026-12-23, the owner: "Okf-schéma release tu peux fini l'adaptation" (okf-schema is released, finish the adaptation).

Facts read on 2026-12-23 (not decisions): okf-schema v0.21.0 adds `report_example` in `requirements/config.yml`; the example's excerpts are syntax-coloured with file line numbers and a highlighted marker line; a site that embeds the report sets the colours with `--okfreq-code-*`, needed on a dark background (docs of okf-schema v0.21.0: okfreq-configuration.md, okfreq-report-formats.md, how-to/okfreq-embed-report.md). Studio pins `okf-schema[diagrams]>=0.20.0` in `pyproject.toml`. SwRS-MDOKFSTUDIO-DELIV-001 S1 and its Known issue describe today's plain excerpts; SwRS-MDOKFSTUDIO-MDEXT-005 is the radio choice list.

Destination: running batch batch-16.
Spec critic: no (small change to the published requirements site).
- 2026-12-23, the owner, on which code the excerpt shows (`attributeShift.ts`, today comment lines only; `radioGroups.ts` cannot be chosen): "Montrer la fonction (Recommended)": move the marker below the comment so the excerpt shows the function.
- 2026-12-23, Chief of Staff's own decision: the highlighted marker line takes the site's `--code-bg`, as CR-625 did.
