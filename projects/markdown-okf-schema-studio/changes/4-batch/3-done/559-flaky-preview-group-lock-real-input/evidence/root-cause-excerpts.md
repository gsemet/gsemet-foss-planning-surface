# Root-cause excerpts

## Run 45853781390, page focus trace, from the preview opening to Quick Open

```
 -1622 ms window-blur active iframe.webview
 -1600 ms window-focus active body
 -1423 ms window-blur active iframe.webview.ready
 -1341 ms window-focus active body
 -1340 ms focusin div.native-edit-context in editor
 -607 ms focusout div.native-edit-context in editor -> input.input (Quick Open)
 -606 ms focusin input.input (Quick Open)
 -113 ms focusout input.input (Quick Open) -> div.native-edit-context in editor
```

## VS Code 1.148.0 (same statements in 1.149.0)

```js
// webview/browser/pre/index.html, trackFocus
const interval = 250; setInterval(() => { /* document.hasFocus() changed: onFocus() or onBlur() */ }, interval);
// workbench: the message activates the group of the webview
this.on("did-focus",()=>{this.handleFocusChange(!0)})
// group focus commands activate synchronously
focus(){this.activeEditorPane?this.activeEditorPane.focus():this.element.focus(),this._onDidFocus.fire()}
// a group is removed when its last editor closes, locked or not
removeGroup(e,t){let i=this.assertGroupView(e);this.count!==1&&(i.isEmpty?this.doRemoveEmptyGroup(i,t):this.doRemoveGroupWithEditors(i))}
// side group: a locked right neighbour makes a new group
(!h||jst(h,r)||fQo(r,h,e)!==h)&&(h=p.addGroup(u,c))
```
