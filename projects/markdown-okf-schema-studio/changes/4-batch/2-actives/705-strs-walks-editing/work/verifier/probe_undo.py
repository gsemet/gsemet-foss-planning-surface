"""Appends a probe to the scratch copy's CRLF undo round: later sessions and text typed in the text editor."""
import pathlib, sys

f = pathlib.Path(sys.argv[1]) / "test/integration/realInput/textEditing.ts"
text = f.read_text(encoding="utf-8")
anchor = '    await waitFor("one undo to restore the CRLF document", () => bufferText(document) === original);\n'
assert text.count(anchor) == 1
probe = anchor + '''    const with1 = original.replace("Second paragraph.", "Second paragraph. Alpha");
    const with2 = original.replace("Second paragraph.", "Second paragraph. Alpha Beta Gamma");
    const session = async (parts: string[], after: string[]): Promise<void> => {
      await openSidePreview(document);
      await waitForRender(document);
      await setEditMode(page, true);
      await withCurrentFrame(page, (frame) => frame.locator("p", { hasText: "Second paragraph." }).click());
      await waitForEditor(page, "[data-sphinx-preview-block-editor] textarea");
      await press(page, "End");
      for (let index = 0; index < parts.length; index += 1) {
        await typeText(page, parts[index]);
        await waitFor("probe autosave", () => bufferText(document) === after[index]);
      }
      await press(page, `${MOD}+Enter`);
      await waitForRender(document);
      await waitForNoBlockEditor(page, "probe: the block editor to close");
    };
    await session([" Alpha"], [with1]);
    await session([" Beta", " Gamma"], [with1.replace("Alpha", "Alpha Beta"), with2]);
    const editor = await vscode.window.showTextDocument(document, vscode.ViewColumn.One);
    await waitForActiveSourceEditor(document);
    editor.selection = new vscode.Selection(0, 0, 0, 0);
    await vscode.commands.executeCommand("type", { text: "z" });
    await vscode.commands.executeCommand("type", { text: "z" });
    await waitFor("probe: typed in the text editor", () => bufferText(document) === "zz" + with2);
    await pressInTextEditor(page, document, "undo");
    await waitFor("probe: undo 1 takes back only the text typed in the text editor", () => bufferText(document) === with2);
    await pressInTextEditor(page, document, "undo");
    await waitFor("probe: undo 2 takes back the whole second session only", () => bufferText(document) === with1);
    await pressInTextEditor(page, document, "undo");
    await waitFor("probe: undo 3 takes back the first session", () => bufferText(document) === original);
    console.log("PROBE: undo boundaries held");
'''
f.write_text(text.replace(anchor, probe), encoding="utf-8")
