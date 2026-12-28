T = ["page/runtimePaletteActions.test.js", "page/modules/figureDirective.test.js", "page/modules/editActions.test.js"]
BREAKS = [
    ("105-s5 caption not selected", "src/page/modules/figurePanel.ts",
     'if (typeof caption.select === "function") caption.select();', "", T),
    ("105-s7 Edit figure uses the caret", "src/page/features/editorChrome.ts",
     "first ? undefined : Number(control.selectionStart)", "Number(control.selectionStart)", T),
    ("105-s7 104-s5 outer figure wins", "src/page/modules/figureDirective.ts",
     "if (!found || (start >= found.start && end <= found.end)) found", "if (!found) found", T),
    ("104-s3 angle brackets", "src/page/modules/blockEditActions.ts",
     'colons + "{figure} " + picked + "\\n:alt: "', 'colons + "{figure} " + (picked.includes(" ") ? "<" + picked + ">" : picked) + "\\n:alt: "', T),
    ("106-s5 alt and width kept when empty", "src/page/modules/figureDirective.ts",
     'if (known && option.value === "") continue;', 'if (known && option.value === "" && option.name !== "width" && option.name !== "alt") continue;', T),
    ("106-s6 legend dropped when both edited", "src/page/modules/figureDirective.ts",
     ': model.caption + (model.legend !== "" ? "\\n\\n" + model.legend : "");', ': model.caption + (model.legend !== "" && model.caption === model.originalCaption ? "\\n\\n" + model.legend : "");', T),
    ("106-s4 unchanged option rewritten", "src/page/modules/figureDirective.ts",
     "lines.push(option.raw ?? \":\" + option.name + \": \" + option.value);", "lines.push(\":\" + option.name + \": \" + option.value);", T),
]
