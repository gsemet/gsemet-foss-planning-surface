## Summary

`okfreq generate-report` now draws each use case diagram as inline SVG itself, in one headless Chromium, instead of leaving Mermaid source for every host to draw. A site that shows the report (GitHub Pages, Read the Docs, Markdown OKF Studio) shows the same drawing without drawing it again. Every colour in the drawing is a CSS custom property with a neutral default, so a host restyles it by setting variables only.

## Deliverables

- New optional extra `okf-schema[diagrams]` (Playwright, then `playwright install chromium`). Without it the diagram keeps its Mermaid source and okfreq prints one warning that says what to install.
- New option `okfreq generate-report --require-diagrams` turns that warning into an error (exit 1, nothing written).
- Site, chunks and single page hold `<figure class="ucd">` with an `<svg role="img">`. The single page gets a "Use case diagrams" section. The manifest `pages[].diagram` keeps the Mermaid source; `format_version` is unchanged.
- Seven variables `--okfreq-diagram-fill|text|border|line|alt|note|sticky`, each falling back to an existing `--okfreq-*` name and then to its neutral default. No literal colour is left in a drawing.
- A seventh variable, `--okfreq-diagram-sticky`, styles the note of a sequence diagram, because Mermaid hard-codes that yellow. With only the six set and sticky unset, the sequence sample differs from Studio's by 2.37%; a host that wants Studio's look sets sticky too.
- Same source gives the same SVG: ids come from the requirement ID and the random generator is seeded. A checked-in example is compared byte for byte on Linux, structurally elsewhere.
- A diagram Mermaid refuses stops generation with `Cannot draw the use case diagram of <id> (<file>): <message>`.
- okf-schema's own requirements gain a use case diagram and a new SwRS, the docs build always passes `--require-diagrams`, CI and `.readthedocs.yaml` install Chromium.
- Docs, agent skill, examples and the feature map are updated.

No screenshot: the figures are checked by pixel comparison against Studio's own drawing (0.040% state, 0.244% sequence, 0.808% flowchart, with the cream values set) and by the dark and default variable sets in the tests, not by attached pictures.

## Blast radius

Grade: 2. The report generator, CI jobs, the docs build and Read the Docs setup change. Contributors now need the extra and Chromium to run `just docs` and `just preflight` (`just dev` installs both). Revert is possible but also needs the CI and Read the Docs changes reverted together.

## Autonomous decisions

- The ink default follows the current `viewer.css` value rather than the older value in the change specification's table.
- The drawing replaces every CSS named colour Mermaid writes by the closest drawing variable, and seeds `Math.random`; both are needed for no literal colour and identical output, and the specification does not name them.
- Each diagram is drawn in its own fresh page, for identical output.

## Known gaps

- **UNVERIFIED:** the GitHub Pages publication and the Read the Docs build of the branch (the publishing job is skipped on pull requests).
- **UNVERIFIED:** Chromium on Read the Docs, until its first build of this branch.
- Read the Docs without Chromium (draw in the reader's browser, `READTHEDOCS` exemption) is not implemented; it is only needed if the first Read the Docs build shows Chromium cannot run there.

<details>
<summary>Details</summary>

## Changes

- `src/okf_schema/okfreq/html_diagrams.py`: draws every active diagram once, replaces colour sentinels by variables, sets role and text alternative.
- `src/okf_schema/okfreq/css_colours.py`: the CSS named colours and the closest-variable match.
- `html_report.py`, `html_pages.py`, `html_single.py`, `html_manifest.py`, `html_assets/viewer.css`, the `generate-report` command.
- `pyproject.toml`, `uv.lock`, `justfile`, `.github/workflows/ci.yml`, `.readthedocs.yaml`, `docs/source/_ext/okfreq_report.py`.
- `requirements/`, `docs/source/`, `skills/okfreq/`, `examples/okfreq-examples/`, test fixtures.

## Human decisions

- Always pass `--require-diagrams` in the docs build, on Read the Docs and locally.
- Draw at generation time in a headless browser from an optional extra, with Mermaid 12 shipped in the package.

## Impacts

Users of `okfreq generate-report` with HTML output see drawn diagrams when the extra is installed. Contributors need `just dev` again once.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `78dcfae`: `just preflight` pass
- [x] Evidence: after at `78dcfae` (pixel comparison and colour scans above); no before, the feature is new
- [x] Review: approved at `78dcfae`
- [x] Verified at `78dcfae`
- [x] CI green at `78dcfae`: preflight 3.12 and 3.13 (Linux, byte comparison of the checked-in SVG), macOS, Windows

</details>

## Internal references

CR-121, batch-02.
