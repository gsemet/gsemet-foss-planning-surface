# Update the dependencies Dependabot cannot update by itself

## Goal

Bring lodash-es, minimatch (root and `.github/release-tools`), katex, mcp, docutils, wcmatch and pillow to a current version. Dependabot's own runs fail on them because a parent package pins an older version, so this change uses overrides, and the project's checks show that nothing breaks. A package with no newer version, or no safe route to it, keeps its version and the reason is written down.

One pull request, type `build`, in the running batch batch-16.

The planning surface and the pull request are public: the pull request, its commits, the code comments and the changelog name the package bumps only, with the parent that held each one back. They give no other reason for the update.

## Target versions

Versions read on 2027-01-01 at `main` e1b587186. If a newer patch of the same line is out when the change is coded, take it and say so in the pull request.

| Package | Where | Locked now | Target | What holds it back | Route |
| --- | --- | --- | --- | --- | --- |
| katex | `package.json`, direct, ships | 0.19.4 | 0.19.8 | nothing | range `^0.19.8` |
| katex | root lock, under `@excalidraw/mermaid-to-excalidraw` | 0.16.47 | 0.19.8, one copy | its mermaid 11.17.2 asks for `^0.16.47`; `@excalidraw/excalidraw` 0.18.1 is the newest release | override |
| lodash-es | root lock, under `langium` | 4.17.21 | 4.18.1, one copy | chevrotain 11.0.3 pins 4.17.21, same Excalidraw chain | override |
| minimatch | root lock | 10.2.6 | 11.0.33 | `@stryker-mutator/core` 10.3.0 asks for `~10.2.4`, `@vscode/vsce` 4.1.1 for `^10.2.6`; both are the newest stable releases | override |
| minimatch | `.github/release-tools` lock | 10.2.6 | 11.0.33 | `@vscode/vsce` 4.1.1 | override |
| docutils | `uv.lock`, group `docs` | 0.22.4 | 0.23.2 | sphinx 9.1.1, the newest for Python 3.12, asks for `<0.23`; sphinx 9.2.0 (Python 3.13 and later) and myst-parser 5.2.1 accept `<0.24` | override |
| wcmatch | `uv.lock`, group `security` | 8.5.2 | 13.0.2 | semgrep 1.190.0, the newest release, asks for `~=8.3` | override |
| mcp | `uv.lock`, group `security` | 1.29.0 | 1.30.0 | semgrep 1.190.0 pins `==1.29.0` | override |
| mcp | `uv.lock`, group `plugin-scanner` | 1.30.0 | 1.30.0 | already the newest 1.x | none |
| pillow | `uv.lock`, group `docs` | 13.0.0 | unchanged | 13.0.0 is the newest release on PyPI | none |

mcp 2.x (2.4.1) has no safe route: semgrep imports `mcp.server.fastmcp` as soon as its command starts, a module mcp 2.4.1 does not have, and `hol-guard` 3.63.0 (the package behind plugin-scanner) asks for `mcp<2`.

## What changes

### Root npm packages: `package.json`, `package-lock.json`

- `dependencies.katex` becomes `^0.19.8`.
- `overrides` gains:
  - `"katex": "$katex"`, at the top level: every copy follows the direct dependency;
  - `"lodash-es": "^4.18.1"`, inside the existing `@excalidraw/excalidraw` block, beside `nanoid`;
  - `"minimatch": "^11.0.33"`, at the top level.
- The lock is updated with `npm install --package-lock-only --ignore-scripts --registry https://registry.npmjs.org/` run through `fnm exec --` on the existing lock, never by hand and not with `just update`, which would move some 200 other packages.
- Expected lock difference, tried on a copy: katex, minimatch and brace-expansion (5.0.12 to 5.1.6) move, `@isaacs/nonrecursive-glob-match` 1.1.15 arrives (minimatch 11 needs it), and the nested katex, its commander 8.3.0 and the nested lodash-es go. Nothing else moves.
- A katex override written inside the `@excalidraw/excalidraw` block does not work on an existing lock: npm leaves the nested 0.16.47 in place and `npm ls katex` reports it as invalid. Use the top-level form above.
- The `//overrides` note is not extended; the reasons go in CONTRIBUTING.md (below).

### Publish tools: `.github/release-tools/package.json` and its lock

- `overrides` gains the same `"minimatch": "^11.0.33"`; the lock is updated with the same npm command and `--prefix .github/release-tools`.
- The `//overrides` note there gains one sentence: minimatch is copied from the root because `@vscode/vsce` asks for the 10 line.
- `@vscode/vsce` and `ovsx` keep their versions.

### Python tools: `pyproject.toml`, `uv.lock`

- `[tool.uv]` gains `override-dependencies = ["docutils>=0.23.2,<0.24", "mcp>=1.30.0,<2", "wcmatch>=13.0.2,<14"]`, with a comment that names, for each, the parent that asks for less and the reason of the upper bound: `<0.24` is what myst-parser and sphinx 9.2 accept, `<2` is the mcp 2 reason above, `<14` keeps an untried major out.
- The lock is updated with `uv lock --upgrade-package docutils --upgrade-package mcp --upgrade-package wcmatch`. Expected: these three move, bracex goes from 3.2.4 to 3.4, the two locked copies of mcp become one, nothing else moves. This also resolves the Python >= 3.14 on Windows split that Dependabot fails on.
- The groups `security` and `plugin-scanner` stay in conflict, and keep their two environments: semgrep asks for `jsonschema~=4.25.1`, hol-guard for `>=4.26.0`. The comment above the two groups, which names mcp and jsonschema, now names jsonschema only.

### Tests

- `test/build/test_release_split.py`, `test_the_publish_tools_have_exact_versions_and_a_lock_of_their_own_from_the_official_registry`: the list of root overrides the publish tools copy, `("@azure/msal-node", "qs")`, gains `"minimatch"`. The intent is the same: the publish tools carry exactly the root overrides that reach them.
- No other assertion changes. No test is skipped, removed or weakened, and no reference picture is replaced to hide a difference. When one of the packages cannot be updated without that, it is left at its version and reported with the failing test.

### Documents

- CONTRIBUTING.md, "Dependency overrides": its first paragraph and its list cover the new npm overrides (katex, lodash-es, minimatch), each with the parent that asks for less and when it can go: when that parent asks for the line itself.
- CONTRIBUTING.md, "Security scan environments": the sentence that gives the conflict between semgrep and plugin-scanner names jsonschema only. One sentence points to the uv overrides of `pyproject.toml`.
- `CHANGELOG.md`, `## Unreleased`: one line, `- chore: math is now rendered with KaTeX 0.19.8`, with the change request reference the pull request guideline asks for. The other packages do not ship: no line.
- The pull request body lists each bump, and says why pillow stays at 13.0.0 and mcp on the 1.x line.

No requirement changes: no product behaviour changes.

## Decisions of the owner

- No grill question was asked. The owner's words: "Fini les CR, les dependabot etc fini tout".
- Destination: the running batch batch-16.
- Behaviour follows what the shipped product already does; a point that needs a product decision is an open question.
- From the request: nothing merges to `main` before the v1.19.0 tag and its Release VSIX run are done. The Surface CoS does the merge.

## Out of scope

- vega and vega-interpreter, and the okf-schema pin: each has its own change request. All three touch a lock file, so whichever is rebased second runs its lock command again instead of merging the lock by hand.
- Any other package, a full lock refresh, a move of `.python-version` or `requires-python`, and a newer major of Excalidraw's Mermaid converter.
- `.github/dependabot.yml`.
- `scripts/audit-exceptions.json`: its records name versions the lock no longer holds. `just audit` prints such a record and passes, and CONTRIBUTING.md asks to remove it with the next change of that file, which this change does not touch.

## Evidence

- **C1**: `npm ls katex lodash-es minimatch` exits 0 at the root and shows only katex 0.19.8, lodash-es 4.18.1 and minimatch 11.0.33; `npm ls minimatch` in `.github/release-tools` exits 0 and shows only 11.0.33.
- **C2**: `uv lock --check` passes, and `uv.lock` holds one docutils (0.23.2), one mcp (1.30.0) and one wcmatch (13.0.2).
- **C3**: the three lock differences hold only the packages this specification lists; any other package that moved is named with its reason.
- **C4**: `just check` passes on the rebased head, with the release tests (`test_release_split.py`) in it.
- **C5**: `just sphinx-check` passes with docutils 0.23.2 under Python 3.12. Tried on a copy: 304 tests passed.
- **C6**: `just security-scan` passes, and semgrep gives the same findings on the same scanned files as with the base lock on the same commit. Tried on a copy of `main`: the same 15 results and the same 2,171 files. This is the check of wcmatch and mcp, whose ranges semgrep does not accept on paper.
- **C7**: the VSIX built at the head holds the same file names as the one built at the base commit (vsce chooses them with minimatch); any difference is listed and explained. The two are built from the same kind of checkout.
- **C8**: after `npm ci --ignore-scripts` in `.github/release-tools`, `npx --no-install vsce --version` and `npx --no-install ovsx --version` answer there. Only a real release proves the publication itself.
- **C9**: `just mutation-core "src/core/find/findMatches.ts"` runs to its report: Stryker selects that file and ends with a score. This is the check of minimatch 11 in Stryker, which no CI job runs.
- **C10**: KaTeX 0.19.8 is what the built extension carries (`out/reports/shipped/vsix.json`), and the unit, page and visual tests of maths pass in the pull request CI, which runs the visual jobs because `package.json` is in `scripts/visual-scope-paths.txt`. A changed picture of a formula is shown in the pull request, not silently accepted.
- **C11**: `just audit` passes.
- **C12**: the pull request CI is green at the head commit, and the heavy jobs (`gh workflow run ci.yml --ref <branch> -f heavy=true`) too, since a shipped package changes.
- **C13**: the pull request body, the commit messages, the comments and the changelog line name package bumps and parents only.

## Questions for the Site Manager

None blocks the work.

1. Should this change also empty `scripts/audit-exceptions.json`? It would change one assertion of `test/build/auditShipped.test.ts`, which expects at least one record in the file. Without an answer the file stays as it is.
