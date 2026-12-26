# CR-688: before and after

Before is the base `0a076aa77e3a522374d22c4dfd48b3b1a6be79e0` (detached worktree). After is the pushed head
`015252db67299e97123ea717984cd504b839b6ca`. The change is not visible on screen: the pictures show that the file
looks the same.

| Pair | Before | After | What it shows |
| --- | --- | --- | --- |
| Exported page (C6) | `c6-base.png` | `c6-head.png` | A local image, a formula, a Mermaid diagram, a chart with a gradient and a tab set look the same: 900 x 4885 both, no differing pixel. |
| In-page link (C7) | - | `c7-after-click.png` | In the head file, the heading "Labelled end" is at the top after the click on its in-page link. The base moves the same way (log). |
| Requests of an exported file (C1, C2) | `../red-base.log`: 4 requests | `../green-head.log`: 0 requests | Two `cursor` charts, a `url()` mark colour and its escaped form. |
| Planted reference (C4) | `../red-base.log`: 3 with the policy line removed by the test, 3 without | `../green-head.log`: 0 with the policy, 3 without | The policy blocks what is planted after the guard. |

To reproduce:

- Tests: in a detached worktree of the base, copy the head's `test/core/export/htmlExport.test.ts`,
  `test/page/htmlExportRemote.test.ts`, `test/shared/chartPage.ts` and `test/security/html-policy.test.ts`, compile,
  and run the three test files with `node --import ./scripts/register-myst-patches.mjs --test`. Run the same command
  at the head.
- Pictures: `../../scratch/verifier-c6.cjs` and `../../scratch/verifier-c7.cjs`, which use the real flow of
  `../../scratch/verifier-flow.cjs` (preview page, Export button, session controller) for both builds.
