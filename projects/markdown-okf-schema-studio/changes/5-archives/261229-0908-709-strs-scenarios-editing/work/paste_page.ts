
const imageItem = (type: string, data: string, size = 8) => {
  const file = { type, size, dataUrl: "data:" + type + ";base64," + data };
  return { kind: "file", type, getAsFile: () => file };
};

function paste(textarea: RuntimeElement, data: { items?: unknown[]; html?: string; text?: string }): boolean {
  let prevented = false;
  textarea.dispatch("paste", {
    clipboardData: {
      items: data.items ?? [],
      getData: (type: string) => (type === "text/html" ? data.html ?? "" : type === "text/plain" ? data.text ?? "" : ""),
    },
    preventDefault: () => { prevented = true; },
  });
  return prevented;
}

const statusOf = (harness: RuntimeHarness) =>
  harness.createdElements.find((element) => element.getAttribute("data-sphinx-preview-edit-status") !== null)!;

/** A block editor holding `value` with `[start, end)` selected, its native edits recorded. */
function pasteEditor(value: string, start: number, end = start) {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  textarea.value = value;
  textarea.setSelectionRange(start, end);
  return { harness, textarea, calls: stubExecCommand(harness, textarea) };
}

// @tests_req SwRS-MDOKFSTUDIO-EDIT-111#S1
test("a pasted screenshot goes over the selection of the paste, is autosaved and leaves the usual status", () => {
  const { harness, textarea } = pasteEditor("Replace this. Keep.", 0, "Replace this.".length);
  const usual = statusOf(harness).textContent;
  assert.equal(paste(textarea, { items: [imageItem("image/png", "aGVsbG8=")] }), true);
  const request = harness.messages.at(-1)!;
  assert.equal(statusOf(harness).textContent, "Saving image…");
  // The writer moves on while the host saves the file.
  textarea.setSelectionRange(textarea.value.length, textarea.value.length);
  harness.dispatchMessage({ type: "previewPasteImageResult", editId: request.editId, ok: true, fileName: "image.png" });
  assert.equal(textarea.value, "![image.png](image.png)\n\nKeep.");
  assert.equal(statusOf(harness).textContent, usual);
  harness.flushTimers();
  const save = harness.messages.at(-1)!;
  assert.deepEqual(
    { type: save.type, final: save.final, text: String(save.editedText).includes("![image.png](image.png)\n\nKeep.") },
    { type: "previewEditSave", final: false, text: true },
  );
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-111#S2
test("of several pasted image files the first one of an accepted type is sent, and an image of 1 MB is sent", () => {
  const several = pasteEditor("", 0);
  const before = several.harness.messages.length;
  assert.equal(paste(several.textarea, { items: [
    imageItem("image/svg+xml", "c3Zn"), imageItem("image/webp", "d2VicA=="), imageItem("image/png", "cG5n"),
  ] }), true);
  assert.deepEqual(
    several.harness.messages.slice(before).map((message) => [message.type, message.mime, message.dataBase64]),
    [["previewPasteImage", "image/webp", "d2VicA=="]],
  );
  for (const type of ["image/jpeg", "image/gif"]) {
    const one = pasteEditor("", 0);
    paste(one.textarea, { items: [imageItem(type, "eA==", 1024 * 1024)] });
    assert.deepEqual([one.harness.messages.at(-1)!.type, one.harness.messages.at(-1)!.mime], ["previewPasteImage", type]);
  }
});

/** Pastes rich text over `[start, end)` and returns the answer to give the pending request. */
function richPaste(value: string, start: number, end = start, text = "plain") {
  const editor = pasteEditor(value, start, end);
  assert.equal(paste(editor.textarea, { html: "<b>rich</b>", text }), true);
  const { editId } = editor.harness.messages.at(-1)!;
  const answer = (result: Record<string, unknown>) =>
    editor.harness.dispatchMessage({ type: "previewPasteHtmlResult", editId, ...result });
  return { ...editor, answer };
}

// @tests_req SwRS-MDOKFSTUDIO-EDIT-112#S4
test("a failed or empty conversion pastes the plain text over the remembered selection, or nothing without one", () => {
  for (const result of [{ ok: false, reason: "boom" }, { ok: true, markdown: "" }]) {
    const rich = richPaste("say this now", 4, 8);
    rich.textarea.setSelectionRange(0, 0);
    rich.answer(result);
    assert.equal(rich.textarea.value, "say plain now");
    assert.equal(rich.calls.length, 1, "one native edit, so one undo step");
    const nothing = richPaste("say this now", 4, 8, "");
    nothing.answer(result);
    assert.equal(nothing.textarea.value, "say this now");
    assert.equal(nothing.calls.length, 0);
  }
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-112#S4
test("an answer for another edit is ignored, and positions beyond the text are brought back to its end", () => {
  const rich = richPaste("a long line of text", 7, 11);
  rich.harness.dispatchMessage({ type: "previewPasteHtmlResult", editId: "other-edit", ok: true, markdown: "**no**" });
  assert.equal(rich.textarea.value, "a long line of text");
  rich.textarea.value = "cut";
  rich.answer({ ok: true, markdown: "**rich**" });
  assert.equal(rich.textarea.value, "cut**rich**");
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-112#S4
test("nothing is inserted when the editor was closed, replaced or is finishing as the answer arrives", () => {
  const gone: Array<[string, (editor: ReturnType<typeof richPaste>) => void]> = [
    ["closed", (editor) => { typeKey(editor.textarea, "Escape"); }],
    ["finishing", (editor) => { typeKey(editor.textarea, "Enter", { ctrlKey: true }); }],
    ["replaced", (editor) => {
      typeKey(editor.textarea, "Escape");
      openBlockEditorWithSource(editor.harness);
    }],
  ];
  for (const [name, leave] of gone) {
    const rich = richPaste("say this now", 4, 8);
    leave(rich);
    rich.answer({ ok: true, markdown: "**rich**" });
    assert.equal(rich.textarea.value, "say this now", name);
    assert.equal(rich.calls.length, 0, name);
    const latest = rich.harness.createdElements
      .filter((element) => element.getAttribute("aria-label") === "Raw Markdown block").at(-1)!;
    assert.ok(!latest.value.includes("**rich**"), name);
  }
});
