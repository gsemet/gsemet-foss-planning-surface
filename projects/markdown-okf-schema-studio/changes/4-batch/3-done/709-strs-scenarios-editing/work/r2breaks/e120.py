M = "src/page/modules/slashMenu.ts"
U = ["page/modules/slashMenu.test.js"]
BREAKS = [
    ("120-s5 resize ignored", M, 'window.addEventListener?.("resize", reposition);', "", U),
    ("120-s6 below the viewport stays", M, "(caret.bottom < 0 || caret.top > height)", "(caret.bottom < 0)", U),
    ("120-s6 above the viewport stays", M, "(caret.bottom < 0 || caret.top > height)", "(caret.top > height)", U),
]
