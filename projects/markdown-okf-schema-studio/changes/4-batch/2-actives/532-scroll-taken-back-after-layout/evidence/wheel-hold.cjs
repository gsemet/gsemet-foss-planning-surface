// Does a wheel reach the page's main thread while it is held? Run from the worktree: node <this file>
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const html = `<body style="margin:0"><div style="height:5000px">x</div><script>
window.ev=[];const t0=performance.now();const rec=k=>ev.push(k+"@"+Math.round(performance.now()-t0)+" y="+Math.round(scrollY));
addEventListener("wheel",e=>rec("wheel"),{capture:true,passive:true});addEventListener("scroll",()=>rec("scroll"),{capture:true,passive:true});
window.hold=ms=>new Promise(r=>{setTimeout(()=>{rec("hold-start");__held();const e=performance.now()+ms;while(performance.now()<e);rec("hold-end");r()},0)});
</script></body>`;
(async () => {
  for (const [name, opts] of [["default", {}], ["threaded", { ignoreDefaultArgs: ["--disable-threaded-scrolling", "--disable-threaded-animation"] }], ["channel chromium", { channel: "chromium" }], ["channel chromium threaded", { channel: "chromium", ignoreDefaultArgs: ["--disable-threaded-scrolling", "--disable-threaded-animation"] }]]) {
    const browser = await chromium.launch(opts);
    const page = await browser.newPage({ viewport: { width: 800, height: 600 } });
    await page.setContent(html);
    await page.mouse.move(400, 300);
    let wheel, sentAt;
    await page.exposeFunction("__held", () => { sentAt = Date.now(); wheel = page.mouse.wheel(0, 100).then(() => Date.now()); });
    await page.evaluate(() => hold(400));
    const resolved = await wheel;
    await new Promise(r => setTimeout(r, 600));
    console.log(name, await browser.version(), "wheel resolved after", resolved - sentAt, "ms;", (await page.evaluate(() => ev)).join(" "));
    await browser.close();
  }
})();
