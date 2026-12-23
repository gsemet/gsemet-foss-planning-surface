/**
 * CR 675, Change Specification section 4: a run, not a kept test. Each of the three scrolls is made in
 * the frame that lays a height change out (a paragraph above the reader hidden), beside the same scroll
 * with no change; where the page rests is printed.
 */
import { test } from "node:test";

import type { Browser, Page } from "playwright-core";

import { TIMEOUT_MS, buildPage, drawn, launch, openPage } from "./chromiumPage";
import { BROWSER_ARGS, atRest } from "./scrollProbe";

interface Posted {
  type: string;
  documentId?: string;
  revision?: number;
  requestId?: number;
  editId?: string;
}

const paragraphs = (from: number, to: number): string =>
  Array.from({ length: to - from + 1 }, (_, offset) => `Paragraph ${from + offset} of the document.`).join("\n\n");

const CODE = Array.from({ length: 60 }, (_, index) => `line ${index + 1}`).join("\n");
const ROWS = Array.from({ length: 6 }, (_, index) => `| row ${index + 1} | value ${index + 1} |`).join("\n");
const DOC = `# Title\n\n${paragraphs(1, 40)}\n\n| Name | Value |\n| --- | --- |\n${ROWS}\n\n${paragraphs(41, 60)}\n\n\`\`\`text\n${CODE}\n\`\`\`\n\n${
  paragraphs(61, 100)}\n`;

const posted = (page: Page): Promise<Posted[]> => page.evaluate(() => (window as unknown as { __posted: Posted[] }).__posted);

/** Scrolls so the element is `at` px from the top of the window, and lets the page settle. */
async function place(page: Page, selector: string, at: number): Promise<void> {
  await page.evaluate(([query, top]) => {
    window.scrollTo({ top: window.scrollY + document.querySelector(query as string)!.getBoundingClientRect().top - (top as number), behavior: "instant" });
  }, [selector, at] as const);
  await atRest(page);
}

/** Marks the first element of `selector` whose text starts with `text`. */
const mark = (page: Page, selector: string, text: string): Promise<void> => page.evaluate(([query, start]) => {
  Array.from(document.querySelectorAll(query)).find((element) => element.textContent!.trim().startsWith(start))!.setAttribute("data-probe", "");
}, [selector, text] as const);

/** The source reply of the host for the last editor asked, as a message event body. */
async function sourceReply(page: Page, originalText: string): Promise<Record<string, unknown>> {
  await page.waitForFunction(() => (window as unknown as { __posted: Posted[] }).__posted
    .some((message) => message.type === "previewEditOpen"), undefined, { timeout: TIMEOUT_MS });
  const open = (await posted(page)).filter((message) => message.type === "previewEditOpen").at(-1)!;
  return { type: "previewEditSource", documentId: open.documentId, revision: open.revision, requestId: open.requestId,
    editId: open.editId, originalText };
}

type Action = { kind: "escape" } | { kind: "source"; data: Record<string, unknown> } | { kind: "caret" };

/** Runs the action, with `change` in the frame that lays out a hidden paragraph; answers the height lost. */
const act = (page: Page, change: boolean, action: Action): Promise<number> => page.evaluate(([hide, what]) => new Promise<number>((resolve) => {
  const run = (): void => {
    if (what.kind === "escape") {
      const textarea = document.querySelector("textarea")!;
      textarea.focus({ preventScroll: true });
      textarea.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true, cancelable: true }));
    } else if (what.kind === "source") {
      window.dispatchEvent(new MessageEvent("message", { data: what.data }));
    } else {
      const textarea = document.querySelector("textarea")!;
      textarea.focus({ preventScroll: true });
      textarea.setSelectionRange(0, 0);
      textarea.dispatchEvent(new KeyboardEvent("keyup", { key: "ArrowUp", bubbles: true }));
    }
  };
  if (!hide) {
    requestAnimationFrame(() => { run(); resolve(0); });
    return;
  }
  const content = document.querySelector("#sphinx-myst-preview-content")!;
  const target = Array.from(content.querySelectorAll<HTMLElement>("p")).filter((p) => p.getBoundingClientRect().bottom < -100).pop()!;
  const before = document.documentElement.scrollHeight;
  const observer = new ResizeObserver(() => {
    observer.disconnect();
    const lost = before - document.documentElement.scrollHeight;
    run();
    resolve(lost);
  });
  observer.observe(content);
  requestAnimationFrame(() => { target.hidden = true; });
}), [change, action] as const);

const round = (value: number): number => Math.round(value * 10) / 10;

async function closeEditor(browser: Browser, pagePath: string, change: boolean): Promise<string> {
  const page = await openPage(browser, pagePath);
  await mark(page, "#sphinx-myst-preview-content p", "Paragraph 50 ");
  await place(page, "[data-probe]", 300);
  await page.click("[data-sphinx-preview-edit-toggle]");
  await page.click("[data-probe]");
  const data = await sourceReply(page, "Paragraph 50 of the document.\n");
  await page.evaluate((body) => { window.dispatchEvent(new MessageEvent("message", { data: body })); }, data);
  await page.waitForSelector("textarea");
  await atRest(page);
  const before = await page.evaluate(() => document.querySelector("textarea")!.getBoundingClientRect().top);
  const y = await page.evaluate(() => window.scrollY);
  const lost = await act(page, change, { kind: "escape" });
  const rest = await atRest(page);
  await drawn(page);
  const after = await page.evaluate(() => document.querySelector("[data-probe]")!.getBoundingClientRect().top);
  const open = await page.evaluate(() => Boolean(document.querySelector("textarea")));
  await page.close();
  return `lost ${lost} px; editor open after: ${open}; scroll ${y} to ${rest}; editor text box top ${round(before)}, rendered paragraph top after close ${round(after)} (moved ${round(after - before)})`;
}

async function tableToolbar(browser: Browser, pagePath: string, change: boolean, headerAt: number): Promise<string> {
  const page = await openPage(browser, pagePath);
  await mark(page, "#sphinx-myst-preview-content td", "row 1");
  await place(page, "#sphinx-myst-preview-content table", headerAt);
  await page.click("[data-sphinx-preview-edit-toggle]");
  await atRest(page);
  await page.click("[data-probe]");
  const data = await sourceReply(page, `| Name | Value |\n| --- | --- |\n${ROWS}\n`);
  const y = await page.evaluate(() => window.scrollY);
  const lost = await act(page, change, { kind: "source", data });
  const rest = await atRest(page);
  await drawn(page);
  const found = await page.evaluate(() => {
    const bar = document.querySelector("[class*='table-toolbar'], [class*='table-menu'], [class*='table-palette']")
      ?? document.querySelector("[aria-label*='Table' i][role='toolbar']");
    const cell = document.querySelector("[data-sphinx-preview-table-cell-selected]");
    const band = document.querySelector("[data-sphinx-preview-sticky-headings]") as HTMLElement | null;
    return {
      bar: bar?.getBoundingClientRect().toJSON(), barClass: bar?.className, cell: cell?.getBoundingClientRect().toJSON(),
      band: band && !band.hidden ? band.getBoundingClientRect().bottom : 0, viewport: window.innerHeight,
    };
  });
  await page.close();
  return `header at ${headerAt}; lost ${lost} px; scroll ${y} to ${rest}; toolbar (${found.barClass}) top ${round(found.bar?.top)} bottom ${
    round(found.bar?.bottom)}, sticky band bottom ${round(found.band)}; selected cell ${round(found.cell?.top)} to ${round(found.cell?.bottom)} of ${found.viewport}`;
}

async function caretUnderPalette(browser: Browser, pagePath: string, change: boolean): Promise<string> {
  const page = await openPage(browser, pagePath);
  await mark(page, "#sphinx-myst-preview-content pre", "line 1");
  await place(page, "[data-probe]", 200);
  await page.click("[data-sphinx-preview-edit-toggle]");
  await atRest(page);
  await page.click("[data-probe]");
  const data = await sourceReply(page, `\`\`\`text\n${CODE}\n\`\`\`\n`);
  await page.evaluate((body) => { window.dispatchEvent(new MessageEvent("message", { data: body })); }, data);
  await page.waitForSelector("textarea");
  await atRest(page);
  // The caret at the end, the first lines scrolled under the palette.
  await page.evaluate(() => {
    const textarea = document.querySelector("textarea")!;
    textarea.setSelectionRange(textarea.value.length, textarea.value.length);
    window.scrollTo({ top: window.scrollY + textarea.getBoundingClientRect().top + 200, behavior: "instant" });
  });
  await atRest(page);
  const y = await page.evaluate(() => window.scrollY);
  const lost = await act(page, change, { kind: "caret" });
  const rest = await atRest(page);
  await drawn(page);
  const found = await page.evaluate(() => {
    const textarea = document.querySelector("textarea")!;
    const style = getComputedStyle(textarea);
    const line = textarea.getBoundingClientRect().top + Number.parseFloat(style.paddingTop) + Number.parseFloat(style.borderTopWidth);
    const palette = textarea.closest("[data-sphinx-preview-block-editor-host]")?.firstElementChild;
    return { line, height: Number.parseFloat(style.lineHeight), palette: palette?.getBoundingClientRect().toJSON(), viewport: window.innerHeight };
  });
  await page.close();
  return `lost ${lost} px; scroll ${y} to ${rest}; caret line ${round(found.line)} to ${round(found.line + found.height)}, palette ${
    round(found.palette?.top)} to ${round(found.palette?.bottom)}, window ${found.viewport}`;
}

test("section 4 runs", { timeout: 300_000 }, async (t) => {
  const pagePath = await buildPage(DOC);
  const browser = await launch(t, BROWSER_ARGS);
  if (!browser) return;
  try {
    for (const change of [false, true]) {
      const name = change ? "height change " : "control       ";
      console.log(`RUN close  ${name}: ${await closeEditor(browser, pagePath, change)}`);
      console.log(`RUN table  ${name}: ${await tableToolbar(browser, pagePath, change, 40)}`);
      console.log(`RUN table  ${name}: ${await tableToolbar(browser, pagePath, change, 80)}`);
      console.log(`RUN caret  ${name}: ${await caretUnderPalette(browser, pagePath, change)}`);
    }
  } finally {
    await browser.close();
  }
});
