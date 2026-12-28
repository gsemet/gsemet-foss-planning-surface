M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
A = "test/page/modules/editActionsColour.test.ts"
P = "test/page/modules/editPalette.test.ts"
EDITS = [
    (A, 'test("T34: color refuses a selection that straddles', M + '084#S7\ntest("T34: color refuses a selection that straddles'),
    (A, 'test("T34: color refuses a boundary inside', M + '084#S7\ntest("T34: color refuses a boundary inside'),
    (A, 'test("T34: color Remove drops one', M + '084#S6\ntest("T34: color Remove drops one'),
    (A, 'test("T34: color refuses an invalid value', M + '084#S7\ntest("T34: color refuses an invalid value'),
    (A, """'text:#c00"><script>', "text:rgb(1,2,3", "text:var(--x)", "text:#c00 !important", "sky:#c00", "#c00", ""]) {
    assert.equal(colour("color", "say [foo] now", bad), undefined, bad);
  }
""", """'text:#c00"><script>', "text:rgb(1,2,3", "text:var(--x)", "text:#c00 !important", "sky:#c00", "#c00", "",
    "text:rgb(1,\\n2,3)"]) {
    assert.equal(colour("color", "say [foo] now", bad), undefined, bad);
  }
  assert.equal(colour("color", "say [foo] now", "text:red"), 'say <span style="color:red">[foo]</span> now',
    "a named colour is in the grammar of the sanitizer");
  assert.equal(colour("color", 'a[<span style="color:#c00">b]c', "text:#00f"), undefined, "an unmatched opening tag");
  assert.equal(colour("color", "a[b</span>]c", "text:#00f"), undefined, "an unmatched closing tag");
"""),
    (A, 'test("T34: without a colour validator', M + '084#S7\ntest("T34: without a colour validator'),
    (A, 'test("T34: colorCode is available only', M + '085#S2\ntest("T34: colorCode is available only'),
    (A, """  assert.equal(probe("plain| text"), false);
""", """  assert.equal(probe("plain| text"), false);
  assert.equal(probe("a &#12|3; b"), false, "character reference");
"""),
    (P, 'test("T34: Remove unwraps the span of the open tab"', M + '084#S6\ntest("T34: Remove unwraps the span of the open tab"'),
    (P, """  byAttr(popover(h.root)!, "data-color-remove")[0]!.dispatch("click", click);
  assert.equal(h.textbox.value, "say foo now");
});
""", """  byAttr(popover(h.root)!, "data-color-remove")[0]!.dispatch("click", click);
  assert.equal(h.textbox.value, "say foo now");

  const both = openColour('say <span style="color:#c00; background-color:#ff0">foo</span> now', 52, 55);
  button(both.root, "color").dispatch("click", click);
  assert.equal(byAttr(popover(both.root)!, "data-color-tab")[0]!.getAttribute("aria-selected"), "true");
  byAttr(popover(both.root)!, "data-color-remove")[0]!.dispatch("click", click);
  assert.equal(both.textbox.value, 'say <span style="background-color:#ff0">foo</span> now');
});

""" + M + """085#S5
""" + M + """085#S6
test("T34: the open code picker stays while the caret moves inside the code and closes when it leaves", () => {
  const h = openColour("a #c00000 b", 4);
  h.palette.updateAvailability();
  button(h.root, "colorCode").dispatch("click", click);
  assert.ok(popover(h.root), "the picker is open");
  h.textbox.selectionStart = h.textbox.selectionEnd = 7;
  h.palette.updateAvailability();
  assert.ok(popover(h.root), "the caret is still in the code");
  h.textbox.selectionStart = h.textbox.selectionEnd = 11;
  h.palette.updateAvailability();
  assert.equal(popover(h.root), undefined, "the picker is closed");
  assert.equal(button(h.root, "colorCode").getAttribute("hidden"), "true");
});
"""),
]
