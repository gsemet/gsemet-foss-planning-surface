## Summary

Five tests failed once each and passed on a rerun. This change fixes three of them, whose cause the
code shows, and makes the other two say what they saw the next time they fail. Only tests change:
the extension behaves as before.

## Deliverables

| Test | Result | What the code shows |
| --- | --- | --- |
| Save of an edit in a Restricted Mode window (acceptance test) | Fixed: **test fault**, not a product bug | The test could read the file before the save wrote it |
| Opening a relative link with a fragment (`preview-editing`) | Fixed | The test sent the link for a page the preview did not show yet |
| `stock-coexistence` | Diagnostics only, no fix | Cause not shown |
| `makeRepository` on Windows (feature clip kit) | Fixed: the folder removal is retried | The test removes a folder `git` has just written to, with no retry; no log of the original failure was kept |
| Comment box in a container, Chromium (`commentInContainerInChromium`) | Diagnostics only, no fix | Cause not shown |

**Restricted Mode save.** In VS Code 1.149.0, the main thread sends each content change to the
extension host with the dirty flag as it is at that moment (`mainThreadDocuments.ts`):

```ts
this._proxy.$acceptModelChanged(this._model.uri, evt, this._textFileService.isDirty(this._model.uri));
```

Its content listener is registered when the model is created, before the one of
`textFileEditorModel.ts` that marks the file dirty. So the first change of a clean document can
arrive with the new text and `isDirty: false`. The test waited for exactly that state, then read
the disk once. A local run records the two events in this order:

```
save key pressed
change: version 2, dirty false, content changes 1
change: version 2, dirty true, content changes 0
...
save: version 2, dirty false
```

The wait now also requires the file on disk to hold the edit. If the product never saves, the test
still fails, and prints this sequence.

**Relative link.** The preview ignores a link request for a page it does not show. The test sent one
while a new render could still be on its way. It now waits for the current preview first.

## Changes

- `trust-security.restricted.acceptance.ts`: records the change and save events, waits for the disk
  text too (same 20 s limit), keeps the final assertion. The listeners are removed in the test's
  cleanup step.
- `previewEditing.test.ts`: waits for the current preview before the link; the timeout names the
  active editor, its caret line and the visible editors.
- `stockCoexistence.test.ts`: the two bare assertions report the active preview's document, phase,
  status, request id and the custom editor tabs.
- `scenarioRepository.test.mjs`: `maxRetries: 5, retryDelay: 100` on the removal. Node pauses
  between retries on Windows; elsewhere these retries are immediate.
- `commentInContainerInChromium.test.ts`: the `fill` has the same explicit timeout as the clicks,
  and a failure reports the selection, the button, the compose box and the posted messages.

## Impacts

No visual change: only tests change. What a developer sees on a failure, each forced once locally
and not committed:

```
Timed out waiting for the relative Markdown link to open at its fragment. Active editor: none,
caret line none; visible editors: <repo>\test\integration\fixtures\frontmatter-edit-...\finding.md.
```

```
Open With of the delayed document left a ready preview active: {"documentUri":".../preview-other.md",
"phase":"building","status":"pending","requestId":1,"customEditorTabs":[...]}
```

```
TimeoutError: page.fill: Timeout 30000ms exceeded.
The page at the failure: {"selection":"","createButton":{"exists":false,"visible":false},
"composeBox":{"exists":true,"visible":true},"posted":["previewReady"]}
```

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [ ] New or changed tests: five test files. Locally on Windows, the Restricted Mode path passed 20
      times in a row. The link step passed 20 times in a row; with a forced 2 s render delay it fails
      without the new wait and passes with it. The clip kit test file passed 20 times in a row. All
      on the head before the clean rebase onto #645 (carried from 8c504af: the other test files are
      unchanged; in the Restricted Mode test the wait and the assertions are unchanged, and only its
      cleanup moved into the main branch's shared cleanup helper)
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` on Windows (static and security stages, 43 plugin manifest
      tests, 0 blocking security findings) and the Chromium comment tests, 17/17, on the head before
      the clean rebase onto #645 (same patch; not run again)
- [x] Review: approved before the clean rebase onto #645 (carried from cd60faf, same patch)
- [x] CI green: pull request checks at e2df73b; the full run with real VS Code was made before the
      rebase onto #645 (carried from cd60faf: same patch, and the main branch changed no product
      code since; #645 below changes a test only)

## Known gaps

- The original failures of the three fixed tests were not reproduced, so it is not proven that they
  came from the causes described above.
- The local repeats of the link step are not runs of the whole unchanged test: the `real-input` step
  was left out and one other wait of the same step ("outside-root document-relative link") was
  replaced by a pause, because it times out on this Windows machine.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
