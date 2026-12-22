// Probe, not a clip: a link with a line fragment from the discussed file, and whether a hidden tab keeps its scroll.
import * as main from "../../storyboards/discussions-in-markdown/scenario.mjs";

export const { stage, open, checks, setup, settings } = main;

async function frameWith(t, text) {
  for (let i = 0; i < 100; i++) {
    for (const frame of t.page.frames()) {
      try {
        const content = frame.locator("#sphinx-myst-preview-content");
        if ((await content.count()) && (await content.innerText()).includes(text) && (await (await frame.frameElement()).isVisible())) return frame;
      } catch { /* detached */ }
    }
    await t.sleep(100);
  }
  throw new Error(`no frame with ${text}`);
}

export async function run(t) {
  const frame = await frameWith(t, "Release plan");
  await t.sleep(500);
  await frame.locator("a", { hasText: "CFM rules" }).click();
  const cfm = await frameWith(t, "has two parts");
  await t.sleep(2500);
  console.log("cfm", JSON.stringify(await cfm.evaluate(() => {
    const head = [...document.querySelectorAll("#sphinx-myst-preview-content strong")].find((e) => e.textContent === "A thread");
    return { size: [innerWidth, innerHeight, scrollY], head: head.getBoundingClientRect().top };
  })));
  console.log("tabs", JSON.stringify(await t.page.locator(".editor-group-container").nth(1).locator(".tab").allTextContents()));
}

export async function verify() {
  return {};
}
