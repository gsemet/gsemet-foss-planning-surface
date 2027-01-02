// Verifier probe of the failing hover of "CR 763 C15". Run from a worktree root (compiled, bundled):
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree root> <later|first> <runs>
const path = require("node:path");
const [root, which, runs] = process.argv.slice(2);
const load = (file) => require(path.join(root, "out", "test", "page", file));
const { inHost, hover, HOVER, settle } = load("diagramPickPage.js");
const { drawn, head, measure } = load("plantUmlDrawnPage.js");

const sources = {
  later: ["participant A", "A -> B : one", "newpage", "participant \"Depot\" as C", "C -> A : two"],
  first: ["participant A", "A -> B : one", "participant \"Depot\" as C", "C -> A : two"],
};
const document_ = ["# Review", "", "```plantuml", "@startuml", ...sources[which], "@enduml", "```", "", "After.", ""].join("\n");

const hooks = [];
const t = { after: (hook) => hooks.push(hook), skip: (why) => console.log("skip", why), diagnostic: () => {} };

(async () => {
  let missed = 0;
  for (let run = 1; run <= Number(runs); run += 1) {
    await inHost(t, document_, {}, 1, async (page, shown) => {
      const part = await drawn(shown, 0, head("C"));
      await hover(page, shown, part.middle);
      await shown.waitForTimeout(1500);
      const first = await shown.locator(HOVER).count();
      if (first) return;
      missed += 1;
      const after = await measure(shown, 0, head("C"));
      const under = await shown.evaluate(({ x, y }) => {
        const hit = document.elementFromPoint(x, y);
        const image = document.querySelector(".myst-diagram img");
        return {
          under: hit && `${hit.localName}.${hit.getAttribute("class") ?? ""}`,
          complete: image.complete, doubted: image.closest("[data-plantuml-engine]")?.getAttribute("data-plantuml-engine"),
        };
      }, part.middle);
      await hover(page, shown, { x: part.middle.x + 1, y: part.middle.y + 1 });
      const second = await shown.locator(HOVER).count();
      // The place measured again: is the element offered where it now stands?
      await hover(page, shown, after.middle);
      const atNewPlace = await shown.locator(HOVER).count();
      console.log(JSON.stringify({
        run, outlineAfterFirstMove: first, outlineAfterSecondMove: second, outlineAtNewPlace: atNewPlace,
        movedBy: { x: Math.round(after.middle.x - part.middle.x), y: Math.round(after.middle.y - part.middle.y) }, ...under,
      }));
    });
  }
  console.log(JSON.stringify({ which, runs: Number(runs), missed }));
  for (const hook of hooks) await hook();
  process.exit(0);
})().catch((error) => { console.log(String(error.message).split("\n")[0]); process.exit(1); });
