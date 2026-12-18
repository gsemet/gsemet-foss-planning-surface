## Description

A site that embeds the report chunks (`okfreq generate-report --html-chunks`) can now rebuild its home page, requirement pages and search box from the manifest and the viewer alone. This closes the gaps Markdown OKF Studio found when it tried to replace its own report code with the chunks. The manifest stays format 1: every change is an addition.

Deliverables:

- **Manifest figures**: `figures` gains `fully_traceable`, `fully_traceable_percent`, `exemptions`, `paths`, `scenarios`, `stakeholder_test_coverage`, `lifecycles`, `retired` and `known_issues`; each `scopes[]` entry gains the same `figures`. Percentages in the manifest have two decimals (`33.33`); the pages keep one.
- **Per requirement**: `file`, `implemented_in_files`, `tested_in_files` and `known_issues` for active and retired requirements.
- **Retired requirements** show their file path (a link at the commit when a GitHub origin exists).
- **Hooks for hosts**: `paths-hint` and `scope-id` classes, `--okfreq-count`, `data-okfreq-hint` and `data-okfreq-nothing` on the search field, and a visible focus ring on that field.
- **Map**: the dash of an option's pill is set by a class rule so a host's bare-element rule cannot remove it; map text is no longer underlined; every map number is rounded half up (`200.5` gives `201`) and written without `.0`.
- **`--folder-links`** (with `--html-chunks` only): chunk links and the chunks' `search-index.js` leave out `index.html`; the manifest records `links: "index" | "folder"`. The site and the single page do not change.
- **Docs and requirements**: reference page, embed how-to, CLI reference, the `okfreq` skill guide, SwRS-016, -018 and -019, the coverage map and the example manifest are updated.
- No screenshot: the visible changes (focus ring, search texts, dashed pill under a host rule) were checked in a headless browser and are described, not pictured, here.
- **Tests**: a manifest contract test, a test that runs the "page to copy" of both guides on format 2 chunks, and additions to the metro and stylesheet tests.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 03d8cab)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings
- [x] Reviewed: inspector approved at 62e4757, committed as 2f2cd07 (the changelog line was added at 03d8cab)

## Blast radius

Grade: **2**. Shared report code and the manifest contract change, but only by additions. Rounding in the map changes some coordinates by one unit, and manifest percentages change from one to two decimals. `git revert` restores the previous behaviour; hosts that read the new keys would need to stop reading them.

## Autonomous decisions

- `manifest_schema()` lists the new keys (`links`, `scopes[].figures`, the new requirement keys) as required, because the producer always writes them. A manifest written before this change does not validate against the new schema, although the format number stays 1.
- The Feat commit subject is shorter than the one the first draft used, to fit the 71-character limit of the commit guideline.

## Known gaps

- The search texts, the focus ring and the map under a hostile host rule are checked in a browser by hand only; the tests read the shipped script and stylesheet as text.
- CI does not run on this PR: its base is another feature branch and the workflow runs on pull requests to `main` only. The full local check (`just preflight`) passed at 03d8cab.
