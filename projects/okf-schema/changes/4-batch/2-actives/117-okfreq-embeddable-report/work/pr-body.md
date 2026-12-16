## Description

`okfreq generate-report` gains `--html-chunks <dir>`: one HTML body per page of the report, without head, header and footer, plus a `manifest.json` that describes every page. A site such as Markdown OKF Studio can then show the report in its own frame. The stylesheet confinement, the customisation settings, the documentation and the skill are still to come in this change (see Known gaps).

## Type of Change

- [x] New feature
- [ ] Bug fix
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

## Deliverables

- `--html-chunks <dir>`, combinable with the other outputs, with the same target checks as `--html-site` and a refusal when both options name the same folder.
- Page bodies in one wrapper `<div class="okfreq-report area-N">`, built by the same code as the site's pages.
- `manifest.json` (format 1) with figures, scopes in both description forms, pages with breadcrumbs, the diagram source and every requirement; `manifest_schema()` describes it.
- `viewer.css` is confined to the wrapper, every colour is an `--okfreq-*` setting, and the site's frame styles move to a site-only `site.css`.
- `viewer.js` restores the History state, treats every control as optional and can leave the `/` key to the host.
- A checked-in list of the names of the contract, compared with the live output by a test.

## Checklist

- [x] I have added tests that prove my feature works
- [ ] I have run `just preflight` and all checks pass
- [ ] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- **UNVERIFIED:** the confined stylesheet and the replaceable colour settings are tested by rules on the files, not yet by a host page in a browser.
- The documentation, the skill reference, the requirements and the frozen example are not written yet.

## Related Issues

None.
