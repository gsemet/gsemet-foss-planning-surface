Head: dc4a3d7473669ee99042ab6b816ad6da1e1cc2ef

Judged at dc4a3d7 (Node v24.22.2, Windows).

1. The Node 24 failure is fixed. Command (in skills/chantier/scripts/cli):
   `uv run --no-sync python -m pytest tests/test_web_pan_drag.py -v` -> `test_gantt_mouse_drag_pans_sideways PASSED`, 1 passed.
   The harness from dc4a3d7^ run with node: `ReferenceError: Element is not defined`; at dc4a3d7 it runs.
2. The Gantt's mouse drag pans sideways (spec Evidence). `node tests/web_pan_drag.mjs src/chantier/clients/web` prints
   {"background":500,"svg":500,"bar":500,"mark":500,"cross":500,"axis-label":500,"axis":500,"row":400,"pr-link":400,"fits":400}
   from scrollLeft 400 after a 100 px left drag: it moves on background, bar, end mark, cross, axis labels; it does not on a CR row, a PR link, or a box that fits (spec: row does not drag).
3. No behaviour change: `git diff origin/main HEAD --stat -- clients` is empty; the branch adds only test_web_pan_drag.py and web_pan_drag.mjs (git diff origin/main HEAD --stat: 2 files).
4. Gate: gate log 20261216-183813.log, `result: pass at dc4a3d7473669ee99042ab6b816ad6da1e1cc2ef`.
5. Review: notes `r1 approved at 5eb5398, committed as 75d163e2`; the later heads (25b9c2f restack, dc4a3d7 test-only harness fix) carry that pass, behaviour code unchanged.

VERIFIED
