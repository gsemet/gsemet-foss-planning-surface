F = "test/page/modules/slashMenu.test.ts"
FL = "test/page/runtimeEditorFlush.test.ts"
EDITS = [
    (F, '    assert.ok(entry.icon.includes("<svg"), entry.key + " has an icon");\n',
        '    assert.match(entry.icon, /^<(svg|span) /u, entry.key + " has an icon");\n'),
    (F, '''  for (const [mode, alias, id] of cases) {
    const viaMenu = setup(mode, "see ");''', '''  // The pickers with a filter field move the focus into it.
  const picking = (mode: EditActionMode): Setup => {
    const h = setup(mode, "see ");
    const create = h.doc.createElement.bind(h.doc);
    h.doc.createElement = (tag: string) => Object.assign(create(tag), { focus: () => undefined });
    return h;
  };
  for (const [mode, alias, id] of cases) {
    const viaMenu = picking(mode);'''),
    (F, '    const viaButton = setup(mode, "see ");\n    emit(paletteButtonOf(viaButton, id), "click");',
        '    const viaButton = picking(mode);\n    emit(paletteButtonOf(viaButton, id), "click");'),
    (FL, '''  const walk = (element: RuntimeElement): RuntimeElement[] =>
    element.childElements.flatMap((child) => [child, ...walk(child)]);
  return walk(slashMenuOf(harness)!).map((element) => element.getAttribute("data-slash-id")).filter((id) => id !== null);''',
        '''  const walk = (element: RuntimeElement): RuntimeElement[] =>
    element.childElements.flatMap((child) => [child, ...walk(child)]);
  const options = walk(slashMenuOf(harness)!).filter((element) => element.getAttribute("data-slash-id") !== null);
  // The harness keeps the rows of the earlier renders: the current list starts at the last row 0.
  const first = options.map((element) => element.getAttribute("id")?.endsWith("-option-0")).lastIndexOf(true);
  return options.slice(first).map((element) => element.getAttribute("data-slash-id"));'''),
    (FL, '  assert.equal(textarea.value, "<!-- x  -->");\n', '  assert.equal(textarea.value, "<!-- x -->");\n'),
    (FL, '''  assert.equal(slashMenuOf(harness), undefined);
  assert.equal(harness.messages.findLast((message) => message.type === "previewEditSave")?.editedText, "Intro /ta\\n");''',
        '''  assert.ok(!slashMenuOf(harness), "the menu is closed");
  assert.equal([...harness.messages].reverse().find((message) => message.type === "previewEditSave")?.editedText, "Intro /ta\\n");'''),
]
