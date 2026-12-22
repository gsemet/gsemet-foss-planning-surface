// Probe: does a thread around a whole code block show its badge, at open, in preview and in edit mode?
export const stage = { "stage/install.md": "install.md", "stage/settings-panel.svg": "settings-panel.svg" };
export const open = ["install.md"];
export const settings = { "window.zoomLevel": 1.4, "workbench.editorAssociations": { "install.md": "markdown-okf-schema-studio.editor" } };
export const checks = { editMode: "on", paste: false };

async function look(t, label) {
  await t.sleep(2500);
  for (const frame of t.page.frames()) {
    try {
      if (!(await frame.locator("#sphinx-myst-preview-content pre").count())) continue;
      console.log("PROBE", label, JSON.stringify(await frame.evaluate(() => {
        const pre = document.querySelector("#sphinx-myst-preview-content pre");
        const shown = pre.closest("#sphinx-myst-preview-content > *");
        return { mode: document.documentElement.getAttribute("data-sphinx-preview-edit-mode"),
          badges: document.querySelectorAll("[data-okf-comment-badge]").length,
          around: shown.outerHTML.replace(/<span[^>]*>|<\/span>/g, "").slice(0, 700),
          next: shown.nextElementSibling?.outerHTML.slice(0, 200) };
      })));
    } catch {
      // detached
    }
  }
}
export async function setup(t) {
  await look(t, "open");
  for (const frame of t.page.frames()) {
    try {
      const toggle = frame.locator("[data-sphinx-preview-edit-toggle]");
      if (await toggle.count()) { await toggle.first().click(); break; }
    } catch {
      // detached
    }
  }
  await look(t, "toggled");
  t.record("readingMode", "on");
}
export async function run(t) { await t.sleep(5200); }
export async function verify() { return {}; }
