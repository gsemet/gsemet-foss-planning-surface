// Can the extension host see "new text and not dirty" while the file still holds the old text?
// That is the predicate of the restricted acceptance test, followed by its readFileSync.
const fs = require("node:fs");
const path = require("node:path");
const vscode = require("vscode");

const OLD = "First line of the restricted note.\n";
const NEW = "First line of the restricted note. Typed in Restricted Mode.\n";
const ROUNDS = 100;

exports.run = async () => {
  const folder = process.env.PROBE_DIR;
  const result = { vscode: vscode.version, rounds: ROUNDS, firstChangeEventNotDirty: 0,
    predicateTrueWhileFileOld: 0, fileNewAfterSave: 0 };
  for (let round = 0; round < ROUNDS; round += 1) {
    const file = path.join(folder, `note-${round}.md`);
    fs.writeFileSync(file, OLD);
    const document = await vscode.workspace.openTextDocument(vscode.Uri.file(file));
    await vscode.window.showTextDocument(document);
    let first;
    const listener = vscode.workspace.onDidChangeTextDocument((event) => {
      if (event.document === document && first === undefined && event.contentChanges.length > 0) {
        first = { dirty: document.isDirty };
      }
    });
    // The test's predicate, polled on every event loop turn instead of every 25 ms.
    let polling = true;
    let seen;
    const poll = () => {
      if (!polling || seen !== undefined) return;
      if (!document.isDirty && document.getText() === NEW) seen = fs.readFileSync(file, "utf8");
      else setImmediate(poll);
    };
    setImmediate(poll);
    const edit = new vscode.WorkspaceEdit();
    edit.replace(document.uri, new vscode.Range(0, 0, 1, 0), NEW);
    await vscode.workspace.applyEdit(edit);
    await document.save();
    await new Promise((resolve) => setTimeout(resolve, 50));
    polling = false;
    listener.dispose();
    if (first && !first.dirty) result.firstChangeEventNotDirty += 1;
    if (seen === OLD) result.predicateTrueWhileFileOld += 1;
    if (fs.readFileSync(file, "utf8") === NEW) result.fileNewAfterSave += 1;
    await vscode.commands.executeCommand("workbench.action.closeActiveEditor");
  }
  fs.writeFileSync(process.env.PROBE_RESULT, `${JSON.stringify(result, null, 2)}\n`);
};
