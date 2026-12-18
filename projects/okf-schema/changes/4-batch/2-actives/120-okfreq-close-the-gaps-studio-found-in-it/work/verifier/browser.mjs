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
  const results = {};
  const consoleErrors = []; 
  const page = url + "alpha/StRS-default-001/index.html";
  await go(page);
  // ---- search texts
  await ev(`document.getElementById("search-open").click()`);
  await sleep(150);
  const text = () => ev(`document.getElementById("results").innerText`);
  results.hintDefault = await text();
  const type = async s => { await ev(`(() => { const q = document.getElementById("q"); q.value = ${JSON.stringify(s)}; q.dispatchEvent(new Event("input")); })()`); await sleep(100); };
  await type("zzqx"); results.nothingDefault = await text();
  await shot("search-default", `document.querySelector("#search .box")`);
  await ev(`(() => { const b = document.getElementById("search"); b.setAttribute("data-okfreq-hint", "Tapez un mot, un identifiant ou la fin de l'un (comme 12), ou un nom de fichier."); b.setAttribute("data-okfreq-nothing", "Rien ne correspond à « {q} »."); })()`);
  await type("a"); results.hintCustom = await text();
  await type("zzqx"); results.nothingCustom = await text();
  await shot("search-custom-nothing", `document.querySelector("#search .box")`);
  await type("<b>x</b> & \"q\""); results.nothingCustomEscaped = await text(); results.nothingCustomHtml = await ev(`document.getElementById("results").innerHTML`);
  await ev(`document.getElementById("search").setAttribute("data-okfreq-hint", "")`);
  await type("a"); results.hintEmptyAttr = await text();
  await ev(`document.getElementById("search").removeAttribute("data-okfreq-nothing")`);
  await type("zzqx"); results.nothingMissingAttr = await text();
  // ---- focus ring: Tab onto the field
  await ev(`document.getElementById("search-close").focus()`);
  await key("Tab", "Tab", 9, true); // Shift+Tab goes back to the field
  const ring = async () => ev(`(() => { const q = document.getElementById("q"); const c = getComputedStyle(q); return { active: document.activeElement === q, focusVisible: q.matches(":focus-visible"), outlineStyle: c.outlineStyle, outlineWidth: c.outlineWidth, outlineColor: c.outlineColor, outlineOffset: c.outlineOffset, focusVar: getComputedStyle(document.getElementById("search")).getPropertyValue("--okfreq-focus").trim() }; })()`);
  results.ringDefault = await ring();
  await shot("search-focus-ring-default", `document.querySelector("#search .box")`);
  await ev(`document.getElementById("search").style.setProperty("--okfreq-focus", "#d62828")`);
  results.ringHost = await ring();
  await shot("search-focus-ring-host-colour", `document.querySelector("#search .box")`);
  await ev(`document.getElementById("search").style.removeProperty("--okfreq-focus")`);
  await key("Tab", "Tab", 9); // forward to the Close button, the field loses it
  results.afterTabAway = await ev(`document.activeElement.id`);
  await ev(`document.getElementById("search-close").click()`);
  // ---- hostile host rule on the map
  const probe = () => ev(`(() => {
    const cs = e => { const c = getComputedStyle(e); return { dash: c.strokeDasharray, width: c.strokeWidth, cap: c.strokeLinecap, stroke: c.stroke, fill: c.fill, opacity: c.opacity }; };
    const pill = document.querySelector(".metro .opt .pill"), main = document.querySelector(".metro .pill:not(.alt)"), ln = document.querySelector(".metro .ln"), alt = document.querySelector(".metro .ln.alt"), dot = document.querySelector(".metro .node circle, .metro g[data-state] circle"), tr = document.querySelector(".metro a.tr"), t = tr ? tr.querySelector("text, tspan") : null;
    return { optPill: pill && cs(pill), mainPill: main && cs(main), line: ln && cs(ln), altLine: alt && cs(alt), stateCircle: dot && cs(dot), trUnderline: t ? getComputedStyle(t).textDecorationLine : null, anchorTr: tr ? getComputedStyle(tr).textDecorationLine : null };
  })()`);
  results.mapBefore = await probe();
  await shot("map-before-host-rule", `document.querySelector("svg.metro")`);
  await ev(`(() => { const s = document.createElement("style"); s.id = "host-rule"; s.textContent = "path,circle,rect{stroke-dasharray:none;stroke-width:1px;stroke-linecap:butt;stroke:red;fill:blue;opacity:.2}"; document.head.appendChild(s); })()`);
  results.mapAfter = await probe();
  await shot("map-after-host-rule", `document.querySelector("svg.metro")`);
  results.mapBox = await ev(`(() => { const r = document.querySelector("svg.metro").getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })()`);
  // ---- links outside the map stay underlined
  results.linksOutside = await ev(`(() => { const out = {}; document.querySelectorAll(".okfreq-report a, main a").forEach(a => { if (a.closest("svg")) return; const k = a.className || "(none)"; out[k] = getComputedStyle(a).textDecorationLine; }); return out; })()`);
  console.log(JSON.stringify(results, null, 1));
  ws.close();
}
main().catch(e => { console.error("ERR", e.message); process.exitCode = 1; }).finally(() => { proc.kill(); });
