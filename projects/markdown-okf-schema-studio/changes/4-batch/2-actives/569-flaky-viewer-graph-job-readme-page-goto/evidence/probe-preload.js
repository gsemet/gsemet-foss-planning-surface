// Local probe of CR-569, never committed: loaded with NODE_OPTIONS=--require, so no file of the repository changes.
// Run from the worktree root. Wraps playwright-core's chromium.launch for the tests that follow.
//   PROBE_LOG   file that gets one line per request of every page opened, and per outside connection.
//   PROBE_HANG  "1": Chromium resolves the three badge hosts to a local TCP socket that accepts the
//               connection and never answers (network level, below any page.route of the test).
const fs = require("node:fs");
const net = require("node:net");
const path = require("node:path");
const { createRequire } = require("node:module");

const { chromium } = createRequire(path.join(process.cwd(), "package.json"))("playwright-core");
const log = (line) => fs.appendFileSync(process.env.PROBE_LOG, `${line}\n`);
const HOSTS = ["github.com", "img.shields.io"];
const launch = chromium.launch.bind(chromium);

chromium.launch = async (options = {}) => {
  const args = [...(options.args ?? [])];
  const sockets = new Set();
  let hole;
  if (process.env.PROBE_HANG === "1") {
    hole = net.createServer((socket) => {
      sockets.add(socket);
      socket.on("error", () => {});
      log("HOLE connection accepted, never answered");
    });
    await new Promise((resolve) => hole.listen(0, "127.0.0.1", resolve));
    args.push(`--host-resolver-rules=${HOSTS.map((host) => `MAP ${host} 127.0.0.1:${hole.address().port}`).join(", ")}`);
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
