// Probe: after Thread and Ctrl+Enter in the editor of a code block, when does the badge of the block show?
export const stage = { "stage/install.md": "install.md", "stage/settings-panel.svg": "settings-panel.svg" };
export const open = ["install.md"];
export const settings = { "window.zoomLevel": 1.4, "workbench.editorAssociations": { "install.md": "markdown-okf-schema-studio.editor" } };
export const checks = { editMode: "on", paste: false };

async function frameOf(t) {
  for (let i = 0; i < 100; i++) {
    for (const frame of t.page.frames()) {
      try {
        if (await frame.locator("#sphinx-myst-preview-content").count()) return frame;
      } catch {
        // detached
      }
    }
    await t.sleep(100);
  }
  throw new Error("no preview frame");
}
async function look(t, label) {
  const frame = await frameOf(t);
  console.log("PROBE", label, JSON.stringify(await frame.evaluate(() => ({
    badges: document.querySelectorAll("[data-okf-comment-badge]").length,
    outlined: document.querySelectorAll("pre[data-okf-comment-thread]").length,
    badged: document.querySelectorAll("[data-okf-comment-badged]").length,
    children: [...document.querySelector("#sphinx-myst-preview-content").children].map((e) => `${e.tagName}.${e.className.split(" ")[0]}`),
  }))));
}
export async function setup(t) {
  await t.sleep(2000);
  const frame = await frameOf(t);
  await frame.locator("[data-sphinx-preview-edit-toggle]").first().click();
  await t.sleep(1500);
  t.record("readingMode", "on");
}
export async function run(t) {
  let frame = await frameOf(t);
  await frame.locator("#sphinx-myst-preview-content pre").first().click();
  await frame.locator("[data-edit-action=thread]").first().click();
  await t.sleep(500);
  await t.page.keyboard.type("Why not npm install?", { delay: 20 });
  await t.press("ControlOrMeta+Enter", "save");
  await t.sleep(800);
  await look(t, "0.8s");
  await t.sleep(5000);
  await look(t, "5.8s");
  frame = await frameOf(t);
  await frame.locator("[data-sphinx-preview-edit-toggle]").first().click();
  await t.sleep(1500);
  await look(t, "preview mode");
  frame = await frameOf(t);
  const refresh = frame.locator('button[aria-label*="efresh"]');
  if (await refresh.count()) await refresh.first().click();
  await t.sleep(3000);
  await look(t, "refreshed");
}
export async function verify() { return {}; }
