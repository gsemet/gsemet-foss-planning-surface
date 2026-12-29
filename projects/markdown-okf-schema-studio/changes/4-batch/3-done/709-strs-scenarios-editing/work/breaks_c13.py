S = "src/page/modules/editActions.ts"
A = "page/modules/editActions.test"
BREAKS = [
    ("088S2 physical code wins for Latin letters", S, "      if (latinLetter && letterShortcut) continue;\n", "      if (latinLetter && letterShortcut && action.id !== \"link\") continue;\n", [A]),
    ("088S2 no physical fallback for Link", S, "&& shortcut.codes.includes(event.code)) return action;",
     "&& shortcut.codes.includes(event.code) && action.id !== \"link\") return action;", [A]),
]
