// What moves the drawing between the measure and the hover of "CR 763 C15". From a compiled, bundled
// worktree: node --import ./scripts/register-myst-patches.mjs <this file> <worktree root> <runs>
const path = require("node:path");
const [root, runs] = process.argv.slice(2);
const load = (file) => require(path.join(root, "out", "test", "page", file));
const { inHost, hover, HOVER } = load("diagramPickPage.js");
const { drawn, head } = load("plantUmlDrawnPage.js");

const source = ["participant A", "A -> B : one", "newpage", "participant \"Depot\" as C", "C -> A : two"];
const document_ = ["# Review", "", "```plantuml", "@startuml", ...source, "@enduml", "```", "", "After.", ""].join("\n");

const hooks = [];
const t = { after: (hook) => hooks.push(hook), skip: (why) => console.log("skip", why), diagnostic: () => {} };

// Records, at every frame, where the drawing stands and what stands above it.
const watch = () => {
  window.__seen = [];
  const started = performance.now();
  const step = () => {
    const image = document.querySelector(".myst-diagram img");
    const chain = [];
    for (let node = image; node; node = node.parentElement) {
      let above = node.previousElementSibling;
      while (above) {
        const box = above.getBoundingClientRect();
        if (box.height > 0) chain.push(`${above.localName}.${String(above.className).slice(0, 40)}:${Math.round(box.height)}`);
        if (above.localName === 'div' && box.height > 44 && !window.__tall) window.__tall = above.outerHTML.slice(0, 1500) + ' | parent ' + above.parentElement.localName + '#' + above.parentElement.id + ' | anim ' + JSON.stringify(above.getAnimations({ subtree: true }).map((a) => [a.transitionProperty ?? a.animationName, a.currentTime, a.effect.target.className]));
        above = above.previousElementSibling;
      }
    }
    const now = JSON.stringify({
      top: Math.round(image.getBoundingClientRect().top), scroll: Math.round(window.scrollY),
      height: document.documentElement.scrollHeight, view: window.innerHeight, chain,
    });
    if (window.__seen.at(-1)?.now !== now) window.__seen.push({ at: Math.round(performance.now() - started), now });
    if (performance.now() - started < 8000) requestAnimationFrame(step);
  };
  step();
};

(async () => {
  let missed = 0;
  let shownMiss = 0;
  let shownHit = 0;
  for (let run = 1; run <= Number(runs); run += 1) {
    await inHost(t, document_, {}, 1, async (page, shown) => {
      await shown.evaluate(watch);
      const part = await drawn(shown, 0, head("C"));
      await hover(page, shown, part.middle);
      await shown.waitForTimeout(700);
      const hit = await shown.locator(HOVER).count();
      if (!hit) missed += 1;
      if ((!hit && shownMiss++ < 2) || (hit && shownHit++ < 1)) {
        console.log(`run ${run} ${hit ? "hit" : "MISS"} middle ${JSON.stringify(part.middle)}`);
        for (const { at, now } of await shown.evaluate(() => window.__seen)) console.log(at, now);
        console.log(await shown.evaluate(() => window.__tall));
      }
    });
  }
  console.log(JSON.stringify({ runs: Number(runs), missed }));
  for (const hook of hooks) await hook();
  process.exit(0);
})().catch((error) => { console.log(String(error.message).split("\n")[0]); process.exit(1); });
