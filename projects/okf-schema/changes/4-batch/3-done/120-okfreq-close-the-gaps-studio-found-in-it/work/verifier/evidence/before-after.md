# CR-120 before and after

Before: `62e4757` (head of the CR-119 branch, the base of PR 95), its `src/` taken with `git archive` into `work/scratch/v120/base/src` and run with `PYTHONPATH` set to it (a detached worktree failed: "Filename too long").
After: `03d8cabc123ffdbcf8bf1305389d28f6205b75d6` (pushed head, the worktree itself).

Both built from the same disposable bundle (`work/verifier/build_bundle.py`: scopes alpha, beta, gamma; an exemption; paths S1 to S4; a known limit; two retired requirements) with `work/verifier/run.sh base|head generate-report ... --html-chunks`, served from `127.0.0.1` and driven by headless Chrome through `work/verifier/browser.mjs`. Each image shows only a page region: no username, no home folder.

| Pair | Before (`62e4757`) | After (`03d8cab`) | What it shows | Look |
|---|---|---|---|---|
| Search field focused with Tab, default focus colour | `base/search-focus-ring-default.png` | `head/search-focus-ring-default.png` | Before: no outline (computed `outline-style: none`). After: solid 2px ring, `rgb(51,51,51)` = `--okfreq-focus`. | both pass |
| Map under the host rule `path,circle,rect{stroke-dasharray:none;stroke-width:1px;stroke-linecap:butt;stroke:red;fill:blue;opacity:.2}` | `base/map-after-host-rule.png` | `head/map-after-host-rule.png` | Before: the option pill loses its dash (`none`). After: the pill keeps dash `4px, 3px`, width 1.6px, its grey stroke and fill; lines keep width 7px and round caps. | both pass |

Single images, no before:

| Image | What it shows | Look |
|---|---|---|
| `head/search-focus-ring-host-colour.png` | host sets `--okfreq-focus:#d62828`; ring is `rgb(214,40,40)` | pass |
| `head/search-custom-nothing.png` | `data-okfreq-nothing` set: "Rien ne correspond à « zzqx »." | pass |

Numbers behind the images: `evidence/browser-head.json`, `browser-base.json`, `underline-head.json`, `underline-base.json`.

Reproduce: `PYTHONPATH=<worktree> python work/verifier/build_bundle.py`, then `work/verifier/run.sh head generate-report <bundle> --html-chunks <out>` (or `base`), serve the folder and run `node work/verifier/browser.mjs`.

Not captured: none.
