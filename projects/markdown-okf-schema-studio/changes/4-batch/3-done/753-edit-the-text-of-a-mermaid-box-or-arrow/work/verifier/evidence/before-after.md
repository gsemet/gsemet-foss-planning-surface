# CR-753 before and after

- Before: base `9108e58b3a675fb83e4dfc76a06ff21500816541`
- After: head `b6c4dc6a8565c2cb22968617a2f7aaf6c02dc9ba` (the `after-*.png` of `pairs.cjs` were captured again
  at this head)
- Page: the web host bundle (`npm run bundle:web-host`) in headless Chromium, real mouse and keyboard.
  No real VS Code window.
- `light` and `dark` name the host theme. The page theme mode stays on its default, cream, so the
  page looks the same in both, except where a colour comes from the host theme.
- Reproduce: in each tree `npm run compile && npm run bundle && npm run bundle:web-host`, the base as
  a detached worktree at `work/scratch/b`, then the script of `work/scratch/verifier2/` named below.

| Before | After | Shows | Script |
| --- | --- | --- | --- |
| `before-light-box.png`, `before-dark-box.png` | `after-light-box.png`, `after-dark-box.png` | Double-click on a box: only Comment before; the field with `Request` after | `pairs.cjs` |
| `before-light-box-thread.png`, `before-dark-box-thread.png` | `after-light-box-thread.png`, `after-dark-box-thread.png` | Double-click on a box with a thread: nothing before; the field with `Review` after | `pairs.cjs` |
| `before-light-arrow.png`, `before-dark-arrow.png` | `after-light-arrow.png`, `after-dark-arrow.png` | Double-click on a labelled arrow: only Comment before; the field with `sends` after | `pairs.cjs` |
| none (no field on base) | `after-light-refusal.png`, `after-dark-refusal.png` | Empty text refused, with its reason | `pairs.cjs` |
| none | `fixed-refusal-host-dark-page-cream.png`, `fixed-refusal-host-light-page-dark.png` | The reason under the theme combinations that could not be read at 38900e5 | `contrast.cjs` |
| none | `after-light-redrawn.png`, `after-dark-redrawn.png` | The box redrawn with `Security check` | `pairs.cjs` |
| `order-3-fixed-before-edit.png` (head, before the edit) | `order-4-fixed-after-edit.png` | Renaming `Server` keeps the order of the two participants | `order.cjs` |

History, first pass at `38900e54a8346183fa69d09c758d3e18a20279a4`, fixed since:
`after-refusal-host-dark-page-cream.png`, `after-refusal-host-dark-page-dark.png` and
`after-refusal-host-light-page-dark.png` show the old reason colours; `order-1-before-edit.png` and
`order-2-after-edit.png` show the two participants swapped by a rename.

## Source diff of the edit of the box with a thread (`pairs.cjs`)

```
-7:   A[Request] -->|sends| B[Review]
+7:   A[Request] -->|sends| B[Security check]
-14: <target kind="diagram" diagram="1" element="box" id="B" start="2:26" end="2:33">
-15: [Review]
+14: <target kind="diagram" diagram="1" element="box" id="B" start="2:26" end="2:41">
+15: [Security check]
```

## Source diff of the participant edit (`order.cjs`)

```
+7:   participant Server as Backend
```

Source: `activate Server`, `Client->>Server: request`, `Server-->>Client: reply`, `deactivate Server`.
Drawn order before: `Client | Server`; after: `Client | Backend`.
