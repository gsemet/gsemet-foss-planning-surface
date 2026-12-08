// Verifier's probe of CR-569, never committed: loaded with NODE_OPTIONS=--require, cwd = the tree under test.
//   PROBE_LOG   one line per request, failed request and connection to the black hole.
//   PROBE_HANG  "1": Chromium resolves EVERY host but 127.0.0.1 to a local socket that accepts and never
//               answers (network level, below any page.route); the host asked for is read from the TLS hello.
const fs = require("node:fs");
const net = require("node:net");
const path = require("node:path");
const { createRequire } = require("node:module");

const { chromium } = createRequire(path.join(process.cwd(), "package.json"))("playwright-core");
const log = (line) => fs.appendFileSync(process.env.PROBE_LOG, `${line}\n`);
const launch = chromium.launch.bind(chromium);

chromium.launch = async (options = {}) => {
  const args = [...(options.args ?? [])];
  const sockets = new Set();
  let hole;
  if (process.env.PROBE_HANG === "1") {
    hole = net.createServer((socket) => {
      sockets.add(socket);
      socket.on("error", () => {});
      socket.once("data", (data) => {
        const names = data.toString("latin1").match(/(?:[a-z0-9-]+\.)+(?:com|io|org|net|dev)/g) ?? ["(no name read)"];
        log(`HOLE hello for ${[...new Set(names)].join(",")}, never answered`);
      });
    });
    await new Promise((resolve) => hole.listen(0, "127.0.0.1", resolve));
    args.push(`--host-resolver-rules=MAP * 127.0.0.1:${hole.address().port}, EXCLUDE 127.0.0.1`);
  }
  const browser = await launch({ ...options, args });
  const newPage = browser.newPage.bind(browser);
  browser.newPage = async (pageOptions) => {
    const page = await newPage(pageOptions);
    const where = () => (page.url().startsWith("http") ? new URL(page.url()).pathname : page.url());
    page.on("request", (request) => log(`REQUEST page=${where()} ${request.url()}`));
    page.on("requestfailed", (request) => log(`FAILED  page=${where()} ${request.url()} ${request.failure()?.errorText}`));
    return page;
  };
  browser.on("disconnected", () => {
    for (const socket of sockets) socket.destroy();
    hole?.close();
  });
  return browser;
};
