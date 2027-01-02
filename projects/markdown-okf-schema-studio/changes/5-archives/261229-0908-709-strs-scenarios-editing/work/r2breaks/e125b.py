C = "src/page/features/editorChrome.ts"
TAIL = '''    edit.linkPanel = panel;
    edit.closeLinkPanel = closePanel;
    const textTopBefore = control.getBoundingClientRect?.().top;
    edit.element.insertBefore(panel.element, control);'''
# The same four lines end each of the panel openers: the one of the directive forms is named by its onCancel block.
HEAD = '''      isInsideFrame: (node) => frameContains(edit, node as Node | null | undefined),
    });
'''
import pathlib, sys
src = pathlib.Path(sys.argv[1], C).read_text(encoding="utf-8")
at = src.index('title: card ? "Insert card" : "Insert grid"')
end = src.index("edit.element.insertBefore(panel.element, control);", at) + len("edit.element.insertBefore(panel.element, control);")
old = src[at:end]
BREAKS = [("125-s1 panel after the text", C, old, old.replace("edit.element.insertBefore(panel.element, control);", "edit.element.appendChild(panel.element);"), ["page/runtimePaletteActions.test.js"])]
