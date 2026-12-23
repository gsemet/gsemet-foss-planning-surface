## Summary

The home page of the published requirements site explains how a requirement is tied to its code and its test with "A real example". That example was the radio choice list, a syntax Studio adds to Markdown, with coloured and numbered excerpts. When the page started to be written by okfreq (the requirements tool), the example became the first requirement it could show and its excerpts plain code blocks. okf-schema 0.21.0 lets a project name its example and colours the excerpts, so this brings it back.

## Deliverables

The example card on the requirements home shows the radio choice list again. Its code and test excerpts have coloured code, the line numbers of the file and a highlighted marker line.

```mermaid
flowchart LR
  config["requirements/config.yml<br>report_example"] --> okfreq["okfreq 0.21.0<br>writes the home page"]
  theme["site theme<br>marker line background"] --> page["Requirements home<br>example card"]
  okfreq --> page
```

## Changes

- `okf-schema` moves from 0.20.0 to 0.21.0 (`pyproject.toml`, `uv.lock`; no other package changes version, Pygments was already locked).
- `requirements/config.yml` names the radio choice list requirement as `report_example`.
- The site theme gives the marker line the site's code background.
- The marker comment in `src/core/render/attributeShift.ts` moves below the doc comment, so that the excerpt shows the function.
- The requirement of the requirements home (and its log entry) and `CONTRIBUTING.md` follow.
- Tests: the test on the generated pages now checks numbered and coloured excerpts in place of plain ones, a new browser test checks how they look, and the test of the site colour settings counts the one new setting.

## Impacts

Readers of the requirements site see the radio list example. The extension does not change. The code excerpt is taken from the first file, in alphabetical order, that holds the marker: okfreq has no setting to choose the file.

Example card before (at `ea6babe`):

![Example card before](https://github.com/user-attachments/assets/98b96394-6d4a-4cbc-a2ff-a037e7bb72b9)

After (at `ee56682`, carried from `cad6f73`):

![Example card after](https://github.com/user-attachments/assets/28722e30-95a0-4fb0-b5f8-2a99161c70d9)

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous page.

Grade: 1

## Autonomous decisions

- The highlighted marker line takes the site's code background in place of okfreq's grey, to match the rest of the site.
- The test of the site colour settings now expects one more setting, the marker line background; it still refuses any hand-written value.
- The test of the generated home required plain code blocks, which was the limit this change removes, so its intent changes to numbered and coloured excerpts.

## Known gaps

- The requirement of the requirements home does not name the test that checks the marker line's background colour: that check lives in the test of the site colour settings, tagged with another requirement.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: no user-facing change in the extension
- [x] Local gates at `ee56682`, on Windows: `just requirements-lint`, `just requirements-ids-check` and `just check-no-merge-commits` passed. The static, requirements-site and security gates (`just ci-static`, `just ci-viewer-graph`, `just ci-security`) passed before the branch was rebased on `main`; CI runs them on this head, where `just check` was not rerun locally before the push
- [x] Review: approved at `ee56682`
- [x] Evidence: before at `ea6babe`, after at `ee56682` (carried from `cad6f73`)
- [x] Verified at `ee56682`
- [x] CI green at `ee56682`

🤖 Generated with [Claude Code](https://claude.com/claude-code)
