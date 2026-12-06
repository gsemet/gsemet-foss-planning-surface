// Which input reaches the main thread before the animation frame callback that was pending while it was held?
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const html = `<body style="margin:0"><div style="height:5000px">x</div><script>
window.ev=[];const t0=performance.now();const rec=k=>ev.push(k+"@"+Math.round(performance.now()-t0)+" y="+Math.round(scrollY));
for (const t of ["wheel","keydown"]) addEventListener(t,e=>rec(t),{capture:true,passive:true});addEventListener("scroll",()=>rec("scroll"),{capture:true,passive:true});
window.hold=ms=>new Promise(r=>{requestAnimationFrame(()=>{rec("frame-layout");requestAnimationFrame(()=>rec("RAF-PASS"));
setTimeout(()=>{rec("hold-start");__held();const e=performance.now()+ms;while(performance.now()<e);rec("hold-end");r()},0)})});
</script></body>`;
(async () => {
  for (const input of ["wheel", "PageDown", "ArrowDown", "Space"]) {
    const browser = await chromium.launch();
    const page = await browser.newPage({ viewport: { width: 800, height: 600 } });
    await page.setContent(html);
    await page.mouse.move(400, 300);
    let sent;
    await page.exposeFunction("__held", () => { sent = input === "wheel" ? page.mouse.wheel(0, 100) : page.keyboard.press(input); });
    await page.evaluate(() => hold(400));
    await sent;
    await new Promise(r => setTimeout(r, 800));
    console.log(input, (await page.evaluate(() => ev)).join(" "));
    await browser.close();
  }
})();
