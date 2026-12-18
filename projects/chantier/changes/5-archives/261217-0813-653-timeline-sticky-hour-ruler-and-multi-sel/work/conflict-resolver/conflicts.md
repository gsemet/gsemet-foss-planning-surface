# Conflicts: CR-653 rebased onto CR-652 (19f85325)

- docs/chantier-web.md: kept the base's Graph tab paragraph and its Moving paragraph, added the CR's "(on the Timeline, from a block or a lane's name too: a press that moves under 5px is a click)".
- clients/web/DESIGN.md (Navigation): kept the base's "a drag moves one box" (two-box mode is gone) and added the CR's Timeline-only `grab` option sentence.
- js/ui/pan-drag.js: base's one-box `bindDrag(root, boxOf)` kept; the CR's `grab` added (GRAB selector, `own` in the drag, onBackground(event, box, grab)). Signature is now `bindDrag(root, boxOf, { grab })`: the base's `boxesOf`/`pair`/`onDrag` stay gone.
- js/ui/pan.js: base's `bindPan(root, zoom)` plus `{ grab = false }`, no `drag` option (the base removed it); `bindDrag(root, boxOf, { grab })`.
- tests/test_board_pan_web.py: base's tests kept; the pan.js assertion is now `"{ grab = false } = {}"` in pan.js.
- tests/web_pan_drag.mjs (no conflict, adjusted): the grab case calls `bindDrag(root, () => b, { grab })`.

Fast gate: `just check-changed chantier/batch-36/cr-652-griller-shows-more-mocks-in-the-current-`: pass (4824 passed, 39 skipped), release-notes ok.

Second commit (14874272, now 0125b4ca): docs/chantier-web/batch-timeline-pc.png conflicted (binary; the base retook it for its own changes, the CR retook it with its feature). Kept the CR's picture (git show :3); it shows the CR's feature on the old base look, so it should be retaken on the new base. Re-ran after it: pytest test_web_timeline_render.py test_web_pan_drag.py test_board_pan_web.py: see below.
Result: 60 passed.
