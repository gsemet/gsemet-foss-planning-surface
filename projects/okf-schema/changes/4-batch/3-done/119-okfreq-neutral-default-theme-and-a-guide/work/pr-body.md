## Description

The okfreq report's default look no longer has a warm tint, and a new how-to guide teaches how to embed the report chunks in another site.

- Text is black. Links and the focus setting are `#333333`. Path 1 of the map is a dark grey (`#555555`) and the apart colour a neutral grey (`#737373`), in the stylesheet, the `--html-site` frame, the one-page report, the diagram theme and the Read the Docs view (dark greys `#c4c4c4` and `#a6a6a6`). The `--okfreq-*` names do not change; a host that relied on the warm defaults sets them as variables.
- The focus ring now reads `--okfreq-focus` instead of the scope colour, so a host's focus setting applies. The site frame's header, footer and History rings are `#333333` too.
- New guide `docs/source/how-to/okfreq-embed-report.md`, cross-linked from the reference pages, the tutorial and the README. The okfreq skill's `references/embedding.md` covers the same tasks without the documentation site.
- Surfaces not changed: the scaffold guidance in `src/okf_schema/data/` holds no report colour; the checked-in examples hold no warm value, so regenerating them changes no content (the embeddable example test passes); packaging needs no change because `references/embedding.md` is already shipped and routed from `SKILL.md`.
- No screenshot attached: the forge's command line cannot upload images. At 62e4757, keyboard focus is `#333` on the report body, header, History control and footer (it was the scope colour before), and the Read the Docs light and dark views follow Furo.
- Requirements 016, 017 and 019 state the new defaults and the guide; tests check the colours, their contrast, the focus rules and that the documented values equal the shipped stylesheet.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass: at 62e4757 locally, and CI (preflight 3.12 and 3.13, macOS and Windows) passes at that head
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings: the docs build with warnings as errors at 62e4757

## Known gaps

- The changelog lists the look and focus change in one generated line; the guide has no line of its own because the changelog is generated from commit subjects.