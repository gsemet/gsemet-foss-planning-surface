BREAKS = [
  ("line-number-kept", "src/page/features/rawCopy.ts", 'element.removeAttribute("data-line-number");', '', ["page/rawCopyChromeInChromium.test.ts"]),
  ("button-kept", "src/page/features/rawCopy.ts", '(!card && isPageChrome(probeOf(element)))', '(!card && element.tagName !== "BUTTON" && isPageChrome(probeOf(element)))', ["page/rawCopyChromeInChromium.test.ts"]),
  ("hidden-math-kept", "src/page/features/rawCopy.ts", '|| probe.hasClass("katex-mathml")', '', ["page/rawCopyChromeInChromium.test.ts"]),
]
