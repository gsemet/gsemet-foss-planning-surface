// C19, last sentence: the web host answers the default for every setting but the list.
// Usage: node probe-host.cjs <worktree>
const path = require("node:path");
const out = path.join(process.argv[2], "out", "src");
const { createWebHost } = require(path.join(out, "host-web", "webHost.js"));
const { readPreviewConfiguration, PREVIEW_CONFIGURATION_SECTION } = require(path.join(out, "core", "configuration", "previewConfiguration.js"));

const stub = new Proxy(function () {}, { get: (_t, k) => (k === Symbol.toPrimitive ? () => "" : stub), apply: () => stub, construct: () => stub });
const make = (hiddenComments) => createWebHost({ files: stub, documents: stub, ui: stub, theme: "light", documentFolder: "/", onOpen: () => {}, hiddenComments });

const none = readPreviewConfiguration(make(undefined).settings.section(PREVIEW_CONFIGURATION_SECTION));
const listed = readPreviewConfiguration(make({ list: ["markspec:"] }).settings.section(PREVIEW_CONFIGURATION_SECTION));
const differ = Object.keys(none).filter((k) => JSON.stringify(none[k]) !== JSON.stringify(listed[k]));
console.log("settings read", Object.keys(none).length, "| keys that differ with a list", JSON.stringify(differ));
console.log("hiddenComments", JSON.stringify(none.hiddenComments), "=>", JSON.stringify(listed.hiddenComments));
const host = make({ list: ["markspec:"] });
console.log("another section, key hiddenComments:", host.settings.section("other").get("hiddenComments", "default"));
console.log("preview section, another key:", host.settings.section(PREVIEW_CONFIGURATION_SECTION).get("maxContentWidth", "default"));
