# Before and after: pick an element of a flowchart

- Before: `1001294` (origin/main, the base), built on a detached worktree.
- After: `5eaabdf` (the pushed head).
- Surface: the built web Studio in Chromium, 960 px wide, one synthetic document (a flowchart and a sequence diagram).
  Light is the Studio's default cream palette; dark is set with the toolbar theme button.
- Reproduce (PowerShell or sh, from this folder's parent, in a worktree built with `just dev`, `npm run compile`,
  `npm run bundle`, `npm run bundle:web-host`):
  `node --import file:///<worktree>/scripts/register-myst-patches.mjs flow-probe.js <worktree> before` (base worktree),
  then the same with `after` (head worktree).

## Pairs

| Pair (light and dark) | What the pointer or reader does | Before `1001294` | After `5eaabdf` |
| --- | --- | --- | --- |
| `before-*-1-hover.png` / `after-*-1-hover.png` | pointer on the box Review | nothing shows | dotted outline around the box, no button |
| `before-*-2-picked.png` / `after-*-2-picked.png` | click on the box | nothing shows | outline and **Comment** button above the box |
| `before-*-4-saved.png` / `after-*-4-saved.png` | a thread saved on the box | box highlighted (the read side of the base) | the same highlight, on a thread written by the pick |
| `before-*-5-set-target.png` / `after-*-5-set-target.png` | thread open, click on the box Merge | no offer | **Set target** beside **Comment**, outline on Merge |

`after-light-3-box.png` and `after-dark-3-box.png` have no before (the base cannot open the box): the comment box
quotes `B[Review]` with typed text, **Save** and **Cancel**.

## Against `prototypes/01-pick-element/index.html`, tabs A and B

- Outline: dotted, in the theme's focus colour (rust on cream, blue on dark); tab A draws a 2 px dashed blue one.
- **Comment**: above the box, at its right side; tab A has it overlapping the top right corner.
- Saved highlight (from the base, unchanged here): the theme's search-match colours, mostly a border; tab B has a
  stronger orange fill and a 4 px stroke.
- **Set target**: not in the prototype; it stands left of **Comment**.
- The prototype is dark only and approximate; the Studio also has the light palette.

## The look

The 18 images were each opened: synthetic content only, no login name, no home folder.
