M = "// @tests_req SwRS-MDOKFSTUDIO-"
F = "test/page/modules/slashMenu.test.ts"
I = "test/page/modules/inlineCodeAction.test.ts"
FL = "test/page/runtimeEditorFlush.test.ts"

NEW = '''
// ---------------------------------------------------------------------------------------------
// Scenarios

const paletteRoot = (h: Setup): FakeElement => h.palette.element as unknown as FakeElement;
const paletteButtonOf = (h: Setup, id: string): FakeElement => paletteRoot(h).childNodes
  .find((child) => (child as FakeElement).getAttribute?.("data-edit-action") === id) as FakeElement;
const popoverOf = (h: Setup): FakeElement | undefined => paletteRoot(h).querySelector("[data-edit-popover]") ?? undefined;
const menuOption = (h: Setup, key: string): FakeElement =>
  h.menu()!.querySelectorAll("[data-slash-id]").find((option) => option.getAttribute("data-slash-id") === key)!;

''' + M + '''EDIT-116#S3
test("each heading, alert and admonition variant writes what its popover option writes", () => {
  const cases: Array<[EditActionMode, string, string]> = [
    ["strict", "heading", "## Intro "],
    ["gfm", "alert", "Intro\\n"],
    ["myst", "admonition", "Intro\\n"],
  ];
  const versions = ["versionadded", "versionchanged", "deprecated"];
  for (const [mode, id, before] of cases) {
    const variants = setup(mode).palette.menuEntries().filter((entry) => entry.id === id && entry.arg !== undefined);
    const listed = setup(mode, before);
    emit(paletteButtonOf(listed, id), "click");
    const values = popoverOf(listed)!.querySelectorAll("[data-edit-option]").map((option) => option.getAttribute("data-edit-option")!);
    assert.deepEqual(variants.map((entry) => entry.arg!).filter((arg) => !versions.includes(arg)).sort(), [...values].sort(),
      id + ": one variant per popover option");
    for (const value of values) {
      const viaMenu = setup(mode, before);
      viaMenu.type("/");
      emit(menuOption(viaMenu, id + ":" + value), "click");
      const viaPopover = setup(mode, before);
      emit(paletteButtonOf(viaPopover, id), "click");
      emit(popoverOf(viaPopover)!.querySelectorAll("[data-edit-option]")
        .find((option) => option.getAttribute("data-edit-option") === value)!, "click");
      assert.equal(viaMenu.box.value, viaPopover.box.value, id + ":" + value + " writes the same");
    }
  }
  const keys = setup("myst").palette.menuEntries().map((entry) => entry.key);
  assert.equal(keys.includes("heading"), false, "the parent entry Heading is not listed");
  for (const picker of ["alert", "admonition", "codeFence"]) assert.ok(keys.includes(picker), picker + " stays listed");
});

''' + M + '''EDIT-117#S4
test("typing narrows the list and Backspace widens it again, the first entry lit each time", () => {
  const h = setup("gfm");
  h.type("/t");
  const short = h.ids();
  h.key("ArrowDown");
  h.key("ArrowDown");
  assert.equal(h.active(), short[2], "the third entry is lit");
  h.type("a");
  const narrowed = h.ids();
  assert.ok(narrowed.length > 0 && narrowed.length < short.length, "the list narrows");
  assert.equal(h.active(), narrowed[0]);
  h.key("ArrowDown");
  h.key("ArrowDown");
  backspace(h);
  assert.deepEqual(h.ids(), short, "the list of /t shows again");
  assert.equal(h.active(), short[0]);
});

''' + M + '''EDIT-119#S4
test("a command label that holds a tag is shown as text, as are its shortcut and category", () => {
  const doc = new FakeDocument();
  const box = new FakeBox("");
  const icon = '<svg viewBox="0 0 1 1"></svg>';
  const slash = createSlashMenu(doc as unknown as Document, new FakeWindow() as unknown as Window, {
    getControl: () => box,
    getEntries: () => [{
      key: "x", id: "x", label: "<img src=x>", group: "<u>g</u>", icon, shortcut: "<i>Ctrl</i>", aliases: ["x"],
    }],
    run: () => undefined,
    getCaretRect: () => box.caret,
  });
  box.value = "/";
  box.selectionStart = box.selectionEnd = 1;
  slash.handleInput({ data: "/", inputType: "insertText" });
  box.value = "/x";
  box.selectionStart = box.selectionEnd = 2;
  slash.handleInput({ data: "x", inputType: "insertText" });
  const nodes = doc.body.querySelector("[data-slash-id]")!.childNodes as unknown as Array<{
    className: string; textContent: string; innerHTML?: string;
  }>;
  const part = (name: string) => nodes.find((node) => node.className === "sphinx-preview-slash-" + name)!;
  assert.equal(part("label").textContent, "<img src=x>");
  assert.equal(part("category").textContent, "<u>g</u>");
  assert.equal(part("shortcut").textContent, "<i>Ctrl</i>");
  for (const name of ["label", "category", "shortcut"]) assert.equal(part(name).innerHTML ?? "", "", name + " is not markup");
  assert.equal(part("icon").innerHTML, icon, "the icon is the only markup");
  slash.close();
});

''' + M + '''EDIT-121#S3
test("an alias two commands share: the MyST one first in MyST mode, an exact label first in GFM", () => {
  const myst = setup("myst");
  const shared = myst.slash.match("collapse", myst.palette.menuEntries(), "myst").map((entry) => entry.key);
  assert.deepEqual(shared.slice(0, 2), ["dropdown", "details"]);
  const gfm = setup("gfm");
  const todo = gfm.slash.match("todo", gfm.palette.menuEntries()).map((entry) => entry.key);
  assert.equal(todo[0], "todo", "the TODO comment, whose label is the exact match");
  assert.ok(todo.includes("checkbox"), "Checkbox has the alias todo too");
});

''' + M + '''EDIT-121#S4
test("a command outside its mode or place is not listed", () => {
  const strict = setup("strict", "text ");
  const ids = (h: Setup): string[] => [...new Set(h.palette.menuEntries().map((entry) => entry.id))];
  strict.type("/color");
  assert.equal(strict.ids().includes("colorCode"), false, "the caret is outside a colour code");
  for (const id of ["alert", "checkbox", "htmlTable", "details", "footnote", "mermaid", "kbd"]) {
    assert.equal(ids(setup("strict")).includes(id), false, id + " is a GitHub command");
  }
  for (const mode of ["strict", "gfm", "myst"] as const) {
    const outside = ids(setup(mode, "A paragraph."));
    assert.equal(outside.includes("listTable") || outside.includes("pipeTable"), false, mode + ": outside a table");
  }
  assert.deepEqual(ids(setup("strict", "", "cell")), ["bold", "italic", "strikethrough", "inlineCode", "color", "link", "emoji"]);
});

''' + M + '''EDIT-121#S5
test("a command found by an alias runs as its palette button, picker or dialog included", () => {
  const cases: Array<[EditActionMode, string, string]> = [
    ["strict", "strong", "bold"], ["strict", "hr", "rule"], ["strict", "img", "image"], ["myst", "xref", "ref"],
    ["myst", "bibtex", "cite"], ["myst", "page", "doc"], ["myst", "fig", "figure"],
  ];
  const popover = (h: Setup): Array<string | null> =>
    [popoverOf(h)?.getAttribute("data-edit-popover") ?? null, popoverOf(h)?.getAttribute("aria-label") ?? null];
  for (const [mode, alias, id] of cases) {
    const viaMenu = setup(mode, "see ");
    viaMenu.type("/" + alias);
    assert.equal(viaMenu.ids()[0], id, "/" + alias);
    viaMenu.key("Enter");
    const viaButton = setup(mode, "see ");
    emit(paletteButtonOf(viaButton, id), "click");
    assert.equal(viaMenu.box.value, viaButton.box.value, alias + ": same Markdown");
    assert.deepEqual(popover(viaMenu), popover(viaButton), alias + ": same picker");
    assert.deepEqual(viaMenu.hostPicks, viaButton.hostPicks, alias + ": same dialog");
    assert.deepEqual(viaMenu.panels, viaButton.panels, alias + ": same panel");
    if (["ref", "cite", "doc"].includes(id)) assert.ok(popover(viaMenu)[0], alias + " opens its list");
    if (["image", "figure"].includes(id)) assert.equal(viaMenu.hostPicks.length, 1, alias + " opens its dialog");
  }
});
'''

PAGE = '''
function slashIdsOf(harness: RuntimeHarness): Array<string | null> {
  const walk = (element: RuntimeElement): RuntimeElement[] =>
    element.childElements.flatMap((child) => [child, ...walk(child)]);
  return walk(slashMenuOf(harness)!).map((element) => element.getAttribute("data-slash-id")).filter((id) => id !== null);
}

/** Types `text` after the text already in the box, one input event per character. */
function typeInto(textarea: RuntimeElement, text: string): void {
  for (const char of text) {
    textarea.value += char;
    textarea.selectionStart = textarea.selectionEnd = textarea.value.length;
    textarea.dispatch("input", { data: char, inputType: "insertText" });
  }
}

''' + M + '''EDIT-116#S3
''' + M + '''EDIT-117#S3
test("in MyST mode the block editor lists the MyST admonition before the alert of the same name", () => {
  for (const type of ["warning", "note"]) {
    const harness = createRuntimeHarness({ initialPaletteMode: "myst" });
    const textarea = openBlockEditorWithSource(harness);
    textarea.value = "";
    typeInto(textarea, "/" + type);
    assert.deepEqual(slashIdsOf(harness).slice(0, 2), ["admonition:" + type, "alert:" + type.toUpperCase()]);
  }
});

''' + M + '''EDIT-118#S8
test("Ctrl+B with the menu open closes it and reaches the Bold shortcut", () => {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  textarea.value = "";
  typeInto(textarea, "Intro /");
  assert.ok(slashMenuOf(harness));
  let prevented = 0;
  textarea.dispatch("keydown", { key: "b", code: "KeyB", ctrlKey: true, preventDefault: () => { prevented += 1; } });
  assert.equal(slashMenuOf(harness), undefined);
  assert.equal(prevented >= 1, true, "the shortcut handler takes the key");
  assert.equal(textarea.value, "Intro /****");
});

''' + M + '''EDIT-118#S8
test("the Comment shortcut's slash chord never opens the menu", () => {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  textarea.value = "x ";
  textarea.selectionStart = textarea.selectionEnd = 2;
  let prevented = 0;
  textarea.dispatch("keydown", { key: "/", code: "Slash", ctrlKey: true, preventDefault: () => { prevented += 1; } });
  assert.equal(prevented >= 1, true, "the chord is taken, so no slash is typed");
  assert.equal(textarea.value, "<!-- x  -->");
  assert.equal(slashMenuOf(harness), undefined);
});

''' + M + '''EDIT-118#S7
test("P11: the menu closes when the text box loses the focus", () => {'''

EDITS = [
    # 115
    (F, M + 'EDIT-115#S1\ntest("P11: a slash at a line start', M + 'EDIT-115#S1\n' + M + 'EDIT-115#S2\ntest("P11: a slash at a line start'),
    (F, 'test("P11: no menu inside inline code', M + 'EDIT-115#S4\ntest("P11: no menu inside inline code'),
    (F, 'test("P11: typing a slash opens the menu', M + 'EDIT-115#S2\ntest("P11: typing a slash opens the menu'),
    (F, '  h.type("http://");\n  assert.equal(h.menu(), undefined);\n',
        '  h.type("http://");\n  assert.equal(h.menu(), undefined);\n  h = setup("gfm");\n  h.type("</");\n  assert.equal(h.menu(), undefined, "a closing tag");\n'),
    (F, 'test("P11: // and / followed by a space close the menu', M + 'EDIT-115#S3\ntest("P11: // and / followed by a space close the menu'),
    (F, '  h.slash.handleInput({ data: null, inputType: "insertFromPaste" });\n  assert.equal(h.menu(), undefined, "paste");\n',
        '  h.slash.handleInput({ data: null, inputType: "insertFromPaste" });\n  assert.equal(h.menu(), undefined, "paste");\n'
        '  for (const inputType of ["insertFromPaste", "insertFromDrop", "insertReplacementText", "insertCompositionText"]) {\n'
        '    h.slash.handleInput({ data: "/", inputType });\n    assert.equal(h.menu(), undefined, inputType);\n  }\n'
        '  h.slash.handleInput({ data: "/" });\n  assert.ok(h.menu(), "no input type may open it");\n  h.slash.close();\n'),
    (F, 'test("P11: a slash typed while text is selected does not open the menu"', M + 'EDIT-115#S3\ntest("P11: a slash typed while text is selected does not open the menu"'),
    (F, '  g.slash.handleInput({ data: "/", inputType: "insertText" });\n  assert.equal(g.menu(), undefined);\n',
        '  g.slash.handleInput({ data: "/", inputType: "insertText" });\n  assert.equal(g.menu(), undefined);\n'
        '  g.box.selectionStart = 1;\n  g.box.selectionEnd = 3;\n'
        '  g.slash.handleInput({ data: "/", inputType: "insertText" });\n  assert.equal(g.menu(), undefined, "a selection that ends on the slash");\n'),
    # 116 S2
    (F, 'test("P11: the empty query groups by category', M + 'EDIT-116#S2\ntest("P11: the empty query groups by category'),
    (F, '  assert.equal(headings, groups.length);\n  h.type("n");\n  assert.equal(h.menu()!.querySelectorAll("[data-slash-group]").length, 0, "flat while filtering");\n',
        '  assert.equal(headings, groups.length);\n'
        '  const labels: Record<string, string> = { block: "Blocks", inline: "Text", insert: "Insert", annotation: "Annotations", github: "GFM", myst: "MyST" };\n'
        '  const parts = (option: FakeElement): Map<string, FakeElement> => new Map((option.childNodes as FakeElement[])\n'
        '    .map((node) => [(node as unknown as { className: string }).className.replace("sphinx-preview-slash-", ""), node]));\n'
        '  assert.deepEqual(h.menu()!.querySelectorAll("[data-slash-group]").map((group) => (group.childNodes[0] as FakeElement).textContent),\n'
        '    ["Blocks", "Text", "Insert", "Annotations", "GFM", "MyST"]);\n'
        '  const entries = h.palette.menuEntries();\n'
        '  assert.deepEqual(h.ids(), groups.flatMap((group) => entries.filter((entry) => entry.group === group).map((entry) => entry.key)),\n'
        '    "registry order inside each heading");\n'
        '  for (const option of h.menu()!.querySelectorAll("[data-slash-id]")) {\n'
        '    const entry = entries.find((candidate) => candidate.key === option.getAttribute("data-slash-id"))!;\n'
        '    const shown = parts(option);\n'
        '    assert.equal((shown.get("icon") as unknown as { innerHTML: string }).innerHTML, entry.icon);\n'
        '    assert.ok(entry.icon.includes("<svg"), entry.key + " has an icon");\n'
        '    assert.equal(shown.get("label")!.textContent, entry.label);\n'
        '    assert.equal(shown.get("shortcut")?.textContent ?? "", entry.shortcut);\n'
        '  }\n'
        '  assert.ok(entries.some((entry) => entry.shortcut !== ""));\n'
        '  h.type("tab");\n'
        '  assert.equal(h.menu()!.querySelectorAll("[data-slash-group]").length, 0, "flat while filtering");\n'
        '  assert.equal(h.ids()[0], "table", "best match first");\n'
        '  for (const option of h.menu()!.querySelectorAll("[data-slash-id]")) {\n'
        '    const entry = entries.find((candidate) => candidate.key === option.getAttribute("data-slash-id"))!;\n'
        '    assert.equal(parts(option).get("category")!.textContent, labels[entry.group]);\n'
        '  }\n'),
    # 116 S3 S6
    (F, 'test("P11: heading is offered as Heading 1 to 6', M + 'EDIT-116#S3\ntest("P11: heading is offered as Heading 1 to 6'),
    (F, 'test("P11: Enter applies the highlighted command', M + 'EDIT-116#S3\n' + M + 'EDIT-118#S2\ntest("P11: Enter applies the highlighted command'),
    (F, 'test("P11: no command shows a No command row', M + 'EDIT-116#S6\ntest("P11: no command shows a No command row'),
    (F, '  assert.equal(none.textContent, "No command");\n', '  assert.equal(none.textContent, "No command");\n  assert.equal(none.getAttribute("aria-disabled"), "true");\n'),
    (F, '  assert.equal(h.box.value, "/zzzz", "the text is untouched");\n',
        '  assert.equal(h.box.value, "/zzzz", "the text is untouched");\n'
        '  const tab = setup("gfm");\n  tab.type("/zzzz");\n  assert.deepEqual(tab.key("Tab"), { consumed: false, prevented: 0 });\n'
        '  const erased = setup("gfm");\n  erased.type("/zzzz");\n  for (let count = 0; count < 4; count += 1) backspace(erased);\n'
        '  assert.ok(erased.menu(), "still open at the slash");\n  backspace(erased);\n'
        '  assert.equal(erased.menu(), undefined);\n  assert.equal(erased.box.value, "");\n'),
    # 117 S2
    (F, M + 'EDIT-117#S1\ntest("P11: ranking', M + 'EDIT-117#S1\n' + M + 'EDIT-117#S2\ntest("P11: ranking'),
    # 118
    (F, 'test("P11: Tab applies too', M + 'EDIT-118#S2\ntest("P11: Tab applies too'),
    (F, 'test("P11: the query is removed from the middle of a text', M + 'EDIT-118#S2\ntest("P11: the query is removed from the middle of a text'),
    (F, 'test("P11: click applies, hover highlights', M + 'EDIT-118#S3\ntest("P11: click applies, hover highlights'),
    (F, 'test("P11: Backspace past the slash closes the menu', M + 'EDIT-118#S6\ntest("P11: Backspace past the slash closes the menu'),
    (F, '  h.type("/ta");\n  backspace(h);\n  assert.ok(h.menu(), "still open at /t");\n  backspace(h);\n',
        '  h.type("/ta");\n  const narrow = h.ids().length;\n  backspace(h);\n  assert.ok(h.menu(), "still open at /t");\n'
        '  assert.ok(h.ids().length > narrow, "the list of /t is longer than that of /ta");\n  backspace(h);\n'),
    (F, '  assert.equal(h.menu(), undefined, "closed once the slash is gone");\n',
        '  assert.equal(h.menu(), undefined, "closed once the slash is gone");\n  assert.equal(h.box.value, "");\n'),
    (F, 'test("P11: moving the caret out of the /query closes the menu"', M + 'EDIT-118#S7\ntest("P11: moving the caret out of the /query closes the menu"'),
    (F, '  assert.equal(h.menu(), undefined, "caret before the slash");\n',
        '  assert.equal(h.menu(), undefined, "caret before the slash");\n  assert.equal(h.box.value, "/ta");\n'),
    (F, '  assert.equal(g.menu(), undefined, "a selection");\n',
        '  assert.equal(g.menu(), undefined, "a selection");\n  assert.equal(g.box.value, "/ta");\n'),
    (F, 'test("P11: modifier chords, composition and the other keys are not taken"', M + 'EDIT-118#S8\ntest("P11: modifier chords, composition and the other keys are not taken"'),
    (F, '  assert.equal(h.key("Shift").consumed, false);\n  assert.ok(h.menu());\n  assert.equal(h.key("a").consumed, false, "typing is left to the text box");\n',
        '  assert.equal(h.key("Shift").consumed, false);\n  assert.ok(h.menu());\n'
        '  for (const [key, held] of [["Meta", { metaKey: true }], ["Control", { ctrlKey: true }], ["Alt", { altKey: true }]] as const) {\n'
        '    assert.equal(h.key(key, held).consumed, false);\n    assert.ok(h.menu(), key + " alone closes nothing");\n  }\n'
        '  const listed = h.ids().length;\n'
        '  assert.equal(h.key("a").consumed, false, "typing is left to the text box");\n'
        '  h.type("a");\n  assert.ok(h.menu() && h.ids().length < listed, "the input event narrows the menu");\n'),
    (F, 'test("P11: the Alert shortcut\'s slash chord never opens the menu"', 'test("P11: a slash chord given to the menu never opens it"'),
    # 119
    (F, M + 'EDIT-119#S3\ntest("P11: ARIA', M + 'EDIT-119#S1\n' + M + 'EDIT-119#S2\n' + M + 'EDIT-119#S3\ntest("P11: ARIA'),
    (F, '  assert.equal(h.box.attrs.get("aria-controls"), box.getAttribute("id"));\n',
        '  assert.equal(h.box.attrs.get("aria-controls"), box.getAttribute("id"));\n  assert.equal(box.getAttribute("aria-label"), "Commands");\n'),
    # 120
    (F, M + 'EDIT-120#S5\n' + M + 'EDIT-120#S6\ntest("P11: the menu opens under the caret',
        M + 'EDIT-120#S1\n' + M + 'EDIT-120#S2\n' + M + 'EDIT-120#S4\ntest("P11: the menu opens under the caret'),
    (F, '  assert.equal(menu.styles.get("left"), "140px", "at the caret");\n',
        '  assert.equal(menu.styles.get("left"), "140px", "at the caret");\n  assert.equal(menu.styles.get("max-height"), "320px");\n'),
    # 121
    (F, 'test("CR038', 'test("CR038') if False else (F, '// ---------------------------------------------------------------------------------------------\n// Placement\n', NEW.lstrip("\n") + '\n// ---------------------------------------------------------------------------------------------\n// Placement\n'),
    ("test/page/modules/editPalette.test.ts", 'test("CR038: the slash menu offers the conversion only inside a table of the other form"',
        M + 'EDIT-121#S4\ntest("CR038: the slash menu offers the conversion only inside a table of the other form"'),
    (I, M + 'EDIT-116#S1\ntest("the `/` menu offers Heading 6', M + 'EDIT-116#S8\ntest("the `/` menu offers Heading 6'),
    (I, '  assert.equal(h.first("code"), "codeFence", "/code still lists the code block first");\n',
        '  assert.equal(h.first("code"), "codeFence", "/code still lists the code block first");\n'
        '  assert.ok(h.slash.match("code", h.palette.menuEntries()).some((entry) => entry.key === "inlineCode"), "and Inline code after it");\n'),
    (I, M + 'EDIT-116#S2\ntest("each alert type', M + 'EDIT-116#S7\ntest("each alert type'),
    # page
    (FL, M if False else 'test("P11: the menu closes when the text box loses the focus", () => {', PAGE.lstrip("\n")),
    (FL, '  assert.ok(slashMenuOf(harness));\n  textarea.dispatch("blur");\n  assert.equal(slashMenuOf(harness), undefined);\n});',
        '  assert.ok(slashMenuOf(harness));\n  textarea.dispatch("blur");\n  assert.equal(slashMenuOf(harness), undefined);\n  assert.equal(textarea.value, "/");\n});\n\n'
        + M + 'EDIT-118#S7\ntest("finishing the editor closes the menu and saves the text as typed", () => {\n'
        '  const harness = createRuntimeHarness();\n  const textarea = openBlockEditorWithSource(harness);\n'
        '  textarea.value = "";\n  typeInto(textarea, "Intro /ta");\n  assert.ok(slashMenuOf(harness));\n'
        '  findButton(harness, "Done editing").dispatch("click", { preventDefault: () => undefined });\n'
        '  assert.equal(slashMenuOf(harness), undefined);\n'
        '  assert.equal(harness.messages.findLast((message) => message.type === "previewEditSave")?.editedText, "Intro /ta\\n");\n});'),
    (FL, '  cellMarkup,\n', '  cellMarkup,\n  findButton,\n'),
]
