# CR-734 rebase onto 403fc525b (CR-751, with CR-753): done, 3 commits, head 9f0ce51bf, not pushed
Gate: `just check` not run (brief: memory low); targeted checks below, all pass on the last run of each.
open: none
Before `just check`: node_modules is older than the lock (katex 0.19.1 vs 0.19.4, vega 6.4.4 vs 6.4.5): run `just dev`.

## Conflicted hunks

### Commit 1 (feat, now b5de689f6)
- `src/page/modules/diagramHit.ts`, imports: both. `listsElements` (CR-734, `.puml` elements) and `diagramsIn` (CR-753). CR-753's `source()` stays Mermaid-only and file-free, so no `.puml` diagram gets a text field.
- `CHANGELOG.md`: kept CR-753, CR-755 and CR-751 lines; added CR-734's feat (top) and fix; CR-733's line takes CR-734's wording (the ".puml whole diagram only" clause is gone).
- `package.json` `test:breakout`: CR-753's list plus `plantUmlFileInChromium`.
- `test/build/test_workflows.py`: same union.
- `test/integration/realInput/run.ts`: both imports, both map entries, both run rows (`comment-plantuml-file`, then `diagram-text-edit`).
- `test/shared/realInputNames.ts`: both names, same order as run.ts.

### Commit 3 (ci, now 9f0ce51bf); commit 2 (43b0501f6) applied cleanly
- `package.json`: CR-753's `test:breakout` without the `.puml` file; `test:breakout-2` added.
- `test/build/test_workflows.py`: expected list without `plantUmlFileInChromium`, CR-753's two files kept.
- `requirements/tiers/log.md` (no conflict): added the blank line the merge lost before the "Part 2 ..." heading.

## Checks at 9f0ce51bf
- `npm run compile`, `check:limits`, `check:markers`, `check:exports`: pass.
- `just requirements-lint`: pass (2 title-length warnings, EDIT-139 and EDIT-140). `just requirements-ids-check 403fc525b`: pass.
- `node --test` e2eGroups (603 scenarios, message agrees), visualScope, integrationRunEnd: pass.
- `pytest test/build/test_workflows.py -k ci_visual`: 11 pass. No `.puml` file is listed in both breakout scripts.
- Chromium, headless: plantUmlFile and plantUmlPick 20/20 (`work/gates/conflict-resolver-pages-plantuml.txt`).
- Chromium: diagramPick, diagramTextEdit, diagramText 28/29 (`work/gates/conflict-resolver-pages-b.txt`). The one failure was my bare `node --test` call (no myst patches); diagramText alone through `scripts/node-test.mjs`: 1/1.
- `conflict-resolver-pages-a.txt` is void: the web host was built before `npm run bundle`, on stale page assets.

## For the Driver
- Part 1 of the visual stage now also runs CR-753's two page files; its time under the 12 minute limit is not measured here.
