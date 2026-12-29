# CR-715: before and after

Before: base `191779a85b526efd5d05863be699ba92ea5da4e8` (detached worktree). After: head `992655bb7a71e504e7cb918c378375fed528d9ac` (throwaway copy of the head).

## Reproduce

`bash ../remove_marker.sh <copy> <file> "<marker>" <log>` removes the only occurrence of one marker, runs `just requirements-update`
then `just requirements-lint`, and restores the copy. Each copy had a `.env` with `UV_PROJECT_ENVIRONMENT=<the worktree>/.venv` and
`STUDIO_NPM=true`: the last recipe line, `npm run check:diagrams`, is replaced by `true` (CI runs it in `static`).

## Pairs

| Marker removed | Before (lint passes) | After (lint fails, naming file, ID, scenario) |
| --- | --- | --- |
| `@tests_req StRS-MDOKFSTUDIO-EDIT-003#S1`, `test/walks/editing.test.ts` | `before-walk-marker-removed.txt` | `c4-1-walk-marker-removed.txt` |
| `@accepts_req StRS-MDOKFSTUDIO-TABLE-003#S1`, `test/integration/realInput/editorWidgets.ts` | `before-acceptance-marker-removed.txt` | `c4-2-acceptance-marker-removed.txt` |
| `@tests_req SwRS-MDOKFSTUDIO-EDIT-008#S5`, `test/page/blockEditorInChromium.test.ts` | `before-scenario-marker-removed.txt` | `c4-3-scenario-marker-removed.txt` |

## Site

The two images of the pull request (the same bytes as `../../../evidence/c7-waived-use-case-page.png` and `c10-home-figures.png`)
show the after. Home: the before and after pair is the figures table of the pull request, checked by `c10-covered.txt` (base
104/108 covered, head 108/108), which is what C10 asks. Waived page: the pull request states the former state in words (the waiver
is also drawn under "Tested by"); no shipped use case is waived.
