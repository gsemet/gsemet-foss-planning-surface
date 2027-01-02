import { differ, text } from "./lib.mjs";
export default async ({ page, studio, open, sleep, shot, ws }) => {
  await open("fm.md"); let f = await studio(); const d = differ(ws + "/fm.md", page, sleep);
  await f.getByRole("button", { name: "Toggle edit mode" }).click(); await sleep(700);
  const set = async (cur, val, label) => {
    f = await studio(); await f.locator("td", { hasText: new RegExp("^\\s*" + cur + "\\s*$") }).first().click(); await sleep(700);
    await page.keyboard.press("Control+a"); await page.keyboard.type(val); await sleep(200); await page.keyboard.press("Enter"); await d(label + " typed " + JSON.stringify(val));
    const st = (await text(await studio(), 3000)).match(/.*(fail|invalid|error|could not).*/gi); if (st) console.log("  status", st);
  };
  await set("Release notes", "Fix for bug #12", "title"); await shot("10-fm-hash.png", process.env.EV);
  await set("Short text", "Step 1: install", "summary");
  await set("Bob", "[draft] Ann", "owner");
  await set("1.0", "2.0", "version");
};
