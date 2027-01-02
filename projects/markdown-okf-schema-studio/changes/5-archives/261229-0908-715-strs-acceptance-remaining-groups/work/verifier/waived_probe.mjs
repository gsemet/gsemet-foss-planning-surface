// Usage: node waived_probe.mjs <esbuild bundle of test/site/requirementsSite/frame.ts>
// Calls waivedPathsBody of the head on bodies written here, not those of the tests.
import { pathToFileURL } from "node:url";

const { waivedPathsBody } = await import(pathToFileURL(process.argv[2]).href);
const waiver = '<small>waived</small></h3><p><span class="tag waived">waived</span> Probe reason.</p>';
const row = (first, second) =>
  `<p>S1 <span class="tag waived">waived</span></p><div class="cols"><section><h3>${first}</section><section><h3>${second}</section></div>`;
const cases = {
  "expected form": row('Tested by <small>1</small></h3><ul class="files"><li>a.test.ts</li></ul>', `Accepted by ${waiver}`),
  "no Tested by column": `<p>S1 <span class="tag waived">waived</span></p><div class="cols"><section><h3>Accepted by ${waiver}</section></div>`,
  "Accepted by renamed": row('Tested by <small>0</small></h3><p class="hint">None.</p>', `Proven by ${waiver}`),
  "no waiver": '<h2>Paths</h2><div class="cols"><section><h3>Tested by <small>1</small></h3></section></div>',
};
for (const [name, body] of Object.entries(cases)) {
  try {
    const shown = waivedPathsBody(body, "StRS-PROBE-001");
    const reasons = shown.split("Probe reason.").length - 1;
    console.log(`${name}: returned, reason shown ${reasons} time(s), unchanged=${shown === body}, a.test.ts listed=${shown.includes("a.test.ts")}`);
  } catch (error) {
    console.log(`${name}: throws: ${error.message}`);
  }
}
