## Summary

The HTML reports okfreq writes are now white by default, and okf-schema's own requirements report is published in two forms: inside the documentation, in its theme, and as a plain site on GitHub Pages. This shows how simply the embeddable report fits in another site.

## Deliverables

- **White built-in theme** for `--html-site`, `--html-single` and the diagram theme: white page and top bar, very light grey cards, readable grey for counts beside headings. No dark mode; the site stays white when the system is dark. No setting, class or manifest key changes, so both format numbers stay.
- **Report inside Read the Docs** at `/requirements-report/`, built from `okfreq generate-report --html-chunks` by a local Sphinx extension (`docs/source/_ext/okfreq_report.py`), a template and a stylesheet that use only the documented embedding contract. It follows the light/dark button. An entry page in Reference and a card on the home page link to it.
- **Plain site on GitHub Pages** at `https://gsemet.github.io/okf-schema/`: a new `publish-requirements-site` job that runs on each push to `main`, after the Linux `preflight` job only.
- README, CONTRIBUTING, reference and tutorial pages, skills, requirement SwRS-OKFSCHEMA-OKFREQ-016 and the feature coverage map are updated. The scaffold in `src/okf_schema/data/` states no colour and is unchanged.

## Blast radius

Grade: 2. Colour values of generated reports, a documentation build step and one CI job change. Reverting restores the previous look; the Pages job only runs on `main`.

## Known gaps

- GitHub Pages must be turned on (Settings > Pages > Source "GitHub Actions") before the merge, or the first deployment fails. Only the first runs on GitHub and Read the Docs can prove the deployment itself.
- With the button on "auto", a diagram already drawn changes colour only at the next load.
- **UNVERIFIED:** an ordinary documentation page compared with a build of the base, and heading, list and table spacing measured in dark.
- **UNVERIFIED:** that the new tests fail on the previous code, and the look before the change (no before capture).

<details>
<summary>Details</summary>

## Changes

- `viewer.css`, `site.css`, `html_pages.py`, `html_single.py`: new values; `h2 small` uses the secondary text colour.
- `docs/source/_ext/okfreq_report.py`, `_templates/okfreq-report.html`, `_static/okfreq-report.css`, `conf.py`, `reference/requirements-report.md`.
- `.github/workflows/ci.yml`, `justfile`.
- Tests: `tests/test_okfreq_html_report.py`, new `tests/test_docs_okfreq_report.py`, `tests/test_project_contract.py`.

## Impacts

Reports written by okfreq look different (white). The documentation gains a Reference entry. A merge into `main` updates the public site.

## Test plan

- [ ] New or changed tests. **UNVERIFIED:** that they fail on the previous code; they were not run against it.
- [x] Local gates at `65dd0e3`: `just preflight`: pass
- [ ] Evidence: after at `65dd0e3` only, no before capture. **UNVERIFIED:** the look before the change. No screenshot: the checks ran in a headless browser (light and dark, 1280, 1100 and 390 px) and the pictures are not attached.
- [x] Review: approved at `65dd0e3`
- [x] Verified at `65dd0e3`
- [x] CI green at `65dd0e3`: preflight (3.12, 3.13) and cross-platform (macOS, Windows) pass; the Pages job is skipped on a pull request

</details>
