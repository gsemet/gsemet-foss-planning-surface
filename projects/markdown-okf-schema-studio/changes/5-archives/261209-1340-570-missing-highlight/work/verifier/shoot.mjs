// Evidence 4: screenshot of the preview of the two reported sources, Cream and Dark. Run from the CR worktree.
import { pathToFileURL } from "node:url";
const wt = process.argv[2];
const out = process.argv[3];
const imp = (p) => import(pathToFileURL(`${wt}/out/${p}`).href);
const { buildPage, launch, openPage, drawn } = await imp("test/page/chromiumPage.js");
const { postedDocumentThreads } = await imp("src/session/features/documentComments.js");
const source = `---
title: Router design
---

# Router

The daemon is the only one that talks to the
outside.

## Decisions

### D01. <!-- COMMENT:t_d8ea1760:start -->One daemon per user, thin clients around it<!-- COMMENT:t_d8ea1760:end -->

<!-- COMMENT:t_d8ea1760:thread
<comment id="c_2ffadf12" name="Ada" date="2026-12-09T09:29:45.615Z">
that means this is a central point of failure.
</comment>
-->

**Decision.** A background process per user owns the state: connections, tokens, catalog, skills.

**Rejected.** A <!-- COMMENT:t_34822abe:start -->self-contained CLI<!-- COMMENT:t_34822abe:end --> per call: it pays connection and sign-in checks on every call and needs file locks around every secret.

<!-- COMMENT:t_34822abe:thread
<comment id="c_dd9e2763" name="Ada" date="2026-12-09T09:31:47.900Z">
ok
</comment>
-->

### D02. Two agent interfaces with the same capabilities

**Decision.** The router offers a CLI and an MCP endpoint.
`;
const browser = await launch({ skip() { throw new Error("no chromium"); } });
for (const mode of ["cream", "dark"]) {
  const page = await openPage(browser, await buildPage(source));
  await page.evaluate((m) => document.documentElement.setAttribute("data-sphinx-preview-theme-mode", m), mode);
  const ready = (await page.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
  await page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
    type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
    threads: await postedDocumentThreads(source),
  });
  await page.waitForSelector("mark[data-okf-comment-thread]");
  await drawn(page);
  const marks = await page.evaluate(() => [...document.querySelectorAll("mark[data-okf-comment-thread]")].map((m) => [m.parentElement.tagName, m.textContent, getComputedStyle(m).backgroundColor]));
  console.log(mode, JSON.stringify(marks));
  await page.screenshot({ path: `${out}/comment-highlight-heading-and-bold-lead-${mode}.png` });
  await page.close();
}
await browser.close();
