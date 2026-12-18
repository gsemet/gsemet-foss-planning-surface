// CDP driver for the CR-120 browser checks. argv: chromePath userDataDir outDir port base-url
import { spawn } from "node:child_process";
import fs from "node:fs";
const [chrome, udd, out, port, url] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const proc = spawn(chrome, ["--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", `--user-data-dir=${udd}`, `--remote-debugging-port=${port}`, "--window-size=1100,1000", "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function main() {
  let ver; for (let i = 0; i < 60; i++) { try { ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); break; } catch { await sleep(250); } }
  const ws = new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pending = new Map();
  ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { const p = pending.get(m.id); pending.delete(m.id); m.error ? p.rej(new Error(JSON.stringify(m.error))) : p.res(m.result); } };
  const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
  const { targetId } = await send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
  const S = (m, p) => send(m, p, sessionId);
  await S("Page.enable"); await S("Runtime.enable");
  await S("Emulation.setDeviceMetricsOverride", { width: 1100, height: 1000, deviceScaleFactor: 1, mobile: false });
  const ev = async expr => { const r = await S("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails)); return r.result.value; };
  const go = async u => { await S("Page.navigate", { url: u }); for (let i = 0; i < 80; i++) { if (await ev("document.readyState") === "complete") break; await sleep(100); } await sleep(300); };
  const shot = async (name, clipExpr) => {
    const clip = clipExpr ? await ev(`(() => { const r = (${clipExpr}).getBoundingClientRect(); return {x: Math.max(0, r.x - 8), y: Math.max(0, r.y - 8), width: r.width + 16, height: r.height + 16, scale: 1}; })()`) : undefined;
    const r = await S("Page.captureScreenshot", { format: "png", ...(clip ? { clip } : {}) });
    fs.writeFileSync(`${out}/${name}.png`, Buffer.from(r.data, "base64"));
  };
  const key = async (k, code, vk, shift = false) => { for (const type of ["keyDown", "keyUp"]) await S("Input.dispatchKeyEvent", { type, key: k, code, windowsVirtualKeyCode: vk, modifiers: shift ? 8 : 0 }); await sleep(120); };
  const res = {};
  for (const p of ["alpha/index.html", "index.html", "alpha/StRS-default-001/index.html"]) {
    await go(url + p);
    res[p] = await ev(`(() => { const o = []; document.querySelectorAll("main a, .okfreq-report a").forEach(a => { if (a.closest("svg")) return; const t = a.querySelector(".t, .name") || a; o.push((a.className || "(none)") + ":" + getComputedStyle(t).textDecorationLine); }); return [...new Set(o)]; })()`);
  }
  console.log(JSON.stringify(res, null, 1));
  ws.close();
}
main().catch(e => { console.error("ERR", e.message); process.exitCode = 1; }).finally(() => { proc.kill(); });
