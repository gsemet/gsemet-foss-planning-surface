R = "test/page/runtimePaletteActions.test.ts"
EDITS = [(R, """  const { harness, textarea, calls } = figureHarness(figureSource, 5);
  const status = () => harness.createdElements.find((element) => element.getAttribute("data-sphinx-preview-edit-status") !== null)!;
  const browse = () => {
    paletteButton(harness, "figure").dispatch("click", paletteClick);
    figureAction(harness, "browse").dispatch("click", { preventDefault: () => undefined });
    return harness.messages.at(-1)!.editId;
  };
  const answer = (editId: unknown, result: Record<string, unknown>) =>
    harness.dispatchMessage({ type: "previewPickImageResult", editId, revision: 99, requestId: 99, ...result });
  answer(browse(), { ok: false, reason: "Pick a png, jpeg, gif, webp or svg image." });
  assert.equal(figureField(harness, "source").value, "images/chip.png");
  assert.equal(status().textContent, "Pick a png, jpeg, gif, webp or svg image.");
  for (const result of [{ ok: true, path: "img/late.png" }, { ok: false, reason: "Too late." }]) {
    status().textContent = "";
    const editId = browse();
    figureAction(harness, "cancel").dispatch("click", { preventDefault: () => undefined });
    answer(editId, result);
""", """  const browse = () => {
    const { harness, textarea, calls } = figureHarness(figureSource, 5);
    paletteButton(harness, "figure").dispatch("click", paletteClick);
    figureAction(harness, "browse").dispatch("click", { preventDefault: () => undefined });
    const editId = harness.messages.at(-1)!.editId;
    const answer = (result: Record<string, unknown>) =>
      harness.dispatchMessage({ type: "previewPickImageResult", editId, revision: 99, requestId: 99, ...result });
    const status = () => harness.createdElements.find((element) => element.getAttribute("data-sphinx-preview-edit-status") !== null)!;
    return { harness, textarea, calls, answer, status };
  };
  const refused = browse();
  refused.answer({ ok: false, reason: "Pick a png, jpeg, gif, webp or svg image." });
  assert.equal(figureField(refused.harness, "source").value, "images/chip.png");
  assert.equal(refused.status().textContent, "Pick a png, jpeg, gif, webp or svg image.");
  for (const result of [{ ok: true, path: "img/late.png" }, { ok: false, reason: "Too late." }]) {
    const { harness, textarea, calls, answer, status } = browse();
    figureAction(harness, "cancel").dispatch("click", { preventDefault: () => undefined });
    status().textContent = "";
    answer(result);
""")]
