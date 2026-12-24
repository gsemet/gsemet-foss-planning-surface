import pathlib, re, sys
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
head = src[:src.index("// @tests_req SwRS-MDOKFSTUDIO-REVIEW-084#S1")]
body = '''
/** BEFORE captures on the base: the reported sequence, then a thread removed during a reply. */
async function before(window: Window): Promise<void> {
  const { page, document } = window;
  await writeComment(page, "second", "Is this right?");
  await click(page, SAVE);
  await written(window, "second", "Is this right?");
  const threadId = threadOf(document, "Is this right?")!;
  await writeComment(page, "third", "About the third");
  await writeOutside(window, "# Notes\\n\\n", "# Notes\\n\\nA line added by an agent.\\n\\n");
  const unchanged = document.getText();
  await click(page, SAVE);
  await shows(page, "the alert", `${BOX} ${ALERT}`);
  await new Promise((resolve) => setTimeout(resolve, 1500));
  console.log(`BEFORE alert after Save: ${await textOf(page, `${BOX} ${ALERT}`)}`);
  console.log(`BEFORE document unchanged: ${document.getText() === unchanged}; Save buttons: ${await count(page, SAVE)}`);
  await shoot(window, "before-refused-box", BOX);
  await click(page, SAVE);
  await new Promise((resolve) => setTimeout(resolve, 2500));
  console.log(`BEFORE second Save: boxes ${await count(page, BOX)}; written ${threadOf(document, "About the third") !== undefined}`);
  await page.keyboard.press("Escape");
  if (await count(page, BOX) > 0) {
    await withCurrentFrame(page, (frame) => frame.locator(`${BOX} button`, { hasText: "Cancel" }).first().click());
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  console.log(`BEFORE box after Cancel: ${await count(page, BOX)}`);
  await click(page, highlightOf(threadId));
  await shows(page, "the popover", POPOVER);
  await click(page, `${POPOVER} ${REPLY}`);
  await page.keyboard.type("A reply to a thread that goes");
  const text = fs.readFileSync(window.file, "utf8");
  const without = text
    .replace(new RegExp(`<!-- COMMENT:${threadId}:thread[\\\\s\\\\S]*?-->\\\\r?\\\\n?`, "u"), "")
    .replace(new RegExp(`<!-- COMMENT:${threadId}:(?:start|end) -->`, "gu"), "");
  await writeOutside(window, text, without);
  await new Promise((resolve) => setTimeout(resolve, 2000));
  console.log(`BEFORE popovers after the thread is removed: ${await count(page, POPOVER)}`);
  if (window.shots !== undefined) {
    const clip = await withCurrentFrame(page, async (frame) => {
      const preview = (await (await frame.frameElement()).boundingBox())!;
      return { x: preview.x, y: preview.y, width: preview.width, height: Math.min(preview.height, 340) };
    });
    await page.screenshot({ path: path.join(window.shots, "before-thread-gone.png"), clip });
  }
}
'''
tail = src[src.index("async function scenarioCommentDraft"):]
start = tail.index("      await outsideWriteThenSave(window);")
end = tail.index("    } finally {\n      await closeAllEditors();")
tail = tail[:start] + "      await before(window);\n" + tail[end:]
for name in ("REMOVED", "READ_ONLY", "CHANGED"):
    head = re.sub(rf'^const {name} = .*\n', "", head, flags=re.M)
head = head.replace('const SELECT_AGAIN = "[data-okf-comment-select-again]";\n', "")
head = re.sub(r"^/\*\* Refresh reloads[\s\S]*", "", head, flags=re.M)
pathlib.Path(sys.argv[2]).write_text(head + body + "\n" + tail, encoding="utf-8")
suite = pathlib.Path(sys.argv[3])
s = suite.read_text(encoding="utf-8")
s = s.replace('import { run as runCommentTitle } from "./commentTitleWindow";', 'import { run as runCommentTitle } from "./commentTitleWindow";\nimport { run as runCommentDraft } from "./commentDraftWindow";')
s = s.replace('else if (scenario === "comment-title") await runCommentTitle();', 'else if (scenario === "comment-title") await runCommentTitle();\n  else if (scenario === "comment-draft") await runCommentDraft();')
suite.write_text(s, encoding="utf-8")
