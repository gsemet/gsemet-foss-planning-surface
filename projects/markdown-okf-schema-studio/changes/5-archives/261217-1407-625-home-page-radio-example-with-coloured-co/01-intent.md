# Home page: radio example with coloured code, three-row diagram

Home page of the requirements site (the page that explains how a requirement is anchored to its code and tests): a better worked example and a redrawn traceability diagram.

1. The worked example shows the radio choice list requirement (today SwRS-MDOKFSTUDIO-GFM-040, a Studio addition) instead of the checkbox one. Its code excerpts are syntax-coloured, the line carrying the marker is highlighted with the file's real line numbers, and the sentence "The marker could not be read from this file when the site was built." no longer appears (root cause: a `@tests_req` marker carries a `#S<n>` fragment that the marker reader never matches).
2. The traceability diagram becomes three rows: requirements (StRS, SwRS, cross-cutting rules), sources (code with `@implements_req`), tests (tests with `@tests_req`, acceptance tests with `@accepts_req`), with the same links and meanings and the site's existing style.

The relayed specification, with its decisions 2a to 2e, is in `intake/request.md`; it was written on a stray planning folder and is judged again here (see `02-answers.md`). Requirement ids are read through the restructure CR's committed mapping, and the home page requirement (today SwRS-MDOKFSTUDIO-CORE-069) is also reworded by the rewrite part 4 CR.

Depends on: the restructure CR (`restructure-requirements-pure-gfm-scope`) and the rewrite stack, last part `rewrite-requirement-texts-part-4-workspa`.
