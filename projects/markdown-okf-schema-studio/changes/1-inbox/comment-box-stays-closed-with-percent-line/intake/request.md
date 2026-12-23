# Comment box does not open on a page with a MyST comment line

The comment box does not open on a page that holds a MyST `% text` comment line.

Found by CR-663 (work/coder/r1.md), present on main. A `% text` line stays in the page as a DOM comment node; `domTree.tagName` then calls `toLowerCase` on `undefined`. On the page `one / % a comment line / two` the Comment button shows and the box does not open (`Cannot read properties of undefined (reading 'toLowerCase')`). CR-663's change removes only the case where the walk does not reach the node; the raw copy uses the same adapter (not tried). CR-663 changes the same code.

The owner, 2026-12-23: fix it tonight, no further question; the box must open.
