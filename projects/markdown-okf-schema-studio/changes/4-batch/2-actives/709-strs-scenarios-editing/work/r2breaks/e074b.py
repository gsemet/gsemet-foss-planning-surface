BREAKS = [
    ("074-s1 toc marker lower-cased", "src/page/modules/blockEditActions.ts", 'const marker = "[TOC]";', 'const marker = "[toc]";', ["page/modules/slashMenu.test.js"]),
    ("074-s1 toc glued to the paragraph", "src/page/modules/blockEditActions.ts", "return insertBlockAt({ ...ctx, selectionStart: lastEnd, selectionEnd: lastEnd }, marker, marker.length, 0);", 'return { start: lastEnd, end: lastEnd, text: marker, selectionStart: lastEnd + marker.length, selectionEnd: lastEnd + marker.length };', ["page/modules/slashMenu.test.js"]),
]
