# CR-756 amendment: `lifecycle-sync`, the text editor never holds the keyboard

answer: YES, same cause as `comment-anchors`: a test defect. The test asks for the focus once, just after a
  preview opened; the preview webview takes it back late, and nothing asks again. Fix it here.
differs: not the same trigger. It was red before 20fbd9c68, so 20fbd9c68 is not needed for it.
CR-734: not the cause (no change to focus or preview opening).
open:
- "The exact focus path": not observed (no focus trace, no screenshot of the failure).
- "No local run": the fix is not tried; real VS Code was ruled out.

## Reproduction

No local one. In CI (5 sightings from 12-28 to 12-31): `gh workflow run ci.yml --ref <branch> -f heavy=true`.
Failed log: `gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/164086117119/logs`.

## Evidence

- `evidence/lifecycle-sync-keyboard-failures.txt`: the 5 sightings.
- Job 164086117119: the step takes 11.6 s, so about 1.6 s of work, then the whole 10 s wait. The focus never
  came back. The other 10 paths passed. Attempt 2 of the same commit is green.
- All 5 are at the first `typeAt` right after a new preview opened (`work-002-s2`, `work-003-s1`). The later
  `typeAt` of `work-009-s3`, on an older preview, is in none of them.
- `typeAt` (`test/integration/acceptance/lifecycle-sync.acceptance.ts:142-152`): `showTextDocument`, one
  `focusActiveEditorGroup`, then it only reads `document.activeElement`. If the webview's late focus makes
  its group active, the wait cannot succeed. `focusActiveEditorGroup` can even give the focus to that group.
- The preview opens with focus (`src/host-vscode/activation.ts:435`); the webview reports it late
  (`diagnosis.md`, "Mechanism"; `test/integration/commentWrite.test.ts:337-338`).
- History: `typeAt` is unchanged since f0b28945d (12-27), which added the file. `previewWalk.ts:52-62`
  (780c0c279) holds a second copy with the same shape.
- CR-734 (`c8d52b250..9f0ce51bf`, the run's head): under `src/` only `core/comments`, `core/render/plantUml*`,
  `host-web/webStudio.ts`, `page/modules/diagramHit.ts` and `diagramOverlay.ts`. Nothing in `host-vscode`,
  `session` or `extension.ts`; these fixtures hold no diagram. 4 of the 5 sightings need no look at it: the
  first three are from 12-28.

## Smallest fix (test only, not done)

1. `lifecycle-sync.acceptance.ts`: delete the local `typeAt`, import `typeAt` from `./previewWalk`.
2. `previewWalk.ts`, `typeAt`: ask again while the focus is not held, and accept it only once it has been
   held longer than the webview's 250 ms focus report. Same 10 s timeout, no assertion changed.

```ts
export async function typeAt(page: Page, document: vscode.TextDocument, line: number): Promise<void> {
  const at = new vscode.Position(line - 1, 0);
  const show = async (): Promise<void> => {
    const editor = await vscode.window.showTextDocument(document, vscode.ViewColumn.One);
    editor.selection = new vscode.Selection(at, at);
    editor.revealRange(new vscode.Range(at, at));
    await vscode.commands.executeCommand("workbench.action.focusActiveEditorGroup");
  };
  await show();
  // A preview webview can report its focus late and take it back: held for a moment, or asked again.
  let since: number | undefined;
  await waitFor("the text editor to hold the keyboard", async () => {
    const held = vscode.window.tabGroups.activeTabGroup.viewColumn === vscode.ViewColumn.One
      && await page.evaluate(() => globalThis.document.activeElement?.closest(".monaco-editor") != null);
    if (!held) {
      since = undefined;
      await show();
      return false;
    }
    since ??= Date.now();
    return Date.now() - since >= 500;
  });
}
```

This also covers the other files that import `previewWalk`'s `typeAt`. Optional: put `windowFocusReport`
(`test/integration/windowFocus.ts`) in the timeout message, as 31c8f473b does, so a next red names the
thief. Add `acceptance (lifecycle-sync)` to the two green heavy runs (spec amendment).

Checks: none run (no file of the worktree changed; the uncommitted round 3 change was not touched).
