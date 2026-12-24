import pathlib, sys
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
body = '''
const TOGGLE = "[data-sphinx-preview-comments-toggle]";
const YES = "[data-okf-comment-discard-yes]";
const KEEP = "[data-okf-comment-discard-keep]";
const DISCARD = "[data-okf-comment-discard]";
const pause = (ms = 1500): Promise<void> => new Promise((resolve) => setTimeout(resolve, ms));
const value = (page: Page, selector: string): Promise<string> => withCurrentFrame(page, async (frame) =>
  await frame.locator(selector).count() === 0 ? "<absent>" : frame.locator(selector).first().inputValue());

/** The Verifier's own steps: hidden comments, discard questions, shortcut, waiting text across a reload. */
async function mine(window: Window): Promise<void> {
  const { page, document } = window;
  const log = (line: string): void => console.log(`MINE ${line}`);
  const state = async (label: string): Promise<void> => log(`${label}: box=${await count(page, BOX)} popover=${await count(page, POPOVER)} discard=${await count(page, DISCARD)} input=${await value(page, INPUT)} reply=${await value(page, REPLY)}`);
  await writeComment(page, "second", "Is this right?");
  await click(page, SAVE);
  const threadId = await written(window, "second", "Is this right?");

  await writeComment(page, "third", "Hidden draft");
  let before = document.getText();
  await click(page, TOGGLE); await pause(); await state("box, comments hidden by button");
  await click(page, TOGGLE); await pause(); await state("box, comments shown by button");
  log(`document unchanged: ${document.getText() === before}`);
  const comments = vscode.workspace.getConfiguration("markdownOkfSchemaStudio.preview");
  await comments.update("showComments", false, vscode.ConfigurationTarget.Global); await pause(2500); await state("box, hidden by setting");
  await comments.update("showComments", undefined, vscode.ConfigurationTarget.Global); await pause(2500); await state("box, shown by setting");

  // Refused box: Cancel asks; Select again folds; a full page load; the text waits.
  await writeOutside(window, "The third paragraph.", "The 3rd paragraph.");
  await click(page, SAVE); await shows(page, "Select again", `${BOX} ${SELECT_AGAIN}`);
  await withCurrentFrame(page, (frame) => frame.locator(`${BOX} button`, { hasText: "Cancel" }).first().click());
  await pause(500); await state("Cancel in a refused box");
  log(`question: ${await textOf(page, DISCARD)}`);
  await click(page, KEEP); await pause(500); await state("Keep editing");
  await click(page, `${BOX} ${SELECT_AGAIN}`); await shows(page, "folded", BOX, 0);
  const settings = vscode.workspace.getConfiguration("markdownOkfSchemaStudio.preview");
  await settings.update("incrementalUpdates", false, vscode.ConfigurationTarget.Global);
  await settled(document);
  await reloadPage(window, () => vscode.commands.executeCommand("markdown-okf-schema-studio.refreshPreview"));
  await pause(); await state("folded, after a full page load");
  await writeComment(page, "last", ""); await state("box opened after the reload");
  await withCurrentFrame(page, (frame) => frame.locator(`${BOX} button`, { hasText: "Cancel" }).first().click());
  await pause(500); await state("Cancel again");
  await click(page, YES); await pause(500); await state("Discard");
  await writeComment(page, "last", ""); await state("box opened after Discard");
  await withCurrentFrame(page, (frame) => frame.locator(`${BOX} button`, { hasText: "Cancel" }).first().click());
  await pause(500); await state("Cancel of an ordinary empty box");

  // Popover: hidden and shown, shortcut over a typed reply, thread removed while hidden.
  await click(page, highlightOf(threadId)); await shows(page, "popover", POPOVER);
  await click(page, `${POPOVER} ${REPLY}`); await page.keyboard.type("Hidden reply");
  await click(page, TOGGLE); await pause(); await state("popover, comments hidden");
  await click(page, TOGGLE); await pause(); await state("popover, comments shown");
  await select(page, "first"); await pause(500);
  await click(page, `${POPOVER} ${REPLY}`);
  await select(page, "first"); await pause(500);
  await page.keyboard.press("Control+Alt+m"); await pause(); await state("Ctrl+Alt+M over a typed reply");
  if (await count(page, DISCARD) > 0) { log(`question: ${await textOf(page, DISCARD)}`); await click(page, KEEP); await pause(500); }
  await click(page, TOGGLE); await pause();
  const text = fs.readFileSync(window.file, "utf8");
  const without = text
    .replace(new RegExp(`<!-- COMMENT:${threadId}:thread[\\\\s\\\\S]*?-->\\\\r?\\\\n?`, "u"), "")
    .replace(new RegExp(`<!-- COMMENT:${threadId}:(?:start|end) -->`, "gu"), "");
  await writeOutside(window, text, without); await pause(); await state("thread removed while hidden");
  await click(page, TOGGLE); await pause(2500); await state("shown again after the thread went");
  log(`alert: ${await count(page, `${POPOVER} ${ALERT}`) ? await textOf(page, `${POPOVER} ${ALERT}`) : "<none>"}; reply buttons: ${await count(page, `${POPOVER} [data-okf-comment-reply-send]`)}`);
  // Posted again before the writer acts: the popover is the normal one again, with the text.
  await writeOutside(window, without, text); await pause(2500); await state("thread posted again");
  log(`alert: ${await count(page, `${POPOVER} ${ALERT}`) ? await textOf(page, `${POPOVER} ${ALERT}`) : "<none>"}; reply buttons: ${await count(page, `${POPOVER} [data-okf-comment-reply-send]`)}`);
  await settings.update("incrementalUpdates", undefined, vscode.ConfigurationTarget.Global);
}
'''
head = src[:src.index("async function scenarioCommentDraft")]
tail = src[src.index("async function scenarioCommentDraft"):]
start = tail.index("      await outsideWriteThenSave(window);")
end = tail.index("    } finally {\n      await closeAllEditors();")
tail = tail[:start] + "      await mine(window);\n" + tail[end:]
pathlib.Path(sys.argv[1]).write_text(head + body + "\n" + tail, encoding="utf-8")
