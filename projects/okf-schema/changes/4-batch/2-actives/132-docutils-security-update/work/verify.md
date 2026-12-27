# CR-132 verification (full pass)

Result: VERIFIED. C1 to C7 pass. **The pages look the same before and after, on Python 3.12 and 3.13.**
Head: b4d4682c15c6b96b2e1276d31b1a1b7592b4367b
open: C8 UNVERIFIED (only provable after the merge), heading "C8"
Base: 6d01bc2b8d37083a4e4d39cdec66dce023d687cd. PR: https://github.com/gsemet/okf-schema/pull/116
Before and after: `verifier/evidence/before-after.md`. Wording: 4 lines, at the end.

## Claims

`<r>` is my clone (`work/scratch/r`, removed at the end), `<v>` is `work/verifier`, `<py>` is 3.12 or 3.13.
`gh pr view 116 --json headRefOid,baseRefOid` gives the head and base above; the CR worktree's
`git log -1` gives the same head.

### C1

C1 PASS at b4d4682. `python <v>/lockcheck.py` reads both `uv.lock` files with `git show`:

```
C1 docutils in head lock: ['0.23.2']
docutils in base lock: ['0.22.4']
```

### C2

C2 PASS at b4d4682. Same script:

```
C2 only in base: docutils 0.22.4, markdown-it-py 4.2.0, mdit-py-plugins 0.6.1, myst-parser 5.1.0, sphinx 9.1.0
C2 only in head: docutils 0.23.2, markdown-it-py 4.4.0, mdit-py-plugins 0.8.0, myst-parser 5.2.1, sphinx 9.1.1, sphinx 9.2.0
head sphinx 9.1.1 ["python_full_version < '3.13'"]    (9.2.0: 3.13 and later)
lock manifest head: overrides docutils >=0.23.1
```

`uv lock --check --python 3.12 --directory <r>` at the head: `Resolved 78 packages in 9ms`, exit 0,
no other line. `uv.toml` is absent at the head, and no line of the four build logs
(`<v>/build-*.log`, which hold every uv command's output) names it or prints a warning.

### C3

C3 PASS at b4d4682. Same script: `[project]` `dependencies`, `optional-dependencies` and
`requires-python` identical, `dependency-groups` identical. The `okf-schema` lock entry keeps
`['click', 'jsonschema', 'pygments', 'pyjson5', 'ruamel-yaml']`, with identical
`optional-dependencies` and `metadata`; only its dev dependencies differ (two Sphinx entries). The
closure of its runtime and extra dependencies holds no docutils. The only `pyproject.toml` change is
the added `[tool.uv]` override and index.

### C4

C4 PASS at b4d4682. `python <v>/build.py head <py>`: in my own clone, `docs/_build` is deleted first,
then `uv sync --locked --python <py> --all-groups --all-extras`, then `just docs`. Both exit 0 with
`build succeeded.` and no warning. The recipe still runs `sphinx-build -W -b html` (justfile line 92).
The same was done for the base.

| Python | rev | docutils | Sphinx | myst-parser | markdown-it-py | mdit-py-plugins |
|---|---|---|---|---|---|---|
| 3.12.10 | head | **0.23.2** | **9.1.1** | 5.2.1 | 4.4.0 | 0.8.0 |
| 3.13.18 | head | **0.23.2** | **9.2.0** | 5.2.1 | 4.4.0 | 0.8.0 |
| 3.12.10 | base | 0.22.4 | 9.1.0 | 5.1.0 | 4.2.0 | 0.6.1 |
| 3.13.18 | base | 0.22.4 | 9.1.0 | 5.1.0 | 4.2.0 | 0.6.1 |

These are the versions imported in each environment. Furo is 2025.12.19 in all four.

### C5

C5 PASS at b4d4682, on 3.12 and 3.13. Base and head were built on the same system, at the same path,
and served over `http://localhost`.

**Do the pages look the same? Yes.** `shots.py <py>` (Chromium, 1280x900, full page), on the seven
listed pages, the last two also dark (9 cases per Python; log `<v>/shots-py<py>.log`):

- 7 cases are pixel-identical on the full page: `index`, `reference/api`, `reference/cli`,
  `tutorials/okfreq-traceability`, `explanation/okfreq-coverage-boundaries`, and the requirement page
  light and dark.
- `requirements-report/index.html`, light and dark, differs only in a box of at most 77x11 pixels:
  the report's generation time (opened in the `-diff` images).
- All 9 cases: no element moved or resized, same images and alt texts, Mermaid drawn (1/1), same dark
  background, no page error or failed request.

Every HTML difference. `compare.py <py>`: 251 files on each side, none on one side only; CSS, JS and
assets are byte-identical; besides HTML only `.doctrees` and `searchindex.js` differ; all 97 pages
differ. `dom.py <py>` compares the 97 pages as documents. The list is complete:

1. All pages: the generator comment, `Sphinx 9.1.0` to `9.2.0` (3.13) or `9.1.1` (3.12). Tool version.
2. `requirements-report/index.html`: `Report generated <time>`. Build time.
3. `changelog.html`: an empty `Unreleased` heading and its table of contents entry (the only added
   id and links; `searchindex.js` gains that title, and no search anchor leads elsewhere). **Not from
   the upgrade**: `cz changelog` reads git, tag v0.22.0 is on the base and the head is one commit
   after it. The same command with the same tools gives 0 `## Unreleased` on the base, 1 on the head.
4. 88 `<a href>` on 11 pages name a label anchor instead of a title anchor (myst-parser 5.2.1 gives
   the label to the section, the old id moves to a `<span>`): reference/index 21, okfreq-configuration
   14, okfreq-report-formats 13, okfreq-frontmatter 12, okfreq-cli 8, tutorials/okfkb-workflow 6,
   reference/cli 4, okf-schema-vs-spec 4, explanation/okfreq-acceptance-paths 4,
   reference/requirements-report 1, how-to/okfreq-embed-report 1. Each keeps its page and query.
5. `reference/cli.html`: one `<hr class="docutils">` moves from inside two nested sections to just
   after them. **No layout change**: the full page is pixel-identical and none of its 2286 elements
   moved (`cli-hr-crop` images).

Links reach the same target, checked two ways:

```
dom.py:    changed hrefs: 88 on 11 pages
           changed hrefs whose target heading is not the same, or missing: 0
           base ids lost in head: []      base/head dead local links: 0 / 0
anchors.py (3.13): old ids checked: 2893
           explained by the added heading: 74 (changelog, one place lower)
           other old ids leading elsewhere: 0
shots.py:  distinct changed link targets followed: 35
           new anchor lands elsewhere than the old link did: 0
           old anchor on head lands elsewhere: 0
```

So the `href` strings changed while where each link leads did not; I read the specification's "links
are the same" that way, and the difference is listed here. Apart from items 2 and 3, the visible text
of all 97 pages is identical; the 8 images and their alt texts are identical on every page.

The look: each of the 28 images in `<v>/evidence/` was opened. None shows the login name or the home
folder; the only home-like path is the documentation's made-up `/Users/me/kb`.

### C6

C6 PASS at b4d4682. `work/gates/20261227-194803.log`, first line
`gate CR-132 branch ... head b4d4682c15c6b96b2e1276d31b1a1b7592b4367b`: `just preflight` on Python
3.12.10, `3011 passed, 19 skipped`, Sphinx 9.1.1 `build succeeded.`, last line
`result: pass at b4d4682...`. `$CHANTIER handoff CR-132` marks `[x] long gate passed` at that SHA. CI
`preflight (3.12)` passes at the same head. Not rerun.

### C7

C7 PASS at b4d4682. `gh pr checks 116 --repo gsemet/okf-schema` (run 52158560197):

```
preflight (3.12)                pass  29m32s
preflight (3.13)                pass  18m37s
cross-platform (windows-latest) pass  16m32s
macos                           fail  15m0s     (allowed to fail, not waited for)
publish-requirements-site, tag-release: skipping
```

### C8

C8 UNVERIFIED. It can only be checked after the merge: GitHub computes the alerts on the default
branch. After it: `gh api "repos/gsemet/okf-schema/dependabot/alerts?state=open" --jq '.[].number'`
must list neither 11 nor 12. As the specification says, this does not hold the hand-back.

## Wording for `work/pr-body.md`

Wording: Description: "myst-parser 5.2.1 uses explicit labels as section anchors, so some in-page links point to new anchors. The previous anchors still exist." -> "myst-parser 5.2.1 uses explicit labels as section anchors, so 88 links on 11 pages, within a page and between pages, now name new anchors. They lead to the same headings, and the previous anchors still work. In the CLI reference, one horizontal rule also moves in the HTML, with no visible change."
Wording: Deliverables: "UNVERIFIED: the pages look the same before and after." -> "The pages look the same before and after, on Python 3.12 and 3.13: the seven compared pages, two of them also in the dark theme, are pixel-identical except for the report's generation time."
Wording: Test plan: "- [ ] Pages compared before and after on both Python versions" -> "- [x] Pages compared before and after on both Python versions (at b4d4682)"
Wording: Test plan: "- [ ] CI green on Ubuntu and Windows" -> "- [x] CI green on Ubuntu and Windows (at b4d4682)"
