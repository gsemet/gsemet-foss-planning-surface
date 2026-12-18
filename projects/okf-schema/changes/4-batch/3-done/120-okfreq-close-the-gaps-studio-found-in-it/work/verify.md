# CR-120 verification

Result: VERIFIED
Head: 03d8cabc123ffdbcf8bf1305389d28f6205b75d6
PR: https://github.com/gsemet/okf-schema/pull/95 (draft, base `62e4757`, the CR-119 branch)
open: none
Wording: 2, below (PR description: Review box, stale UNVERIFIED line)

Every claim below was judged at `03d8cab` (after) and, where the specification says "as at the baseline", against `62e4757` (before). Evidence: `work/verifier/`, `work/verifier/evidence/before-after.md`. All paths are relative to the work folder. Tests, lint and types were not re-run: the gate log is cited.

## 1. Gate (spec item 1, 11)
Judged at `03d8cab`. Log `gates/20261218-012413.log`: first line `gate CR-120 ... head 03d8cabc123ffdbcf8bf1305389d28f6205b75d6`, command `just preflight` (style, lint, `okfreq lint requirements --check --check-links`, `update-coverage --check`, release notes, changelog, ty, mypy, pytest), `2237 passed, 16 skipped`, Sphinx `build succeeded`, last line `result: pass at 03d8cabc123ffdbcf8bf1305389d28f6205b75d6`. CI: no check listed for the PR (`ci.yml` runs only on PRs to main); the gate is the proof. PASS.

## 2. Manifest figures (item 2)
Judged at `03d8cab`. Built a disposable bundle (3 scopes, an exemption, two known issues, paths S1 to S4 with options, two retired requirements) with `scratch/v120/../run.sh head generate-report --html-chunks`; read the shipped `manifest.json`.
- `format_version` 1, `links: "index"`, 0 errors against `manifest_schema()`.
- Overall figures equal the home page's "The figures": 25% (1 of 4) implemented, tested, fully traceable; 1 exemption; paths 0/4 tested, 1/4 accepted; StRS covered 0/2; scenarios 2/8; retired: StRS deprecated 1, SwRS superseded 1.
- Per scope (`scopes[].figures`): alpha 33.33 implemented and fully traceable; gamma (no target) null percentages; the scope counts add up to the overall ones; `known_issues` 2 = sum of the lists.
- Percentages: two decimals in the manifest, one decimal on the pages.
PASS.

## 3. Per-requirement keys (item 3)
Judged at `03d8cab`, same output. `file` is project-relative with `/`; `implemented_in_files` (`src/m.py`) and `tested_in_files` (`tests/test_extra.py`, `tests/test_m.py`) equal the lists on the page; `known_issues` equals the page's "Known limits (2)"; lists are empty elsewhere, for retired requirements and for use cases. PASS.

## 4. Retired requirement note (item 4)
Judged at `03d8cab` against `62e4757`. With a GitHub origin the note is `<a class="src" href="https://github.com/example/demo/blob/<commit>/.agents/requirements/tiers/swrs/SwRS-beta-001.md">`; with no remote it is `<span class="src">` with the path and no href. Before: the note said only "Markdown file". The single page has no retired notes (same as before). PASS.

## 5. Classes and stylesheet (item 5)
Judged at `03d8cab`. Bodies carry `<p class="hint paths-hint">` under Paths and `<code class="scope-id">` in scope eyebrows. Shipped `viewer.css`: `:where(.okfreq-report path)`, `.metro .opt .pill{stroke-dasharray:4 3}`, `.metro .tr, .metro .tr *{text-decoration:none}`, `--okfreq-count` used by `h2 small`, no `outline:0` on the search input. The generated pill `<rect>` has no `stroke-dasharray` attribute (0 of 3; before 2 of 3). PASS.

## 6. Map rounding (item 6)
Judged at `03d8cab` against `62e4757`. Sample map: 70 numbers ending in `.0` before, 0 after. `--okfreq-map-width` for 890 x 0.85 = 756.5: 756 before, 757 after. A dot at cx 220.5: `220` before, `221` after. Helper doctests (`half_up(200.5)` 201, `0.5` 1) are in the gate's pytest. PASS.

## 7. Search texts, focus ring, hostile host rule (item 7)
Judged at `03d8cab` against `62e4757`; headless Chrome 158 over CDP, pages served from `127.0.0.1` (server stopped afterwards, port closed). Output: `verifier/evidence/browser-head.json`, `browser-base.json`, `underline-head.json`, `underline-base.json`.
- Search, defaults: "Type a word, an ID or the end of one (such as 12), or a file name." and "Nothing matches “zzqx”.". With `data-okfreq-hint` and `data-okfreq-nothing` set: "Tapez un mot, un identifiant ou la fin de l'un (comme 12), ou un nom de fichier." and "Rien ne correspond à « zzqx ».". Hostile query `<b>x</b> & "q"` is escaped. Empty or missing attribute gives the default. Before: the attributes are ignored.
- Focus: Tab onto `#q` gives a solid 2px outline `rgb(51,51,51)` (`--okfreq-focus` #333333); with the host value `#d62828`, `rgb(214,40,40)`. Before: `outline-style: none`.
- Host rule `path,circle,rect{stroke-dasharray:none;stroke-width:1px;stroke-linecap:butt;stroke:red;fill:blue;opacity:.2}`: the option pill keeps dash `4px, 3px`, width 1.6px, stroke rgb(140,140,140), fill rgb(250,250,250), opacity 1; `.ln` keeps width 7px, round caps, stroke rgb(85,85,85); state circles keep width 5px. Before: dash became `none`.
- Underline: `a.tr` is `underline` before and `none` after; `.stop`, `.arow` and plain links keep `underline` on scope and home pages, before and after.
- Looks (each image opened once; none shows a username or home folder; page regions only): `head/search-focus-ring-default.png` pass; `head/search-focus-ring-host-colour.png` pass; `head/search-custom-nothing.png` pass; `head/map-after-host-rule.png` pass; `base/search-focus-ring-default.png` pass; `base/map-after-host-rule.png` pass.
PASS.

## 8. `--folder-links` and unchanged output (item 8)
Judged at `03d8cab` against `62e4757`.
- With the flag: 29 body links, none ends in `index.html`, none unresolved; all 15 `search-index.js` hrefs end in a folder; manifest `links: "folder"`, `pages[].body` unchanged. Folder bodies equal the default bodies with `index.html` stripped; other files equal. Without it: `links: "index"`.
- Default output at head against base: same file set; `search-index.js` and home `index.html` byte-equal; every href equal in every body. Body differences are only the intended ones (scope-id, retired file path, paths-hint, map numbers). `manifest.json`, `viewer.css`, `viewer.js` differ by design.
- `--html-site` with `--html-chunks --folder-links`: site byte-equal (time normalised) to the one without the flag, page links still `index.html`. Single page equal.
- `--folder-links` without `--html-chunks` (alone, with site, single, json): exit 1, `Error: --folder-links needs --html-chunks: it sets the links of the chunks.`; output folder empty. Names both options.
PASS.

## 9. Format 2 refused (item 9)
Judged at `03d8cab`. The "page to copy" block taken from `docs/source/reference/okfreq-report-formats.md` and from `skills/okfreq/references/embedding.md`, run on chunks with `format_version` 2: both exit 1 with `okfreq report manifest: format 2 is not supported by this site (supported: 1).`, no `public/` written. On format 1 the same block builds pages. PASS.

## 10. Requirements (item 10)
Judged at `03d8cab`. `okfreq validate requirements --project-root .`: `40 requirements, 0 errors, 0 warnings` (run by me). `okfreq lint requirements --check --check-links` passed in the gate. SwRS-OKFSCHEMA-OKFREQ-016 (S4, new S14), -018 (S2, new S6), -019 (S1, S2, S4, S5) name the new behaviour and link the new tests; `requirements/tiers/log.md` has the 2026-12-18 entry; `requirements/config.yml` adds the two test files. PASS.

## 11. Docs (item 11)
Judged at `03d8cab`. Docs build passed in the gate (`build succeeded`). New keys, classes, hooks and `folder-links` are in the reference page, the CLI reference and `skills/okfreq/references/embedding.md`. Minor: `paths-hint` and `scope-id` are not named in the how-to (they are in the reference and the skill); not a fault. PASS.

## CHANGELOG
`CHANGELOG.md`, Unreleased, Feat: `- **okfreq**: more manifest figures, folder links, search texts`. Matches the Feat commit subject and the delivery. PASS.

## PR description (as posted, `gh pr view 95`)
Byte-identical to `pr-body.md`. Renders (sections, checklist); title `feat(okfreq): more manifest figures, folder links, search texts`; every claimed change is in the diff and none delivered is missing; the `manifest_schema()` required-keys decision matches the code; blast radius grade 2 matches (additions only, rounding, two decimals). "Checked in a browser by hand only" is now backed by section 7. The gate claim "(at 03d8cab)" is backed by section 1. No project rule asks for a screenshot and the description names none, so none is missing; the look result of my own images is in section 7. No `issue:` line is required. No fault that refuses the PR.

Wording: PR description, Checklist: "- [ ] Reviewed" -> "- [x] Reviewed" (the Driver's note `r2 approved; delta since review is the CHANGELOG line only` is recorded in `$CHANTIER log CR-120`)
Wording: PR description, Known gaps: "- **UNVERIFIED:** the whole description is waiting for the independent check at the pushed head." -> "" (this pass checked it at `03d8cab`; remove the line)

## Left running
Nothing of mine: the HTTP server (port 18417) was stopped and the port is closed; each Chrome process was killed by its script. Port 8765 is held by another process (not mine, untouched).
