R = "test/page/runtimePaletteActions.test.ts"
EDITS = [
 (R, '''  paletteButton(harness, "card").dispatch("click", paletteClick);
  directiveField(harness, "title").value = "Dropped";
  directiveAction(harness, "cancel").dispatch("click", { preventDefault: () => undefined });
  assert.equal(directivePanelOf(harness, "card"), undefined, "Cancel closes");
  assert.equal(textarea.value, "Intro.");

  paletteButton(harness, "card").dispatch("click", paletteClick);
  assert.ok(directivePanelOf(harness, "card"));
  textarea.value = "Intro. more";
  textarea.dispatch("input", {});
  assert.ok(!directivePanelOf(harness, "card"), "typing in the text box closes the form");
  assert.equal(textarea.value, "Intro. more");
''', '''
  const cancelled = figureHarness("Intro.", 6);
  paletteButton(cancelled.harness, "card").dispatch("click", paletteClick);
  directiveField(cancelled.harness, "title").value = "Dropped";
  directiveAction(cancelled.harness, "cancel").dispatch("click", { preventDefault: () => undefined });
  assert.ok(!directivePanelOf(cancelled.harness, "card"), "Cancel closes");
  assert.equal(cancelled.textarea.value, "Intro.");

  const typed = figureHarness("Intro.", 6);
  paletteButton(typed.harness, "card").dispatch("click", paletteClick);
  assert.ok(directivePanelOf(typed.harness, "card"));
  typed.textarea.value = "Intro. more";
  typed.textarea.dispatch("input", {});
  assert.ok(!directivePanelOf(typed.harness, "card"), "typing in the text box closes the form");
  assert.equal(typed.textarea.value, "Intro. more");
'''),
]
