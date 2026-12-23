## Description

The home page of the okfreq HTML report shows one requirement as "A real example". Until now okfreq picked it and showed the code and test excerpts as plain text.

- A project can name that requirement with `report_example` in `requirements/config.yml`.
- A name that cannot be used never blocks the report: okfreq prints one warning on stderr, with the reason, and shows the requirement it would have picked.
- The two excerpts are syntax-coloured, carry the file's line numbers and highlight the marker line. An embedding site sets the colours with `--okfreq-code-*` variables.

```yaml
report_example: SwRS-MYPROJECT-CORE-012
```

```text
okfreq: report_example SwRS-MYPROJECT-CORE-012 cannot be shown: it has no test marker. The report shows SwRS-MYPROJECT-CORE-003 instead.
```

This pull request also releases **0.21.0**: merging it publishes the release. In CI, the macOS run is now allowed to fail and no release waits for it; Linux and Windows stay blocking.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

## Screenshots

The example card on okfreq's own site, before (`24c205b`) and after (`0b9e655`):

![The example card before, plain excerpts](../evidence/01-site-before-24c205b.png)

![The example card after, numbered and coloured excerpts](../evidence/02-site-after-0b9e655.png)

A page embedding the report with its own `--okfreq-code-*` values (`0b9e655`):

![A host page with its own excerpt colours](../evidence/03-embedded-own-colours-0b9e655.png)

The Read the Docs view, light and dark (`0b9e655`):

![The Read the Docs view, light](../evidence/04-readthedocs-light-0b9e655.png)

![The Read the Docs view, dark](../evidence/05-readthedocs-dark-0b9e655.png)

## Blast radius

The change touches the HTML report's public styling surface and adds a required dependency. The report formats only gain names, so their format numbers do not move. A revert of the commits restores the previous behaviour.

Grade: 2

## Autonomous decisions

- Numbers use the text colour, line numbers the secondary text colour, and the marker bar `--okfreq-link`: the chosen mockup gave no value for them.
- An entry written as a YAML block scalar is stripped, so it names a usable ID; text of several lines is "not a requirement ID".
- A requirement that is not a SwRS, such as a use case, is reported as having no code marker rather than no scenario.
- Pygments is required at 2.20.0 or later, the version that fixes a ReDoS.

## Known gaps

- **UNVERIFIED:** nothing was run on macOS. No hosted runner acquired the macOS CI job at `0b9e655`, and the job no longer blocks a release.

<details>
<summary>Details</summary>

## Changes

- `okfreq/html_model.py`: the single automatic rule, the named entry and its reasons.
- `okfreq/html_report.py`: the warning, once per command.
- `okfreq/html_pages.py`: the numbered, coloured excerpts with okfreq's own `req-…` classes.
- `okfreq/html_assets/viewer.css` and `docs/source/_static/okfreq-report.css`: the `--okfreq-code-*` settings, light and dark.
- Documentation, the packaged `okfreq` skill references, requirement `SwRS-OKFSCHEMA-OKFREQ-016`, the example showcase and the changelog.

Unchanged on purpose: the one-page report (no example card), the generated requirement guidance for new projects (the entry is optional), and the checked-in example outputs.

## Human decisions

- Pygments does the colouring, as a required dependency.
- The setting is an entry of `requirements/config.yml`, not a command option; an unusable ID warns and falls back.
- Default colours are a few muted hues rather than greys, overridable, at 4.5:1 contrast.

## Impacts

okf-schema now installs Pygments. The home page's excerpts change look, including in embedding sites, which can recolour them with variables only.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `0b9e655`: `just preflight` passed
- [x] Evidence: before at `24c205b`, after at `0b9e655`
- [x] Review: approved at `a4698a9` (code), `a055544` (changelog)
- [x] Verified at `0b9e655`
- [ ] CI green at `0b9e655`: Linux (3.12, 3.13) and Windows passed; macOS did not run

</details>

## Internal references

CR-122, batch-03.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
