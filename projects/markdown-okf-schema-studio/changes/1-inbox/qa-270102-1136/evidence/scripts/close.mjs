import { createRequire } from "node:module";
const { chromium } = createRequire(process.argv[2] + "/package.json")("playwright-core");
const b = await chromium.connectOverCDP("http://127.0.0.1:9377");
const s = await b.newBrowserCDPSession(); await s.send("Browser.close").catch(() => {}); process.exit();
