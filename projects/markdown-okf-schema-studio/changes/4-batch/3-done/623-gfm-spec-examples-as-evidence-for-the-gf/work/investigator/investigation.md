# CR-623 investigation

Checked at the worktree head `d6d48aae` (base contains CR-620 and CR-624).

## Real names (the spec's "planned" names, verified)

- Mapping: `requirements/id-mapping-2026-12.csv` and `.md` (columns `old_id,old_scenario,new_id,new_scenario,old_scope,new_scope,reason`). The `.md` has a "Scenarios of the split requirements" table; scenarios of non-split requirements are not listed, so they keep their number.
- New ids (old id numbers are now reused: GFM-001 is now CommonMark rendering, GFM-008 is code blocks):
  - old GFM-001 bare URLs -> `SwRS-MDOKFSTUDIO-GFM-013` (S1 prose/lists/tables with `www.` as https; S3 text left alone incl. e-mail; S4 only http/https/www; S5 link policy; S6 block editor; S7 linear time). Scenario numbers S1-S4 unchanged.
  - old GFM-008 -> `SwRS-MDOKFSTUDIO-GFM-014`: now only strikethrough (S1 `~~` strikes, S2 single tildes and code). Footnotes went to `GFM-019`, pipe-table alignment (old S5/S6) to `SwRS-MDOKFSTUDIO-GFM-020` (S1 aligned column, S2 unaligned columns).
  - old GFM-016 task lists -> `SwRS-MDOKFSTUDIO-GFM-016` (gfm part: S1 markers become checkboxes, S2 line/column, S3 gutter classes, S4 markers stay literal, S6 webview keeps inputs) and `SwRS-MDOKFSTUDIO-MDEXT-002` (markers outside items). Old S5 -> MDEXT-002 S4.
  - old GFM-031 raw HTML tables -> `SwRS-MDOKFSTUDIO-GFM-017` (S5 active content removed, S6 unknown tag unwrapped). Unchanged numbering.
  - New `GFM-001` (CommonMark rendering, S1-S6) exists: the spec example set stays out of CommonMark core.
- GFM conformance note: `requirements/guidelines/project.guidelines.md` line 216, section "## GFM conformance note". Its text already cites the new ids (013, 014 S2, 017) and says "presumed conformant" and "not a complete list until ... `gfm-spec-examples-as-evidence-for-the-gf`" (that slug must be dropped).
- Site scope map: `test/site/requirementsViewer/scopes.ts`, `SCOPES`, entry `gfm`, field `holds` (line 18): "...; the parser is presumed conformant, so only what the project adds or changes is specified." `scopes.test.ts` checks the list against `requirements/config.yml` and the "Scopes" table of project.guidelines.md, so the table's `gfm` "holds" sentence there must change in the same commit (grep "presumed" finds only these two places plus the note).
- Signatures: `blobUrl(model: Pick<ViewerModel,"sha">, file: string): string` in `test/site/requirementsViewer/urls.ts:40` (builds `${REPOSITORY_URL}/blob/${sha}/${file}`; `REPOSITORY_URL` in `test/site/siteLinks.ts`). `areaPage(model: ViewerModel, area: Area): PageSpec` in `pages.ts:33`; lead is `${area.description ? `<p class="lead">${e(area.description)}</p>` : ""}` and `area.description` comes from `holds`. Home row (`home.ts`) reuses the same text inside a link, so no link there.

## Files and smallest change

New: `test/core/render/gfm-spec-examples/examples.json`, `deviations.json`; `test/core/render/gfmSpecExamples.test.ts` (+ helper, e.g. `gfmSpecTree.ts`, reusing `dom.ts`); a site test in `test/site/requirementsViewer/` (e.g. `gfmEvidence.test.ts`).
Edit: `scopes.ts` and the Scopes table plus conformance note in `project.guidelines.md`; `areaPage` (add a link paragraph when `area.id === "gfm"`, or a generic optional `link` on the scope: smallest is a gfm-only line after the lead using `blobUrl`); Verification notes of the marked SwRS (013, 014, 016, 017, 020 as picked); `requirements/tiers/log.md`; run `just requirements-update`.
Nothing under `src/`.

Reading JSON: tsconfig does not import JSON; read with `fs.readFileSync(path.resolve(__dirname, "../../../../test/core/render/gfm-spec-examples/..."))` as `alertTitle.test.ts` does (copy its path logic; out/ layout is `out/test/core/render`). Sanitizer context: copy from `bareUrlAutolink.test.ts` (it imports `renderPreviewDocument`, `ResourcePolicy`, `createNodeFileSystem`, workspaceRoot `../../../../../..`); read it again before writing.

## Risks

- `@tests_req` scenario choice: the spec's rule forbids guessing. Mapping: tables -> GFM-020 S1/S2 (alignment) ; strikethrough 492 -> GFM-014 S1, 491 -> S2 (deviation: S2 says literal, so 491 is a deviation specified by S2); autolinks 629 -> GFM-013 S1/S4, www. -> S1 (https), e-mail 630 -> S3 (deviation), mailto/xmpp 633 -> S4; task lists -> GFM-016 S1 (checkbox) but the `<p>` wrapper has no requirement; tagfilter 657 -> GFM-017 S5 is about tables only: no marker. Table 198-205 beyond alignment have no scenario (GFM-020 covers alignment only): carry no marker unless the example is about alignment. Strikethrough 493 and the tagfilter: "no requirement".
- Marker checker (`just check-markers`) requires each `@tests_req` id#scenario to exist and the bench rule; markers sit right above the `test(` line.
- Old-id collision: never write `GFM-001/008/031` for the old meaning; GFM-001 now exists but is CommonMark.
- Sanitizer output: external href moved to `data-sphinx-preview-navigation`; `<main>` wrapper; `www.` gives https (deviation listed).
- Wording lint: `test/build/test_check_requirement_wording.py` constrains requirement texts (SHALL blocks); edit only Verification notes, not normative text.
- The conformance note's slug mention and the "presumed" sentence in `scopes.ts` are the only places the old wording lives; the site test must also assert the `holds` and the guideline Scopes table agree.
- `requirements-update` rewrites dated logs and nav files; run it last.
- Snapshot-dependent: spec table results were read at `d1e5b131`; re-render each picked example at this head before writing `deviations.json` (the recorded "structure the Studio renders" must be the real output).

## Questions only the user can answer

None blocking. The spec's three questions have recommended options; the plan follows them.

## Evidence plan

Kind: test and requirements evidence plus a small site change; no runtime behaviour change (nothing under `src/`).
- Spec evidence 1 to 3: command output of `fnm exec -- npm run test:unit` (pass), and three plus two undone local mutation runs (changed element, link target, checked state; one deviation entry removed; one matching example listed), each log captured in `<work>/scratch` or evidence/ and quoted in the PR. Example counts per section from `examples.json` (a one-line `node` count).
- Evidence 5: output of `just requirements-lint`, `just check-markers`, and `uv run --no-sync --group requirements okfreq trace` for the marked SwRS; `git diff --stat` showing no new SwRS file.
- Evidence 7: site unit test output, `just ci-viewer-graph` output, and one screenshot of the `gfm` area page (built site opened in Chromium, following the project's screenshot guideline in `.agents/guidelines`, no username or home path visible).
- Evidence 8: `git diff --name-only origin/main...` showing nothing under `src/`.
- Evidence 9: `just check` and `just preflight` logs (Windows: static and security stages only).
- Cannot be shown by tooling: reviewer comparison with the published spec (items 4 and 6), and CI-only real-VS Code jobs on Windows.
