// usage: node close.mjs <worktree> <port> : closes the probe VS Code of that CDP port
import { createRequire } from "node:module";
const { chromium } = createRequire(`${process.argv[2]}/package.json`)("playwright-core");
const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.argv[3]}`);
const session = await browser.newBrowserCDPSession();
await session.send("Browser.close").catch(() => {});
process.exit(0);
