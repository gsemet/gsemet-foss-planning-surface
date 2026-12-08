"""Temporary, uncommitted probe for replay c7-1, applied to a throwaway worktree only.

Usage: python probe_patch.py <worktree>/test/integration/realInput/qa210Replays.ts

STUDIO_VERIFY_VARIANT picks the layout applied in the preview frame after the render:
default, font12, font18, white, dark, nofloat, nofloat18, nobeside, allbelow.
Each run logs "PROBE-APPLIED" (right after applying) and "PROBE-MEASURED" (after the checks,
passed or failed). The checks of the scenario are not edited.
"""
import sys
from pathlib import Path

path = Path(sys.argv[1])
text = path.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in text else "\n"
text = text.replace("\r\n", "\n")


def replace_once(old: str, new: str) -> None:
    global text
    if text.count(old) != 1:
        raise SystemExit(f"anchor found {text.count(old)} times: {old!r}")
    text = text.replace(old, new)


HELPERS = '''
const VERIFY_VARIANT = process.env.STUDIO_VERIFY_VARIANT ?? "default";

async function verifyApply(page: Page): Promise<void> {
  const applied = await withCurrentFrame(page, (frame) => frame.evaluate((variant) => {
    const root = document.documentElement;
    const adopt = (css: string): void => {
      const sheet = new CSSStyleSheet();
      sheet.replaceSync(css);
      document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet];
    };
    if (variant === "font12") root.style.setProperty("--studio-markdown-font-size", "12px");
    if (variant === "font18" || variant === "nofloat18") root.style.setProperty("--studio-markdown-font-size", "18px");
    if (variant === "white" || variant === "dark") root.setAttribute("data-sphinx-preview-theme-mode", variant);
    if (variant === "nofloat" || variant === "nofloat18") adopt("#sphinx-myst-preview-content::before { display: none !important; }");
    if (variant === "nobeside") adopt("#sphinx-myst-preview-content > p { margin-top: 200px !important; }");
    if (variant === "allbelow") adopt("#sphinx-myst-preview-content { padding-top: 220px !important; }");
    const main = document.getElementById("sphinx-myst-preview-content")!;
    return { variant, beforeDisplay: getComputedStyle(main, "::before").display };
  }, VERIFY_VARIANT));
  console.log(`PROBE-APPLIED ${JSON.stringify(applied)}`);
}

async function verifyLog(page: Page): Promise<void> {
  const main = "#sphinx-myst-preview-content";
  const frameValues = await withCurrentFrame(page, (frame) => frame.evaluate(() => {
    const content = document.getElementById("sphinx-myst-preview-content")!;
    const h1 = content.querySelector(":scope > h1")!;
    const p = content.querySelector(":scope > p")!;
    const bar = document.querySelector("[data-sphinx-preview-toolbar]")!.getBoundingClientRect();
    const lines = (element: Element): number[][] => {
      const range = document.createRange();
      range.selectNodeContents(element);
      return [...range.getClientRects()].filter((r) => r.width > 0 && r.height > 0)
        .map((r) => [r.left, r.top, r.right, r.bottom].map(Math.round));
    };
    const before = getComputedStyle(content, "::before");
    return {
      innerWidth: window.innerWidth,
      themeMode: document.documentElement.getAttribute("data-sphinx-preview-theme-mode"),
      background: getComputedStyle(document.body).backgroundColor,
      h1FontSize: getComputedStyle(h1).fontSize,
      pFontSize: getComputedStyle(p).fontSize,
      beforeDisplay: before.display,
      beforeSize: `${before.width} x ${before.height}`,
      bar: { left: Math.round(bar.left), bottom: bar.bottom, height: bar.height },
      h1Height: h1.getBoundingClientRect().height,
      h1Lines: lines(h1),
      pTop: p.getBoundingClientRect().top,
      pFirstLines: lines(p).slice(0, 2),
      oldCheckBesideToolbar: p.getBoundingClientRect().top < bar.bottom,
    };
  }));
  const h1 = await linesUnderToolbar(page, `${main} > h1`);
  const p = await linesUnderToolbar(page, `${main} > p`);
  const narrows = await floatNarrows(page, `${main} > h1`);
  console.log(`PROBE-MEASURED ${VERIFY_VARIANT} ${JSON.stringify({ ...frameValues, h1, p, floatNarrowsH1: narrows })}`);
}

// @tests_req SwRS-MDOKFSTUDIO-LAYOUT-043#S1
'''

replace_once("\n// @tests_req SwRS-MDOKFSTUDIO-LAYOUT-043#S1\n", HELPERS)

replace_once(
    '      const initial = await toolbarState(page);\n      try {\n        if (initial === "expanded")',
    '      await verifyApply(page);\n      const initial = await toolbarState(page);\n      try {\n        if (initial === "expanded")',
)
replace_once(
    "        const floor = await unrolledToolbarFloor(page);\n",
    "        const floor = await unrolledToolbarFloor(page);\n        console.log(`PROBE-FLOOR ${VERIFY_VARIANT} ${floor}`);\n",
)
replace_once(
    '        await waitFor("the first heading and paragraph to wrap around the unrolled toolbar"',
    '        try {\n        await waitFor("the first heading and paragraph to wrap around the unrolled toolbar"',
)
replace_once(
    "            || ((await linesUnderToolbar(page, `${main} > h1`)).firstLineBeside && await floatNarrows(page, `${main} > h1`)));\n",
    "            || ((await linesUnderToolbar(page, `${main} > h1`)).firstLineBeside && await floatNarrows(page, `${main} > h1`)));\n"
    "        } finally {\n          await verifyLog(page);\n        }\n",
)

path.write_bytes(text.replace("\n", newline).encode("utf-8"))
print("patched", path)
