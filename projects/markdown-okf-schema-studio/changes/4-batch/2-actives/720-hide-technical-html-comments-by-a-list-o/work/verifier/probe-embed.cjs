// Verifier probe of the real flow of the embedded Studio (C13, C19, C22-C25): the sample application
// built at the head, its own serve.mjs, Chromium. Starts its own server and browser and stops both.
// Run: node probe-embed.cjs <worktree> <screenshot folder>
const path = require("node:path");
const fs = require("node:fs");
const { spawn } = require("node:child_process");

const root = path.resolve(process.argv[2]);
const shots = path.resolve(process.argv[3]);
const { chromium } = require(path.join(root, "node_modules/playwright-core"));
const sample = path.join(root, "out/embed/sample");

const DOC = [
  "# Comments of a tool", "", "<!-- markspec:begin table -->", "", "A paragraph between the markers.", "",
  "<!-- markspec:end -->", "", "<!-- markspec:end-list -->", "", "<!-- a note for the reviewer -->", "",
  "<!-- TODO: cite the source -->", "", "The last paragraph <!-- markspec:inline --> ends here.", "",
].join("\n");
// The same layout with built-in tool comments in place of the markers.
const TOOLS = DOC.replace("<!-- markspec:begin table -->", "<!-- toc -->").replace("<!-- markspec:end -->", "<!-- /toc -->")
  .replace("<!-- markspec:end-list -->", "<!-- toc -->").replace("<!-- markspec:inline -->", "<!-- toc -->");
const TEXTBOX = "textarea[aria-label='Raw Markdown block']";
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const report = (label, value) => console.log(label.padEnd(62), typeof value === "string" ? value : JSON.stringify(value));

async function main() {
  fs.mkdirSync(shots, { recursive: true });
  const server = spawn(process.execPath, [path.join(sample, "serve.mjs"), "--dir", path.join(sample, "dist"), "--fixtures", path.join(sample, "fixtures")], { stdio: ["ignore", "pipe", "inherit"] });
  const origins = await new Promise((resolve) => server.stdout.once("data", (chunk) => resolve(JSON.parse(String(chunk).split("\n")[0]))));
  const browser = await chromium.launch();
  const problems = [];
  try {
    const open = async (query) => {
      const context = await browser.newContext({ viewport: { width: 1500, height: 900 } });
      const page = await context.newPage();
      page.on("pageerror", (error) => problems.push(`pageerror: ${error.message}`));
      page.on("console", (m) => { if (m.type() === "error" && !/style-src|unload/.test(m.text())) problems.push(m.text()); });
      await page.goto(`${origins.app}/?assets=${encodeURIComponent(origins.assets)}${query}`);
      await page.waitForFunction(() => window.__sample !== undefined);
      await page.selectOption("#document", "comments.md");
      return page;
    };
    const frameOf = async (page, id = "a") => (await (await page.waitForSelector(`#studio-${id} iframe`)).contentFrame());
    const create = async (page, id = "a") => {
      await page.click(id === "a" ? "#create" : "#create-second");
      const frame = await frameOf(page, id);
      await frame.waitForSelector("h1");
      await page.waitForFunction((wanted) => window.__sample.log.some((e) => e.kind === "created" && e.summary === wanted), id);
      return frame;
    };
    const state = (frame) => frame.evaluate(() => [...document.querySelectorAll(".okf-comment")].map((w) => w.querySelector(".okf-chip").title));
    const waitChips = async (frame, count) => {
      try {
        await frame.waitForFunction((n) => document.querySelectorAll(".okf-comment").length === n, count, { timeout: 15000 });
      } catch {
        report("!! chip count not reached, wanted " + count, await state(frame));
        process.exitCode = 1;
      }
      await pause(300);
      return (await state(frame)).length;
    };
    const setText = async (page, text, id = "a") => {
      await page.evaluate(([t, name]) => window.__sample.instance(name).setText(t), [text, id]);
    };
    const setList = (page, expression, id = "a") => page.evaluate(([code, name]) => {
      try {
        const returned = window.__sample.instance(name).setHiddenComments(eval(code));
        return returned === undefined ? "returned undefined" : "returned a value";
      } catch (error) { return `threw ${error}`; }
    }, [expression, id]);
    const layout = (frame) => frame.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content h1, #sphinx-myst-preview-content p")]
      .map((e) => `${e.tagName} ${Math.round(e.getBoundingClientRect().top)} ${Math.round(e.getBoundingClientRect().height)}`));
    const changes = (page) => page.evaluate(() => window.__sample.log.filter((e) => e.kind === "change").map((e) => e.text));
    const watch = (frame) => frame.evaluate(() => {
      window.__vfSame = true;
      window.__vfMutations = 0;
      new MutationObserver((list) => { window.__vfMutations += list.length; })
        .observe(document.getElementById("sphinx-myst-preview-content"), { childList: true, subtree: true });
    });
    const probe = (frame) => frame.evaluate(() => ({ samePage: window.__vfSame === true, mutations: window.__vfMutations }));

    console.log("== A. no list at creation (C19, C22)");
    const none = await open("");
    let frame = await create(none);
    report("comments.md fixture, chip titles", await state(frame));
    await setText(none, DOC);
    await waitChips(frame, 6);
    report("probe document, chip titles", await state(frame));
    await none.screenshot({ path: path.join(shots, "embed-1-no-list.png") });

    console.log("== B. list markspec: at creation (C19, C22)");
    const listed = await open("&hiddenComments=markspec%3A");
    const lframe = await create(listed);
    report("comments.md fixture, chip titles", await state(lframe));
    await setText(listed, DOC);
    await waitChips(lframe, 2);
    report("probe document, chip titles", await state(lframe));
    report("'markspec' in the visible text", await lframe.evaluate(() => /markspec/i.test(document.getElementById("sphinx-myst-preview-content").innerText)));
    await listed.screenshot({ path: path.join(shots, "embed-2-markspec-list.png") });
    const listedLayout = await layout(lframe);
    await setList(listed, "[]");
    await waitChips(lframe, 6);
    await setText(listed, TOOLS);
    await waitChips(lframe, 2);
    await pause(500);
    const toolLayout = await layout(lframe);
    report("layout with hidden markers (tag top height)", listedLayout);
    report("layout with built-in tool comments instead", toolLayout);

    console.log("== C. setHiddenComments in place on one Studio (C23)");
    await watch(frame);
    const before = (await changes(none)).length;
    report("setHiddenComments(['markspec:'])", await setList(none, "['markspec:']"));
    report("chips", await waitChips(frame, 2));
    await none.screenshot({ path: path.join(shots, "embed-3-after-setHiddenComments.png") });
    report("another list replaces it: ['a note']", await setList(none, "['a note']"));
    await waitChips(frame, 5);
    report("chips", await state(frame));
    await setList(none, "[]");
    report("[] chips", await waitChips(frame, 6));
    report("page not created again, onChange calls", { ...(await probe(frame)), onChange: (await changes(none)).length - before });
    report("reactive proxy array", await setList(none, "window.__vfArray = ['markspec:'], new Proxy(window.__vfArray, {})"));
    report("chips", await waitChips(frame, 2));
    await none.evaluate(() => { window.__vfArray.length = 0; });
    await none.evaluate(() => window.__sample.instance("a").refresh());
    await pause(800);
    report("after the application empties its array and refresh()", (await state(frame)).length);
    await setText(none, `${DOC}\nMore words.\n`);
    await frame.waitForSelector("text=More words.");
    report("after setText", (await state(frame)).length);
    await setText(none, DOC);
    await frame.waitForSelector("text=More words.", { state: "detached" });
    await none.evaluate(() => { const s = window.__sample.instance("a"); s.setHiddenComments([]); s.setHiddenComments(["markspec:"]); });
    await pause(1500);
    report("[] then ['markspec:'] in one turn: chips", (await state(frame)).length);
    await none.evaluate(() => { window.__sample.instance("a").setHiddenComments([]); });
    await waitChips(frame, 6);
    await none.evaluate(() => { const s = window.__sample.instance("a"); s.setHiddenComments(["markspec:"]); s.setHiddenComments([]); });
    await pause(1500);
    report("['markspec:'] then [] in one turn: chips", (await state(frame)).length);

    console.log("== D. same list once normalized, and invalid values (C23, C25)");
    await setList(none, "['markspec:']");
    await waitChips(frame, 2);
    await pause(800);
    await watch(frame);
    for (const value of ["[' markspec: ', '']", "'markspec:'", "[1]", "['a', 1]", "undefined", "null", "({})"]) {
      report(`setHiddenComments(${value})`, await setList(none, value));
    }
    await pause(1500);
    report("chips, page and mutations after those", { chips: (await state(frame)).length, ...(await probe(frame)) });

    console.log("== E. modes and theme (C23)");
    for (const mode of ["readonly", "limited", "readwrite"]) {
      await none.evaluate((m) => window.__sample.instance("a").setMode(m), mode);
      await setList(none, "[]");
      const shown = await waitChips(frame, 6);
      await setList(none, "['markspec:']");
      const hidden = await waitChips(frame, 2);
      report(`${mode}: [] then ['markspec:']`, `${shown} then ${hidden}; edit toggle visible ${await frame.locator("[data-sphinx-preview-edit-toggle]").isVisible()}`);
    }
    await none.evaluate(() => window.__sample.instance("a").setTheme("dark"));
    await pause(800);
    const themeClass = () => frame.evaluate(() => `${document.body.className} | ${getComputedStyle(document.body).backgroundColor}`);
    const darkBefore = await themeClass();
    await setList(none, "[]");
    await waitChips(frame, 6);
    report("theme before and after a list change", `${darkBefore} => ${await themeClass()}`);
    await setList(none, "['markspec:']");
    await waitChips(frame, 2);

    console.log("== F. block editor open (C24), edit beside hidden markers (C13), undo (C23)");
    frame = await frameOf(none);
    await frame.click("h1");
    await frame.press("body", "e");
    await frame.waitForSelector("[data-sphinx-preview-edit-toggle][data-edit-mode='on']");
    const openEditor = async (text, typed) => {
      await frame.click(`p:has-text("${text}")`);
      await frame.waitForSelector(TEXTBOX);
      await frame.click(TEXTBOX);
      await none.keyboard.press("Control+a");
      await none.keyboard.type(typed);
    };
    const beforeEdit = (await changes(none)).length;
    await openEditor("A paragraph between", "Typed and kept.");
    await setList(none, "[]");
    await pause(1500);
    report("editor open after a change of list: boxes, text, chips", [await frame.locator(TEXTBOX).count(), await frame.locator(TEXTBOX).inputValue().catch(() => "-"), (await state(frame)).length]);
    await none.screenshot({ path: path.join(shots, "embed-4-editor-open-list-changed.png") });
    await none.keyboard.press("Control+Enter");
    await frame.waitForSelector(TEXTBOX, { state: "detached" });
    report("closed with a change: chips", await waitChips(frame, 6));
    let heard = await changes(none);
    report("onChange after the edit (one expected)", heard.length - beforeEdit);
    report("saved = DOC with only the edited line changed", heard.at(-1) === DOC.replace("A paragraph between the markers.", "Typed and kept."));

    // Editor closed with no change.
    await frame.click(`p:has-text("Typed and kept.")`);
    await frame.waitForSelector(TEXTBOX);
    await setList(none, "['markspec:']");
    await pause(1500);
    report("unchanged editor open after a change: boxes, chips", [await frame.locator(TEXTBOX).count(), (await state(frame)).length]);
    await none.keyboard.press("Escape");
    await frame.waitForSelector(TEXTBOX, { state: "detached" });
    report("closed without a change: chips", await waitChips(frame, 2));
    report("onChange calls for that", (await changes(none)).length - heard.length);
    await frame.press("body", "Control+z");
    await pause(2000);
    heard = await changes(none);
    report("Ctrl+Z after list changes restores DOC", heard.at(-1) === DOC);
    report("open editors after Ctrl+Z", await frame.locator(TEXTBOX).count());

    console.log("== F2. CRLF document, edit with markers hidden (C13)");
    const crlf = DOC.replace(/\n/g, "\r\n");
    await setText(none, crlf);
    await frame.waitForSelector("text=A paragraph between the markers.");
    await pause(800);
    const n = (await changes(none)).length;
    await openEditor("The last paragraph", "The last paragraph <!-- markspec:inline --> really ends here.");
    await none.keyboard.press("Control+Enter");
    await frame.waitForSelector(TEXTBOX, { state: "detached" });
    await pause(1500);
    heard = await changes(none);
    report("CRLF saved differs only in the edited block", heard.length > n && heard.at(-1) === crlf.replace("ends here.", "really ends here."));
    report("chips after the edit", (await state(frame)).length);

    console.log("== G. two Studios, dispose (C19, C25)");
    const two = await open("&hiddenComments=markspec%3A");
    const a = await create(two, "a");
    const b = await create(two, "b");
    await setText(two, DOC, "a");
    await setText(two, DOC, "b");
    await waitChips(a, 2);
    await waitChips(b, 2);
    await setList(two, "[]", "a");
    report("a after [] / b untouched", [await waitChips(a, 6), (await state(b)).length]);
    await setList(two, "['a note']", "b");
    report("b after ['a note'] / a untouched", [await waitChips(b, 5), (await state(a)).length]);
    await two.evaluate(() => window.__sample.instance("a").dispose());
    report("after dispose(): setHiddenComments(['markspec:'])", await setList(two, "['markspec:']", "a"));
    await pause(800);
    report("frames left in #studio-a", await two.locator("#studio-a iframe").count());
    report("console errors and page errors", problems);
  } finally {
    await browser.close();
    server.kill();
  }
}
main().catch((error) => { console.error(error); process.exit(1); });
