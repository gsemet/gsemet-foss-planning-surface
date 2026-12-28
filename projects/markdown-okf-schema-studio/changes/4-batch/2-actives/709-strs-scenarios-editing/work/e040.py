M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
R = "test/page/runtimePaletteActions.test.ts"
F = "test/page/modules/figureDirective.test.ts"
E = "test/page/modules/editActions.test.ts"
Q = "test/page/paletteReq.requirements.test.ts"
EDITS = [
    (E, M + '104#S2\n' + M + '104#S7\ntest("T31: figure inserts', M + '104#S2\ntest("T31: figure inserts'),
    (E, 'test("T31: figure keeps the touched lines', M + '104#S3\n' + M + '104#S4\ntest("T31: figure keeps the touched lines'),
    (E, """  assert.equal(nested.value, "::::{figure} p.png\\n:alt: p\\n\\n:::{note}\\nx\\n:::\\n::::");
""", """  assert.equal(nested.value, "::::{figure} p.png\\n:alt: p\\n\\n:::{note}\\nx\\n:::\\n::::");
  const deeper = applyTo("figure", "::::{a}\\n:::{b}\\n:::\\n::::", [0, 23], "p.png")!;
  assert.match(deeper.value, /^:::::\\{figure\\} p\\.png\\n/u, "one colon more than the longest fence");
"""),
    (R, M + '104#S1\n' + M + '104#S7\ntest("T32: the Figure button outside', M + '104#S1\ntest("T32: the Figure button outside'),
    (R, M + '105#S5\ntest("CR117', M + '105#S5\n' + M + '104#S6\ntest("CR117'),
    (R, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-106#S4
// @tests_req SwRS-MDOKFSTUDIO-EDIT-106#S5
test("T32: Apply rewrites""", M + """106#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-106#S3
// @tests_req SwRS-MDOKFSTUDIO-EDIT-106#S4
// @tests_req SwRS-MDOKFSTUDIO-EDIT-106#S5
test("T32: Apply rewrites"""),
    (R, """test("T32: Apply without a change writes nothing", () => {
  const { harness, textarea, calls } = figureHarness(figureSource, 5);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
  figureAction(harness, "apply").dispatch("click", { preventDefault: () => undefined });
  assert.equal(calls.length, 0);
""", M + """106#S3
test("T32: Apply without a change writes nothing", () => {
  const { harness, textarea, calls } = figureHarness(figureSource, 5);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
  const focus = trackFocus(textarea);
  textarea.setSelectionRange(0, 0);
  figureAction(harness, "apply").dispatch("click", { preventDefault: () => undefined });
  focus.restore();
  assert.equal(focus.focused.at(-1), textarea, "the focus is back in the text box");
  assert.deepEqual(textarea.selectionRange, [5, 5], "with the selection it had");
  assert.equal(calls.length, 0);
"""),
    (R, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-079#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-079#S4
test("T32: focus moves""", M + """105#S4
test("the figure form names its fields, fills them from the directive and starts in Source", () => {
  const source = [
    ":::{figure} images/chip.png", ":alt: A chip", ":width: 60%", ":align: center", ":name: fig-chip",
    "", "The chip.", "", "The legend.", ":::",
  ].join("\\n");
  const { harness, textarea } = figureHarness(source, 5);
  const focus = trackFocus(textarea);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
  focus.restore();
  const panel = figurePanelOf(harness)!;
  assert.deepEqual([panel.getAttribute("role"), panel.getAttribute("aria-label")], ["dialog", "Edit figure"]);
  const names = ["source", "alt", "caption", "legend", "width", "align", "name"];
  assert.deepEqual(names.map((name) => figureField(harness, name).getAttribute("aria-label")),
    ["Source", "Alt text", "Caption", "Legend", "Width", "Align", "Name"]);
  assert.deepEqual(names.map((name) => figureField(harness, name).value),
    ["images/chip.png", "A chip", "The chip.", "The legend.", "60%", "center", "fig-chip"]);
  assert.equal(figureAction(harness, "browse").textContent, "Browse...");
  assert.equal(figureField(harness, "width").getAttribute("placeholder"), "60% or 300px");
  assert.deepEqual(figureField(harness, "align").childElements.map((option) => option.textContent),
    ["None", "Left", "Center", "Right"]);
  assert.equal(focus.focused.at(-1), figureField(harness, "source"));
  assert.equal(focus.selected.at(-1), figureField(harness, "source"), "its text is selected");
});

""" + M + """105#S8
test("Enter and Cmd or Ctrl with Enter apply the figure form, except where Enter is a line break or a press", () => {
  const press = (target: string, init: Record<string, unknown>) => {
    const { harness, calls } = figureHarness(figureSource, 5);
    paletteButton(harness, "figure").dispatch("click", paletteClick);
    figureField(harness, "alt").value = "Another chip";
    const stop = ["browse", "apply", "cancel"].includes(target)
      ? figureAction(harness, target) : figureField(harness, target);
    const messages = harness.messages.length;
    let prevented = false;
    stop.dispatch("keydown", { key: "Enter", preventDefault: () => { prevented = true; }, ...init });
    return { writes: calls.length, open: figurePanelOf(harness) !== undefined, prevented, messages: harness.messages.length - messages };
  };
  const applied = { writes: 1, open: false, prevented: true, messages: 0 };
  const left = { writes: 0, open: true, prevented: false, messages: 0 };
  for (const field of ["source", "alt", "width", "name"]) assert.deepEqual(press(field, {}), applied, field);
  for (const target of ["width", "caption", "legend", "apply", "browse"]) {
    for (const modifier of [{ ctrlKey: true }, { metaKey: true }]) {
      assert.deepEqual(press(target, modifier), applied, target + " " + JSON.stringify(modifier));
    }
  }
  for (const target of ["caption", "legend", "browse", "apply", "cancel"]) assert.deepEqual(press(target, {}), left, target);
  assert.deepEqual(press("width", { isComposing: true }), left, "a key of a composition");
});

""" + M + """105#S9
test("an invalid figure form shows each problem under its field and focuses the first one", () => {
  const { harness, textarea, calls } = figureHarness(figureSource, 5);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
  figureField(harness, "source").value = "";
  figureField(harness, "width").value = "wide";
  const focus = trackFocus(textarea);
  figureAction(harness, "apply").dispatch("click", { preventDefault: () => undefined });
  focus.restore();
  const problem = (name: string) => harness.createdElements.find((element) => element.getAttribute("data-figure-error") === name)!;
  for (const [name, message] of [["source", "Choose or type the image path."], ["width", "Use a number with px, %, em or rem, for example 60% or 300px."]]) {
    assert.deepEqual([problem(name).getAttribute("role"), problem(name).hidden, problem(name).textContent], ["alert", false, message]);
    assert.equal(figureField(harness, name).getAttribute("aria-invalid"), "true", name);
  }
  assert.equal(problem("alt").hidden, true);
  assert.deepEqual(focus.focused, [figureField(harness, "source")], "the first invalid field");
  assert.equal(calls.length, 0);
  assert.ok(figurePanelOf(harness));
  assert.equal(textarea.value, figureSource);
});

""" + M + """104#S8
""" + M + """104#S7
test("a refused Browse keeps Source and says why; a path that arrives after the form closed is ignored", () => {
  const { harness, textarea, calls } = figureHarness(figureSource, 5);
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
    assert.equal(figurePanelOf(harness), undefined);
    assert.equal(textarea.value, figureSource, "nothing is written");
    assert.equal(calls.length, 0);
    assert.equal(status().textContent, result.ok ? "" : "Too late.", "a late refusal is still said");
  }
});

""" + M + """079#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-079#S4
test("T32: focus moves"""),
    (R, """test("T32: Browse asks the host for an image, keeps the editor open, and fills Source", () => {
  const { harness, textarea } = figureHarness(figureSource, 5);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
""", M + """104#S7
test("T32: Browse asks the host for an image, keeps the editor open, and fills Source", () => {
  const { harness, textarea } = figureHarness(figureSource, 5);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
  const focus = trackFocus(textarea);
"""),
    (R, """  assert.equal(figureField(harness, "source").value, "img/other.png");
  assert.ok(figurePanelOf(harness));
""", """  focus.restore();
  assert.equal(focus.focused.at(-1), figureField(harness, "source"), "Source has the focus");
  assert.equal(figureField(harness, "source").value, "img/other.png");
  assert.ok(figurePanelOf(harness));
"""),
    (R, """test("T32: a Markdown image alone in its paragraph converts to a figure", () => {
  const { harness, textarea, calls } = figureHarness("![A chip](images/chip.png)", 4);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
""", M + """105#S6
// @tests_req SwRS-MDOKFSTUDIO-EDIT-106#S2
test("T32: a Markdown image alone in its paragraph converts to a figure", () => {
  const { harness, textarea, calls } = figureHarness("![A chip](images/chip.png)", 4);
  const focus = trackFocus(textarea);
  paletteButton(harness, "figure").dispatch("click", paletteClick);
  focus.restore();
  assert.equal(figurePanelOf(harness)!.getAttribute("aria-label"), "Convert image to figure");
  assert.equal(focus.focused.at(-1), figureAction(harness, "apply"), "the submit button has the focus");
"""),
    (R, """function figureAction(harness""", """/** Records the elements of the page that take the focus and have their text selected. */
function trackFocus(control: RuntimeElement) {
  const proto = Object.getPrototypeOf(control) as { focus: (options?: FocusOptions) => void; select?: () => void };
  const original = proto.focus;
  const focused: RuntimeElement[] = [];
  const selected: RuntimeElement[] = [];
  proto.focus = function focus(this: RuntimeElement, options?: FocusOptions): void {
    focused.push(this);
    original.call(this, options);
  };
  proto.select = function select(this: RuntimeElement): void { selected.push(this); };
  return { focused, selected, restore: (): void => { proto.focus = original; delete proto.select; } };
}

function figureAction(harness"""),
    (F, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-105#S7
test("T32: a YAML""", M + """105#S9
test("each figure problem has its own message, and each accepted width none", () => {
  const base = tools.valuesOf(tools.parseFigure(book)!);
  const widthProblem = "Use a number with px, %, em or rem, for example 60% or 300px.";
  for (const width of ["50", "50%", "12.5px", "3em", "2rem", ""]) assert.deepEqual(tools.validate({ ...base, width }), {}, width);
  for (const width of ["50 %", "-1px", "50pt", "wide", "1.px"]) assert.deepEqual(tools.validate({ ...base, width }), { width: widthProblem }, width);
  const cases: Array<[Partial<typeof base>, Record<string, string>]> = [
    [{ source: "" }, { source: "Choose or type the image path." }],
    [{ source: "a\\nb.png" }, { source: "The path is one line." }],
    [{ alt: "a\\nb" }, { alt: "The alt text is one line." }],
    [{ name: "a\\nb" }, { name: "The name is one line." }],
    [{ align: "middle" }, { align: "Use left, center or right." }],
    [{ caption: "a\\n\\nb" }, { caption: "The caption is one paragraph; put the others in the legend." }],
    [{ caption: "", legend: "x" }, { legend: "A legend needs a caption." }],
  ];
  for (const [change, problems] of cases) assert.deepEqual(tools.validate({ ...base, ...change }), problems, JSON.stringify(change));
  for (const align of ["", "left", "center", "right"]) assert.deepEqual(tools.validate({ ...base, align }), {}, align);
});

""" + M + """105#S7
test("T32: a YAML"""),
    (F, 'test("T32: caption and legend are edited as separate paragraphs", () => {', M + '106#S6\ntest("T32: caption and legend are edited as separate paragraphs", () => {'),
    (F, """test("T32: a fence inside the legend makes the outer fence longer", () => {""", M + """106#S6
test("T32: a fence inside the legend makes the outer fence longer", () => {"""),
    (F, """  assert.ok(next.startsWith("::::{figure} a.png"), next);
  assert.ok(next.endsWith("\\n::::"), next);
""", """  assert.ok(next.startsWith("::::{figure} a.png"), next);
  assert.ok(next.endsWith("\\n::::"), next);
  const shorter = tools.parseFigure("::::{figure} a.png\\n\\nCaption\\n::::")!;
  const kept = tools.serializeFigure(tools.applyValues(shorter, { ...tools.valuesOf(shorter), legend: ":::{note}\\nx\\n:::" }));
  assert.ok(kept.startsWith("::::{figure} a.png") && kept.endsWith("\\n::::"), kept);
  const ticks = tools.parseFigure("```{figure} a.png\\n\\nCaption\\n```")!;
  const fenced = tools.serializeFigure(tools.applyValues(ticks, { ...tools.valuesOf(ticks), legend: "```py\\nx\\n```" }));
  assert.ok(fenced.startsWith("````{figure} a.png") && fenced.endsWith("\\n````"), fenced);
"""),
    (Q, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-105#S5
// @tests_req SwRS-MDOKFSTUDIO-EDIT-105#S10
test("a figure form submitted""", M + """105#S10
test("a figure form submitted"""),
    (Q, """test("a figure form submitted""", """test("a figure with a YAML option block, and a block without a figure, open no form and say why", () => {
  const status = (harness: RuntimeHarness) =>
    harness.createdElements.find((element) => element.getAttribute("data-sphinx-preview-edit-status") !== null)!.textContent;
  const yaml = figureHarness(":::{figure} a.png\\n---\\nwidth: 50%\\n---\\nCaption\\n:::", 5);
  const before = yaml.textarea.value;
  paletteButton(yaml.harness, "figure").dispatch("click", { preventDefault: () => undefined, stopPropagation: () => undefined });
  assert.equal(status(yaml.harness), "This figure uses a YAML option block: edit it in the text box.");
  assert.equal(live(yaml.harness, "data-sphinx-figure-panel", "true"), undefined);
  assert.equal(yaml.textarea.value, before);

  const plain = createRuntimeHarness({ initialPaletteMode: "myst" });
  plain.editModeButton.dispatch("click");
  const figure = new RuntimeElement({
    "data-sphinx-source-file": "/workspace/active.md",
    "data-sphinx-source-line": "20",
    "data-sphinx-source-end-line": "20",
  }, plain.windowState, 100, 80, "figure");
  plain.dispatchDocument("mouseover", { target: figure });
  plain.flushFrames();
  const edit = plain.createdElements.find((element) => element.getAttribute("data-sphinx-figure-edit") !== null)!;
  edit.dispatch("click", { preventDefault: () => undefined, stopPropagation: () => undefined });
  plain.dispatchMessage({
    type: "previewEditSource", documentId: "file:///active.md", revision: 7, requestId: 11,
    editId: plain.messages.at(-1)!.editId, originalText: "Just a paragraph.\\n",
  });
  assert.equal(status(plain), "No figure at the caret.");
  assert.equal(live(plain, "data-sphinx-figure-panel", "true"), undefined);
});

""" + M + """105#S10
test("a figure form submitted"""),
]
