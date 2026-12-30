// Preload for `renderFixtures.js`: renders the two rule-bar scenarios only. Run from the checkout root.
const path = require("node:path");
const { SCENARIOS } = require(path.join(process.cwd(), "out/test/visual/scenarios.js"));
const wanted = SCENARIOS.filter((s) => /\/v6[01]-delete-block-bar-rule-/.test(s.id));
if (wanted.length !== 2) throw new Error(`expected 2 scenarios, found ${wanted.length}`);
SCENARIOS.splice(0, SCENARIOS.length, ...wanted);
