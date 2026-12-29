P = "test/page/modules/editPalette.test.ts"
EDITS = [
    (P, """  const open = () => {
    button(h.root, "ref").dispatch("click", click);""", """  const open = () => {
    h.palette.closePopover();
    button(h.root, "ref").dispatch("click", click);"""),
    (P, "const before = { value: h.textbox.value, done };", "const before: { value: string; done: number } = { value: h.textbox.value, done };"),
]
