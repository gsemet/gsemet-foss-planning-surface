M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
A = "test/page/modules/editActions.test.ts"
P = "test/page/modules/editPalette.test.ts"
S = "test/session/paletteReq.requirements.test.ts"
T = "test/core/protocol/pageToHost.test.ts"
C = "test/core/mapping/mystTargets.test.ts"
EDITS = [
    (A, M + '101#S2\ntest("T30: ref inserts', M + '101#S2\n' + M + '101#S3\ntest("T30: ref inserts'),
    (A, """  assert.equal(run("ref", "see [two\\nlines]", "x"), undefined, "a selection with a line break is refused");
""", """  assert.equal(run("ref", "see [two\\nlines]", "x"), undefined, "a selection with a line break is refused");
  assert.equal(run("ref", "see [a `b` c]", "x"), undefined, "a selection with a backtick is refused");
  for (const label of ["", "a>b", "x".repeat(201)]) assert.equal(run("ref", "see |", label), undefined, label);
  assert.notEqual(run("ref", "see |", "x".repeat(200)), undefined, "a label of 200 characters is written");
"""),
    (A, M + '103#S1\ntest("T30: cite inserts', M + '103#S1\n' + M + '103#S2\n' + M + '103#S3\ntest("T30: cite inserts'),
    (A, """  assert.equal(run("cite", "claim |"), undefined);
""", """  assert.equal(run("cite", "claim |"), undefined);
  for (const key of ["a,b", "", "a`b", "a<b", "a>b", "a\\nb"]) assert.equal(run("cite", "claim |", key), undefined, JSON.stringify(key));
"""),
    (C, """  assert.equal(docReference("/w/a.md", "/w/x`y.md"), undefined, "a backtick cannot sit in a role");
""", """  assert.equal(docReference("/w/a.md", "/w/x`y.md"), undefined, "a backtick cannot sit in a role");
  for (const name of ["a<b", "a>b", "a\\nb", "a\\rb"]) assert.equal(docReference("/w/a.md", `/w/${name}.md`), undefined, JSON.stringify(name));
"""),
    (S, """  bibFailure?: Error;
""", """  bibFailure?: Error;
  pickFailure?: unknown;
"""),
    (S, """        pickFile: () => { state.dialogs += 1; return Promise.resolve(options.picked); },
""", """        pickFile: () => {
          state.dialogs += 1;
          return "pickFailure" in options ? Promise.reject(options.pickFailure) : Promise.resolve(options.picked);
        },
"""),
    (S, """// @tests_req SwRS-MDOKFSTUDIO-TRUST-013#S5
test("the document picker does not open for""", M + """102#S4
test("the document picker refuses a file name no role can hold and says why a dialog failed", async () => {
  const refused = (path: string) => setup({ picked: { path, local: true } as PickedFile }).ask("previewPickDocument");
  for (const name of ["x`y", "a<b", "a>b", "a\\nb"]) {
    const answer = await refused(`/ws/docs/${name}.md`);
    assert.deepEqual({ ok: answer.ok, reason: answer.reason }, { ok: false, reason: "That file name cannot be written in a {doc} link." }, name);
  }
  const drive = setup({ documentPath: "C:\\\\ws\\\\docs\\\\chapter.md", picked: { path: "D:\\\\other\\\\page.md", local: true } as PickedFile });
  assert.equal((await drive.ask("previewPickDocument")).reason, "That file name cannot be written in a {doc} link.");
  for (const [failure, reason] of [[new Error("dialog broke"), "dialog broke"], ["no display", "no display"]]) {
    const answer = await setup({ pickFailure: failure }).ask("previewPickDocument");
    assert.deepEqual({ ok: answer.ok, reason: answer.reason }, { ok: false, reason });
  }
});

// @tests_req SwRS-MDOKFSTUDIO-TRUST-013#S5
""" + M + """102#S4
test("the document picker does not open for"""),
    (T, 'test("T30: the list and pick messages carry an edit id and no other payload", () => {', M + '102#S4\ntest("T30: the list and pick messages carry an edit id and no other payload", () => {'),
    (P, """  pickHost?: (kind: string, done: (value: string | undefined) => void) => void;
} = {}) {
  const h = openFull""", """  pickHost?: (kind: string, done: (value: string | undefined) => void) => void;
  onDone?: () => void;
} = {}) {
  const h = openFull"""),
    (P, """    ...(options.pickHost ? { pickHost: options.pickHost } : {}),
  });
  h.palette = palette;
  h.root = palette.element as unknown as FakeElement;
  return h;
}

const choiceButtons""", """    ...(options.pickHost ? { pickHost: options.pickHost } : {}),
    ...(options.onDone ? { onDone: options.onDone } : {}),
  });
  h.palette = palette;
  h.root = palette.element as unknown as FakeElement;
  return h;
}

const choiceButtons"""),
    (P, """// @tests_req SwRS-MDOKFSTUDIO-TRUST-016#S9
test("T30: an empty list""", M + """100#S3
test("T30: the keys of the picker's filter and of its entries", () => {
  let done = 0;
  const h = openHost({
    value: "see ", caret: 4,
    onDone: () => { done += 1; },
    requestList: (_kind, answer) => answer({ items: ["alpha", "beta-one", "beta-two"].map((value) => ({ value, label: value })) }),
  });
  let at: FakeElement | undefined;
  let stopped = 0;
  const key = (target: FakeElement, name: string, extra: Record<string, unknown> = {}): void => {
    target.dispatch("keydown", { key: name, preventDefault: () => undefined, stopPropagation: () => { stopped += 1; }, ...extra });
  };
  const open = () => {
    button(h.root, "ref").dispatch("click", click);
    const menu = popover(h.root)!;
    const field = menu.all().find((e) => e.tagName === "input")!;
    const entries = choiceButtons(menu);
    for (const element of [field, ...entries]) element.focus = () => { at = element; };
    const type = (text: string): void => { field.value = text; field.dispatch("input"); };
    return { field, entries, type };
  };
  let list = open();
  list.type("zzz");
  key(list.field, "Enter");
  assert.equal(h.textbox.value, "see ", "no match inserts nothing");
  assert.notEqual(popover(h.root), undefined, "the list stays open");
  list.type("beta");
  key(list.field, "Enter");
  assert.equal(h.textbox.value, "see {ref}`beta-one`", "the first of the two is inserted");
  for (const modifier of [{ ctrlKey: true }, { metaKey: true }]) {
    const before = { value: h.textbox.value, done };
    key(open().field, "Enter", modifier);
    assert.equal(popover(h.root), undefined, "the list closes");
    assert.deepEqual({ value: h.textbox.value, done }, { value: before.value, done: before.done + 1 }, "the edit is finished instead");
  }
  list = open();
  key(list.field, "ArrowDown");
  assert.equal(at, list.entries[0]);
  key(list.entries[0], "ArrowDown");
  assert.equal(at, list.entries[1]);
  key(list.entries[1], "ArrowUp");
  assert.equal(at, list.entries[0]);
  key(list.entries[0], "ArrowUp");
  assert.equal(at, list.field, "up from the first entry goes back to the filter");
  for (const target of ["field", "entry"]) {
    list = open();
    const focused = h.textbox.focused;
    stopped = 0;
    key(target === "field" ? list.field : list.entries[1], "Escape");
    assert.equal(popover(h.root), undefined, "Escape closes from the " + target);
    assert.equal(h.textbox.focused, focused + 1, "the text box has the focus again");
    assert.equal(stopped, 1, "the editor does not see the key");
  }
});

// @tests_req SwRS-MDOKFSTUDIO-TRUST-016#S9
test("T30: an empty list"""),
]
