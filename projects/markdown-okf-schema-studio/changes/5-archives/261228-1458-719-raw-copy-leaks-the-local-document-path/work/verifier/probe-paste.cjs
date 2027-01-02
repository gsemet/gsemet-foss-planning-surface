// The paste of a copied local image, before (webview address kept) and after (address removed).
// Run in the CR's worktree after `npm run compile`; src/core/paste is the same on the base and the head.
const path = require("node:path");
const { createRequire } = require("node:module");

const req = createRequire(path.join(process.cwd(), "package.json"));
const { htmlToMarkdown } = req(path.join(process.cwd(), "out/src/core/paste/htmlToMarkdown.js"));

const webview = "https://file%2B.vscode-resource.vscode-cdn.net/c%3A/invented/folder/pic.png";
console.log("before:", JSON.stringify(htmlToMarkdown(`<p><img src="${webview}" alt="local picture"></p>`)));
console.log("after: ", JSON.stringify(htmlToMarkdown('<p><img alt="local picture"></p>')));
