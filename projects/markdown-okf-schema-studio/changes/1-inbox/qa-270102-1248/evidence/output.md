# Command output (head 76eab682b, Windows 11, isolated VS Code profile)

Setup: `npm ci`, `npm run compile`, `npm run bundle` in a detached worktree;
`node scripts/launch.mjs <worktree> <Code.exe>`; steps `node scripts/q.mjs <worktree> scripts/<step>.mjs`.

## tables.mjs, lists.mjs, props.mjs, editing-drag.mjs

```text
pipe row1 -> below row3            rows reordered, each line keeps its spacing | after one undo: unchanged
pipe row drop on header            unchanged
pipe row drop on paragraph outside unchanged
pipe col1 -> right of col3         "| Qty | Note | Name |", block id ^row-a after the closing pipe | undo: unchanged
list-table col1 -> right of col3   ":widths: 20 30 50", cells moved | undo: unchanged
alert row1 -> row2                 "> | k2 | v2 |", "> | k1 | v1 |" | undo: unchanged
first(+child) -> below third       second, third, first + child | undo: unchanged
ordered five -> above three        "3. five", "4. three", "5. four"
first -> other list                unchanged
property item1 -> below item3      bravo, charlie, alpha; written on leaving the editor | undo: unchanged
row drag with cell editor open     bravoX moved below delta (typed X kept) | undo: unchanged
```

## zoom.mjs, zoomdiag.mjs

```text
70  body 9.8px  "Zoom out (minimum 70 %)" disabled
200 body 28px   "Zoom in (maximum 200 %)" disabled
zoomdiag 100: p 14px  mermaid 241x37  plantuml 104x119  vega-lite 94x354   image 200x60
zoomdiag 200: p 28px  mermaid 241x37  plantuml 104x119  vega-lite 128x392  image 200x60
```

## navgone.mjs close / keep

```text
keep:  after Back  active: ["gone.md"]  notifications: []
close: after Back  active: ["pnav.md"]  notifications: ["Markdown OKF-Schema Studio could not go back: cannot open <file>/gone.md ..."]
```

## anchor-link.mjs pair, link-nopair.mjs

```text
Anchor pressed (off)  groups active: nava (source), nava (Studio)
link to navb          groups active: navb (source), nava (Studio) | button: off
no pair, before       [["props.md*"],["props.md","nava.md*"]]
no pair, after        [["props.md","navb.md*"],["props.md","nava.md*"]]
```

## sync.mjs (side and pair gave the same lines), syncset.mjs

```text
wheel editor down            editor 16  preview 14   anchor on
wheel preview down           editor 76  preview 76   anchor on
off: wheel editor            editor 24  preview 12   anchor off
off: wheel preview           editor 24  preview 34   anchor off
preview to the bottom        editor 208 preview 206  anchor on
typing in editor (scrolled)  editor 53  preview 52   unchanged
scrollPreviewWithEditor off  anchor off: editor 155->168 preview 2; preview 42 editor 168
scrollEditorWithPreview off  editor 183 preview 180; then preview 206, editor stays 183
```
