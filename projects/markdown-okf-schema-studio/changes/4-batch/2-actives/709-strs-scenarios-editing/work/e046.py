M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
R = "test/page/runtimePaletteActions.test.ts"
EDITS = [(R, M + '105#S4\ntest("the figure form names', M + """080#S6
test("a matched palette shortcut is consumed, whether the action wraps the selection or refuses it", () => {
  const press = (value: string, start: number, end: number) => {
    const harness = createRuntimeHarness();
    const textarea = openBlockEditorWithSource(harness);
    textarea.value = value;
    textarea.setSelectionRange(start, end);
    const calls = stubExecCommand(harness, textarea);
    let prevented = false;
    let stopped = false;
    textarea.dispatch("keydown", {
      key: "b", code: "KeyB", ctrlKey: true,
      preventDefault: () => { prevented = true; }, stopPropagation: () => { stopped = true; },
    });
    return { value: textarea.value, writes: calls.length, prevented, stopped };
  };
  assert.deepEqual(press("say foo now", 4, 7), { value: "say **foo** now", writes: 1, prevented: true, stopped: true });
  assert.deepEqual(press("**foo**", 3, 5), { value: "**foo**", writes: 0, prevented: true, stopped: true }, "a refused selection");
});

""" + M + """105#S4
test("the figure form names""")]
