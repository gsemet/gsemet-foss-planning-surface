## Description

`okfreq generate-report --html-chunks <dir>` writes one HTML body per page of the requirements report, without head, header and footer, plus a `manifest.json` that describes every page, scope and requirement. A site such as Markdown OKF Studio can place the report in its own frame and restyle it, without keeping its own copy of the map, the views and the script.

A format number (`format_version` of the manifest, 1 to start) tells a host when something it uses has gone: an addition keeps it, a removal or a rename raises it. Projects that do not use the new option get the same reports as before.

## Type of Change

- [x] New feature
- [ ] Bug fix
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Deliverables

- `--html-chunks <dir>`: combinable with the other outputs, with the target checks of `--html-site` under its own name, and a refusal when both options name the same folder. `manifest.json` is written last.
- Bodies in one wrapper `<div class="okfreq-report area-N">`, built by the code that builds the site's pages. The Play button is hidden in the HTML and shown by the script.
- `manifest.json` with figures, scopes (both forms of the description), pages with breadcrumbs, the diagram source, and every requirement, retired ones included. `manifest_schema()` describes it.
- `viewer.css` is confined to the wrapper, every colour and font is a replaceable `--okfreq-*` setting (scope colours included), and a host rule that names a class wins in either load order, without `!important`. Two rules keep `!important`: retired entries while History is off, and the closed search box.
- The frame of `--html-site` moves to a site-only `site.css`; its pages keep their look.
- `viewer.js` restores the History state itself, treats every control as optional, and leaves the `/` key to the host with `data-okfreq-slash="off"`.
- The JSON report schema now describes a requirement's `title`, `description` and lifecycle and the scopes in `scan`; its format number stays 3.
- A reference page, `docs/source/reference/okfreq-report-formats.md`, and the skill reference `skills/okfreq/references/embedding.md` explain the formats and the customisation, so an agent in another project can finish a host alone.
- The example gains a retired behaviour, a diagram, and the checked-in `requirements-manifest.json` and its schema. Its JSON and Markdown reports now read 2 of 3 behaviours covered because they count the retired one.

## Checklist

- [x] I have run `just preflight` and all checks pass (see the test plan)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- A host rule on a bare SVG shape (`path`, `circle`, `rect`) can still change the paint of the map, because those shapes keep per-instance paint attributes. The documentation says so.
- The message shown when the manifest format number is 2 was not checked.
- Studio's own trial on the merged code is separate work, before 0.20.0 is released.

<details>
<summary>Test plan</summary>

- [x] Local gate at 7074ac8: `just preflight` green (run with `PYTHONUTF8=1` on Windows).
- [x] Review: approved at 707654a, committed as d89eb08.
- [x] Verified at 7074ac8: browser checks (Play, search, `/`, History, narrow screen, host rules in both load orders, `--html-site` pages against the base) and a host built by an agent from the installed skill. Not checked: `a:visited` computed style (Chromium masks it).
- [x] CI green at 7074ac8: preflight 3.12 and 3.13, windows, macos.

</details>
