// image paste, URL paste, rich paste, Ctrl+Shift+V
import fs from "node:fs";
import { clip, disk, edit, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c;
  let f = await edit(c, "paste.md");
  const openBlock = async (t) => { f = await studio(); await f.getByText(t).first().click(); await sleep(900); await page.keyboard.press("End"); };
  const paste = async (l, k = "Control+v") => { await page.keyboard.press(k); await sleep(2000); say(l, await state(await studio())); };
  const done = async () => { await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1500); say("disk", disk(ws, "paste.md")); say("assets", fs.readdirSync(ws).filter(n => /image/.test(n))); };
  await openBlock("Alpha paragraph.");
  clip(ws, "image", ws + "/assets/red.png"); await paste("image paste 1");
  await page.keyboard.press("Enter"); await sleep(300); await page.keyboard.type(" AFTER"); say("after Enter+type", await state(await studio()));
  await paste("image paste 2 (same bitmap)"); await done();
  await openBlock("Bravo paragraph.");
  await page.keyboard.type(" "); clip(ws, "text", "https://example.com/a?b=1&c=2"); await paste("url alone");
  await page.keyboard.type(" "); clip(ws, "text", "https://example.com/pic.png"); await paste("image url");
  await page.keyboard.type(" word"); for (let i = 0; i < 4; i++) await page.keyboard.press("Shift+ArrowLeft"); clip(ws, "text", "mailto:qa@example.com"); await paste("mailto over selection");
  await page.keyboard.type(" "); clip(ws, "text", "ftp://example.com/x"); await paste("ftp plain");
  await page.keyboard.type(" `"); clip(ws, "text", "https://example.com/code"); await paste("in code"); await page.keyboard.type("`");
  await page.keyboard.type(" "); clip(ws, "text", "https://example.com/plain"); await paste("ctrl+shift+v", "Control+Shift+v");
  await page.keyboard.type(" "); clip(ws, "text", "https://en.wikipedia.org/wiki/A_(b)"); await paste("url with parens");
  await done();
  await openBlock("Charlie paragraph.");
  clip(ws, "html", '<h2>Head</h2><p>Some <b>bold</b> and <i>it</i> and <s>gone</s> with <a href="https://example.com/l">a link</a> and <code>x = 1</code>.</p><ul><li>one<ul><li>nested</li></ul></li><li>two</li></ul><ol><li>first</li></ol><blockquote><p>quoted</p></blockquote><table><tr><th>A</th><th>B|C</th></tr><tr><td>1</td><td>2<br>3</td></tr></table><p><img src="https://example.com/i.png" alt="pic"></p><pre><code>line1\nline2</code></pre><script>alert(1)</script><p><a href="javascript:alert(1)">bad</a> 2 &lt; 3 and *stars* # hash</p>');
  await paste("rich paste");
  await page.keyboard.press("Control+z"); await sleep(700); say("one undo", await state(await studio()));
  await page.keyboard.press("Control+y"); await sleep(700); say("redo", await state(await studio()));
  await done();
};
