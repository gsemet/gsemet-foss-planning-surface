A = ["page/modules/editActions.test.js"]
Q = ["page/modules/paletteReq.requirements.test.js"]
P = "src/page/modules/editPalettePopovers.ts"
BREAKS = [
    ("098-s2-selection", "src/page/modules/blockEditActions.ts", '      selectionEnd: ctx.selectionStart + 1 + text.length,', '      selectionEnd: ctx.selectionStart + 2 + text.length,', A),
    ("100-s1-name", P, 'field.setAttribute("aria-label", "Filter " + action.label.toLowerCase());\n  field.setAttribute("placeholder", "Filter");\n  field.setAttribute("data-choice-filter"',
     'field.setAttribute("aria-label", "Filter");\n  field.setAttribute("placeholder", "Filter");\n  field.setAttribute("data-choice-filter"', Q),
    ("100-s1-detail", P, 'button.textContent = item.detail ? item.label + " \\u2014 " + item.detail : item.label;',
     'button.textContent = item.label;', Q),
    ("100-s1-unavailable", P, 'note.textContent = "The list is not available here.";', 'note.textContent = "";', Q),
    ("100-s2-words", P, "if (words.every((word) => entry.text.includes(word))) entry.button",
     "if (words.some((word) => entry.text.includes(word)) || words.length === 0) entry.button", Q),
    ("100-s2-label", P, 'text: (item.value + " " + (item.detail ?? "")).toLowerCase()',
     'text: (item.value + " " + item.label + " " + (item.detail ?? "")).toLowerCase()', Q),
    ("100-s4-empty", P, '"No citation key found in the workspace .bib files."', '"No label found. Add one with the Label button."', Q),
    ("100-s4-late", P, "if (openMenu() !== menu) return;\n    note.remove();", "note.remove();", Q),
]
