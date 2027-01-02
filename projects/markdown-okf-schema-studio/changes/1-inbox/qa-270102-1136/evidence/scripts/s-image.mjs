// Image button with the file dialog: pick, name with spaces, cancel, outside the folder, replace
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "cite.md");
  await f.getByText("Second claim.").first().click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" "); await sleep(1500);
  const ta = async (l) => say(l, await state(f));
  const q = page.locator(".quick-input-widget");
  const pick = async (l, path_) => {
    await f.getByRole("button", { name: "Image", exact: true }).click(); await sleep(1500);
    if (!(await q.isVisible())) { say(l + " no dialog", await state(f)); return; }
    say(l + " dialog", (await q.innerText()).replace(/\n/g, " ").slice(0, 200).replace(/[A-Za-z]:\\[^ ]*/g, "<path>"));
    if (path_ === null) await page.keyboard.press("Escape"); else { const i = q.locator("input"); await i.fill(path_); await sleep(900); await i.press("Enter"); }
    await sleep(2000); await ta(l);
  };
  await pick("cancel", null);
  await pick("spaces", ws.replace(/\//g, "\\") + "\\assets\\my green.png");
  await pick("replace with caret in image", ws.replace(/\//g, "\\") + "\\assets\\blue.png");
  await page.keyboard.press("End"); await page.keyboard.type(" "); await sleep(1500);
  await pick("outside workspace", ws.replace(/\//g, "\\").replace(/ws$/, "outside\\out.png"));
  await page.screenshot({ path: ws + "/../full.png" });
};
