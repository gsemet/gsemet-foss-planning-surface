// Verifier probe of the Copilot canvas in Chromium, on the build of the worktree given as argv[2].
const path = require("node:path");
const fs = require("node:fs/promises");
const root = path.resolve(process.argv[2]);
const scratch = path.resolve(process.argv[3]);
const req = (p) => require(path.join(root, p));
const { chromium } = req("node_modules/playwright-core");
const { CanvasDocument } = req("out/src/node-services/copilotCanvas/document.js");
const { CanvasFiles } = req("out/src/node-services/copilotCanvas/files.js");
const { startCanvasServer } = req("out/src/node-services/copilotCanvas/server.js");

const TEXT = "# Canvas notes\n\nAlpha paragraph.\n\nBravo paragraph.\n\nCharlie paragraph.\n";
const BOX = "[data-okf-comment-compose-input]";
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function fixture(browser, name) {
  const dir = path.join(scratch, `canvas-${name}`);
  await fs.rm(dir, { recursive: true, force: true });
  await fs.mkdir(path.join(dir, "workspace"), { recursive: true });
  const file = path.join(dir, "workspace", "doc.md");
  await fs.writeFile(file, TEXT);
  const sent = [];
  const model = await CanvasDocument.open(await CanvasFiles.open(path.join(dir, "workspace"), "doc.md"), path.join(dir, "session"), async (m) => { sent.push(m); });
  model.instanceId = "probe";
  const server = await startCanvasServer(model, path.join(root, "com.github.copilot/extensions/markdown-studio/build/assets"), "Reviewer");
  const page = await browser.newPage({ viewport: { width: 1200, height: 800 }, colorScheme: "dark" });
  await page.goto(server.url);
  await page.waitForSelector("#studio iframe");
  const frame = page.frames().find((f) => f.parentFrame() === page.mainFrame());
  await frame.waitForSelector("h1:has-text('Canvas notes')");
  await page.waitForFunction(() => document.getElementById("status").hidden);
  return { dir, file, sent, server, page, frame, model };
}

async function compose(frame, passage, body) {
  await frame.evaluate((wanted) => {
    const element = [...document.querySelectorAll("p, h1")].find((e) => e.textContent === wanted);
    const range = document.createRange();
    range.selectNodeContents(element);
    getSelection().removeAllRanges();
    getSelection().addRange(range);
  }, passage);
  await frame.click("[data-okf-comment-create]");
  await frame.fill(BOX, body);
}

async function save(f) {
  const answered = f.page.waitForResponse((r) => r.url().endsWith("/save"), { timeout: 20000 });
  await f.frame.click("[data-okf-comment-compose-save]");
  return (await answered).status();
}

const status = (page) => page.evaluate(() => ({ status: document.getElementById("status").textContent, draft: !!document.getElementById("draft") && !document.getElementById("draft").hidden }));
const marks = (disk) => [...disk.matchAll(/<!-- COMMENT:t_\w+:start -->\n?([\s\S]*?)\n?<!-- COMMENT:t_\w+:end -->/g)].map((m) => m[1]);

(async () => {
  const browser = await chromium.launch();
  const only = process.argv[4];
  // 1. Copilot writes just before the save; then a second save before the screen shows it.
  {
    const f = await fixture(browser, "before-save");
    await f.page.check("#notifications").catch(() => undefined);
    await pause(1500);
    let release;
    const unseen = new Promise((r) => { release = r; });
    await f.page.route("**/state", async (route) => { await unseen; await route.continue(); });
    await f.page.route("**/save", async (route) => {
      await fs.writeFile(f.file, (await fs.readFile(f.file, "utf8")).replace("Alpha paragraph.", "Copilot rewrote alpha."));
      await route.continue();
    }, { times: 1 });
    await compose(f.frame, "Bravo paragraph.", "First remark.");
    console.log("1. save status", await save(f), JSON.stringify(await status(f.page)));
    await pause(1500);
    let disk = await fs.readFile(f.file, "utf8");
    console.log("   copilot kept:", disk.includes("Copilot rewrote alpha."), "| writer kept:", disk.includes("First remark."), "| marks:", JSON.stringify(marks(disk)), "| notifications:", f.sent.length);
    const stale = await f.frame.evaluate(() => document.body.textContent.includes("Alpha paragraph."));
    console.log("   screen still shows the old text:", stale);
    if (await f.frame.locator(BOX).count() === 0) {
      await compose(f.frame, "Charlie paragraph.", "Second remark.");
      console.log("   second save status", await save(f));
      await pause(1500);
      disk = await fs.readFile(f.file, "utf8");
      console.log("   after second: copilot kept:", disk.includes("Copilot rewrote alpha."), "| both remarks:", disk.includes("First remark.") && disk.includes("Second remark."), "| notifications:", f.sent.length, JSON.stringify(await status(f.page)));
    }
    release();
    await pause(2500);
    console.log("   screen after refresh shows Copilot:", await f.frame.evaluate(() => document.body.textContent.includes("Copilot rewrote alpha.")));
    await f.page.close(); await f.server.close();
  }
  // 2. Same line changed: draft, pause, file untouched.
  {
    const f = await fixture(browser, "same-line");
    let written;
    await f.page.route("**/state", () => undefined);
    await f.page.route("**/save", async (route) => {
      written = (await fs.readFile(f.file, "utf8")).replace("Bravo paragraph.", "Bravo rewritten by Copilot.");
      await fs.writeFile(f.file, written);
      await route.continue();
    }, { times: 1 });
    await compose(f.frame, "Bravo paragraph.", "On the same line.");
    const code = await save(f);
    await pause(1500);
    console.log("2. save status", code, JSON.stringify(await status(f.page)), "| file untouched:", await fs.readFile(f.file, "utf8") === written, "| notifications:", f.sent.length);
    await f.page.unrouteAll({ behavior: "ignoreErrors" });
    await f.page.close(); await f.server.close();
  }
  // 3. Copilot writes while the box is open and the canvas refreshes it (setText), then Save.
  {
    const f = await fixture(browser, "while-open");
    await compose(f.frame, "Bravo paragraph.", "Typed while Copilot writes.");
    await fs.writeFile(f.file, TEXT.replace("# Canvas notes\n\n", "# Canvas notes\n\nA line from Copilot.\n\n"));
    await f.frame.waitForSelector("p:has-text('A line from Copilot.')", { timeout: 20000 });
    await pause(1000);
    const kept = await f.frame.locator(BOX).count() === 1 ? await f.frame.locator(BOX).inputValue() : "<box absent>";
    console.log("3. box after the refresh:", JSON.stringify(kept));
    console.log("   save status", await save(f).catch((e) => `no save request (${e.message.split("\n")[0]})`));
    await pause(1500);
    const disk = await fs.readFile(f.file, "utf8");
    console.log("   copilot kept:", disk.includes("A line from Copilot."), "| marks:", JSON.stringify(marks(disk)), "| remark:", disk.includes("Typed while Copilot writes."), JSON.stringify(await status(f.page)));
    const alert = await f.frame.locator("[data-okf-comment-error]").count() ? await f.frame.locator("[data-okf-comment-error]").textContent() : "<none>";
    console.log("   box alert:", alert);
    await f.page.close(); await f.server.close();
  }
  // 4. Copilot replies just before the writer's reply is saved: both replies kept, one notification each save.
  {
    const f = await fixture(browser, "replies");
    await f.page.check("#notifications").catch(() => undefined);
    await pause(1500);
    await compose(f.frame, "Bravo paragraph.", "Root remark.");
    await save(f);
    await f.frame.waitForSelector("mark[data-okf-comment-thread]");
    const disk0 = await fs.readFile(f.file, "utf8");
    const [, threadId] = disk0.match(/COMMENT:(t_\w+):start/);
    const commentId = disk0.match(/"id":\s*"(c_\w+)"|(c_[0-9a-zA-Z_-]+)/);
    console.log("4. thread", threadId, "comment", commentId && (commentId[1] || commentId[2]), "| notifications:", f.sent.length);
    await f.frame.click("mark[data-okf-comment-thread]");
    await f.frame.fill("[data-okf-comment-reply-input]", "Writer reply.");
    await f.page.route("**/state", () => undefined);
    await f.page.route("**/save", async (route) => {
      await f.model.serial(() => f.model.reply(threadId, commentId[1] || commentId[2], "Copilot reply."));
      await route.continue();
    }, { times: 1 });
    const answered = f.page.waitForResponse((r) => r.url().endsWith("/save"), { timeout: 20000 });
    await f.frame.click("[data-okf-comment-reply-send]");
    console.log("   reply save status", (await answered).status(), JSON.stringify(await status(f.page)));
    await pause(1500);
    const disk = await fs.readFile(f.file, "utf8");
    console.log("   both replies kept:", disk.includes("Copilot reply.") && disk.includes("Writer reply."), "| notifications:", f.sent.length);
    await f.page.unrouteAll({ behavior: "ignoreErrors" });
    await f.page.close(); await f.server.close();
  }
  void only;
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
