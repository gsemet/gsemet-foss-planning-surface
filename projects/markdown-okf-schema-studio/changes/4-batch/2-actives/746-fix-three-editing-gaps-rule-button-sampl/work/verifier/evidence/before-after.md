# CR-746 before and after

Before: base `b9c26872f3c5769c9713745421b7d707ed8181c9`, in a detached worktree (removed at the end).
After: head `5bf0c573e837b54b7538856766a397d5b301ac30`.
Probe scripts and logs are in `..` (`work/verifier/`). Each probe takes the root of a compiled checkout.

## Images (C10)

| File | Caption |
| --- | --- |
| `c10-before-b9c2687-rule-bar-light.png` | Before (b9c2687, after is 5bf0c57), light: round buttons above a horizontal rule |
| `c10-after-5bf0c57-rule-bar-light.png` | After (5bf0c57, before is b9c2687), light: the arrows and Delete block are shorter in front of the rule |
| `c10-before-b9c2687-rule-bar-dark.png` | Before (b9c2687, after is 5bf0c57), dark: round buttons above a horizontal rule |
| `c10-after-5bf0c57-rule-bar-dark.png` | After (5bf0c57, before is b9c2687), dark: the arrows and Delete block are shorter in front of the rule |
| `c10-crop-b9c2687-5bf0c57-bars.png` | The four bars enlarged: b9c2687 (left), 5bf0c57 (right); light (top), dark (bottom) |

Reproduce, from the checkout root: `node node_modules/typescript/bin/tsc -p .`, `node esbuild.mjs`,
`node --import ./scripts/register-myst-patches.mjs -r <work>/verifier/only-rule-bar.cjs out/test/visual/renderFixtures.js`,
then `.venv/Scripts/python.exe test/visual/capture.py --workers 1 --scenario block-editing/v60-delete-block-bar-rule-light-900 --scenario block-editing/v61-delete-block-bar-rule-dark-900`.
The base has no such scenarios: copy `test/visual/deleteBlockBarScenarios.ts`, `test/visual/scenarioIds.ts` and
`test/visual/fixtures/110-delete-block-bar-rule.md` of the head into it first.

## Click 10 px above a rule (real click, built page, Chromium, 14 px, 100 %)

| Block above the rule | b9c2687, at the x of Delete block | 5bf0c57 |
| --- | --- | --- |
| Paragraph, list, code, heading, labelled rule | `previewBlocksDelete` | `previewEditOpen` |
| Table, `{note}` admonition | `previewBlocksDelete` | `previewBlocksDelete` (still wrong) |
| Figure | not run | `previewBlocksDelete` (still wrong) |

At b9c2687 the table and the admonition were clicked in `probe-base.log` ("other rules", rules 3 and 4).

Reproduce: `node --import ./scripts/register-myst-patches.mjs <work>/verifier/probe.cjs <root>` (the "other rules"
body, rules 3 and 4), and `probe2.cjs`, `probe4.cjs` for the other blocks.

## Sample with the caret at `one t|wo` (Collapsible)

Before (b9c2687): `"one t\n\n<details>\n<summary>Summary</summary>\n\nContent\n\n</details>\n\nwo"`

After (5bf0c57): `"one two\n\n<details>\n<summary>Summary</summary>\n\nContent\n\n</details>"`

Reproduce: `probe.cjs` as above (all 17 sample actions: split before, whole after).

## `/` menu, query typed at `one |two`, on the built page

| Query and Enter | b9c2687 | 5bf0c57 |
| --- | --- | --- |
| `/mermaid` | `"one \n\n` mermaid fence `\n\ntwo"` | `"one two\n\n` mermaid fence `"` |
| `/collapsible` | `"one \n\n` details block `\n\ntwo"` | `"one two\n\n` details block `"` |

One native undo gives back the typed text (`one /mermaidtwo`) at both: one edit.
Reproduce: `probe7.cjs <root>` with the same `--import`.

## Dead branch

No visible change: `openFigureEditor` loses an unreachable block; the T32 tests pass unchanged at 5bf0c57.
