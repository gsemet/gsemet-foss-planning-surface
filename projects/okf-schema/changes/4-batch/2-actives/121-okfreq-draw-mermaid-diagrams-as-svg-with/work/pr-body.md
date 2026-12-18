## Summary

`okfreq generate-report` now draws each use case diagram as inline SVG itself, in one headless Chromium, instead of leaving Mermaid source for every host to draw. A site that shows the report (GitHub Pages, Read the Docs, Markdown OKF Studio) shows the same drawing without drawing it again. Every colour in the drawing is a CSS custom property with a neutral default, so a host restyles it by setting variables only.

## Deliverables

- New optional extra `okf-schema[diagrams]` (Playwright, then `playwright install chromium`). Without it the diagram keeps its Mermaid source and okfreq prints one warning that says what to install.
- New option `okfreq generate-report --require-diagrams` turns that warning into an error (exit 1, nothing written).
- Site, chunks and single page hold `<figure class="ucd">` with an `<svg role="img">`. The single page gets a "Use case diagrams" section. The manifest `pages[].diagram` keeps the Mermaid source; `format_version` is unchanged.
- Seven variables `--okfreq-diagram-fill|text|border|line|alt|note|sticky`, each falling back to an existing `--okfreq-*` name and then to its neutral default. No literal colour is left in a drawing.
- Same source gives the same SVG: ids come from the requirement ID and the random generator is seeded. A checked-in example is compared byte for byte on Linux, structurally elsewhere.
- A diagram Mermaid refuses stops generation with `Cannot draw the use case diagram of <id> (<file>): <message>`.
- okf-schema's own requirements gain a use case diagram and a new SwRS, the docs build always passes `--require-diagrams`, CI and `.readthedocs.yaml` install Chromium.
- Docs, agent skill, examples and the feature map are updated.

No screenshot is attached yet: evidence pictures of the default, cream and dark variable sets of one figure are produced for the verification.

## Blast radius

Grade: 2. The report generator, CI jobs, the docs build and Read the Docs setup change. Contributors now need the extra and Chromium to run `just docs` and `just preflight` (`just dev` installs both). Revert is possible but also needs the CI and Read the Docs changes reverted together.

## Autonomous decisions

- The ink default follows the current `viewer.css` value rather than the older value in the specification's table.
- The drawing seeds `Math.random` and maps the named colours `black` and `white`, both needed for identical output and not named in the specification.
- The Studio cream comparison test adds the note and signal colours that Studio derives itself to its reference theme.

## Known gaps

- **UNVERIFIED:** byte equality of the checked-in SVG on Linux. It was drawn on Windows; CI is the first Linux run.
- **UNVERIFIED:** Chromium installation on CI runners and on Read the Docs, until their first runs.
- Read the Docs without Chromium (draw in the reader's browser, `READTHEDOCS` exemption) is not implemented; it is only needed if the first Read the Docs build shows Chromium cannot run there.

<details>
<summary>Details</summary>

## Changes

- `src/okf_schema/okfreq/html_diagrams.py`: draws every active diagram once, replaces colour sentinels by variables, sets role and text alternative.
- `html_report.py`, `html_pages.py`, `html_single.py`, `html_manifest.py`, `html_assets/viewer.css`, the `generate-report` command.
- `pyproject.toml`, `uv.lock`, `justfile`, `.github/workflows/ci.yml`, `.readthedocs.yaml`, `docs/source/_ext/okfreq_report.py`.
- `requirements/`, `docs/source/`, `skills/okfreq/`, `examples/okfreq-examples/`, test fixtures.

## Human decisions

- Always pass `--require-diagrams` in the docs build, on Read the Docs and locally.
- Draw at generation time in a headless browser from an optional extra, with Mermaid 12 shipped in the package.

## Impacts

Users of `okfreq generate-report` with HTML output see drawn diagrams when the extra is installed. Contributors need `just dev` again once.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-121, batch-02.
