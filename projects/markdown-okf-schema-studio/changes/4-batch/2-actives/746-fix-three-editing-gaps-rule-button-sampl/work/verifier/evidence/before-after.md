# CR-746 before and after

Before: base `fa2bc1ad7b5e923bad5e2a89faa6e22fef3cc4f5`, in a detached worktree (removed at the end).
After: head `112aa57ab34f50ba6ab80053124a9bb243a9e91c`.
Probe scripts and logs are in `..` (`work/verifier/`). The `b9c2687` and `5bf0c57` images are the earlier pass's: do not attach them.

## Images to attach (C10)

| File | Caption |
| --- | --- |
| `c10-before-fa2bc1a-rule-bar-light.png` | Before (fa2bc1a; after is 112aa57), light theme: round buttons above a horizontal rule |
| `c10-after-112aa57-rule-bar-light.png` | After (112aa57; before is fa2bc1a), light theme: the move and Delete block buttons are shorter in front of the rule |
| `c10-before-fa2bc1a-rule-bar-dark.png` | Before (fa2bc1a; after is 112aa57), dark theme: round buttons above a horizontal rule |
| `c10-after-112aa57-rule-bar-dark.png` | After (112aa57; before is fa2bc1a), dark theme: the move and Delete block buttons are shorter in front of the rule |
| `c10-crop-fa2bc1a-112aa57-bars.png` | The bars enlarged: fa2bc1a (left), 112aa57 (right); light theme (top), dark theme (bottom) |

Reproduce, from the checkout root: `node node_modules/typescript/bin/tsc -p .`, `node esbuild.mjs`,
`node --import ./scripts/register-myst-patches.mjs -r <work>/verifier/only-rule-bar.cjs out/test/visual/renderFixtures.js`,
then `.venv/Scripts/python.exe test/visual/capture.py --workers 1 --scenario block-editing/v60-delete-block-bar-rule-light-900 --scenario block-editing/v61-delete-block-bar-rule-dark-900`.
The images are the `--hover` steps. The crop: `node <work>/verifier/crop-bars.cjs . <work>/verifier/evidence`.
The base has no such scenarios: copy `test/visual/deleteBlockBarScenarios.ts`, `test/visual/scenarioIds.ts` and
`test/visual/fixtures/110-delete-block-bar-rule.md` of the head into it first. In a base worktree with no
`node_modules` of its own, `esbuild.mjs` needs the Excalidraw fonts copied there; its last step (embed page
assets) then fails, after the preview bundle the captures use is built.

## Click 10 px above a rule (real click, built page, Chromium, 14 px)

| Block above the rule | fa2bc1a, at the x of Delete block | 112aa57 |
| --- | --- | --- |
| Paragraph, list, code, heading, labelled rule (100 %) | `previewBlocksDelete` | `previewEditOpen` |
| Table, admonition, figure, card, paragraph (70, 100, 200 %) | not run per block | `previewEditOpen` |

Reproduce: `node --import ./scripts/register-myst-patches.mjs <work>/verifier/probe.cjs <root>` (base and head), and
`probe9.cjs <root> <zoom>` (head).

## Sample with the caret at `one t|wo` (Collapsible)

Before (b9c2687, earlier pass; the sample code is the same at fa2bc1a): `"one t\n\n<details>\n<summary>Summary</summary>\n\nContent\n\n</details>\n\nwo"`

After (112aa57): `"one two\n\n<details>\n<summary>Summary</summary>\n\nContent\n\n</details>"`

## Dead branch

No visible change: `openFigureEditor` loses an unreachable block.
