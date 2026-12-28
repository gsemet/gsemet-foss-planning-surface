F = "src/page/features/rawCopy.ts"
T = ["page/runtimeRawCopy.test"]
BREAKS = [
    ("055S2-old-side", F, 'if (side?.getAttribute("data-okf-sbs-side") !== "current" || !copy', 'if (!copy', T),
    ("055S2-chrome", F, 'return isChromeProbe(probe) || probe.hasClass("katex-mathml")', 'return probe.hasClass("katex-mathml")', T),
    ("055S2-outside", F, 'if (!range.intersectsNode(content) || inNativeSurface', 'if (inNativeSurface', T),
    ("060S2", F, "if (text === undefined || !content || !event.clipboardData) return;",
     "if (!event.clipboardData) event.preventDefault();\n    if (text === undefined || !content || !event.clipboardData) return;", T),
]
