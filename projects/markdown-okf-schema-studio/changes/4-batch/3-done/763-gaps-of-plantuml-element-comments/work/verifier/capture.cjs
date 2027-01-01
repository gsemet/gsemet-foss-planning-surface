/*
 * Before and after pictures of gaps 2 and 4 of CR-763, taken in headless Chromium from the Studio of
 * the web host, with the compiled test helpers of one worktree.
 *
 * node --import ./scripts/register-myst-patches.mjs capture.cjs <worktree root> <before|after>
 * Run with the worktree as the current directory, after `npm run compile`, `npm run bundle` and
 * `npm run bundle:web-host` there.
 */
const path = require("node:path");

const [root, side] = process.argv.slice(2);
const evidence = path.join(__dirname, "evidence");
const { inHost, hover } = require(path.join(root, "out/test/page/diagramPickPage.js"));
const { drawn, head } = require(path.join(root, "out/test/page/plantUmlDrawnPage.js"));

const ends = [];
const t = { after: (end) => ends.push(end), skip: (why) => { throw new Error(why); } };
const uml = (...all) => ["@startuml", ...all, "@enduml"].join("\n");
const fenced = (source) => "```plantuml\n" + source + "\n```";
const documentOf = (...sources) => ["# Review", "", ...sources.flatMap((source) => [fenced(source), ""])].join("\n");

const arrows = Array.from({ length: 12 }, (_, index) => `A${index} -> B${index} : m${index}`);
const GAP2 = documentOf(uml("class Z", "class Y", "Z --> Y"), uml(...arrows));
const GAP4 = documentOf(uml("participant A", "A -> B : one", "newpage", "participant \"Depot\" as C", "C -> A : two"));

const drawingOf = (frame, rank) => frame.evaluate((at) => {
  const image = document.querySelectorAll(".myst-diagram img")[at];
  return decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1));
}, rank);
const marks = (svg) => ({
  participantHeads: (svg.match(/class="participant participant-head"|class="participant-head"/gu) ?? []).length,
  entities: (svg.match(/class="entity"/gu) ?? []).length,
  links: (svg.match(/class="link"/gu) ?? []).length,
  messages: (svg.match(/class="message"/gu) ?? []).length,
});

async function main() {
  await inHost(t, GAP2, {}, 2, async (page, frame) => {
    await page.setViewportSize({ width: 1600, height: 1000 });
    await frame.waitForTimeout(800);
    console.log(side, "gap 2, second diagram:", JSON.stringify(marks(await drawingOf(frame, 1))));
    const picture = frame.locator(".myst-diagram img").nth(1);
    await picture.scrollIntoViewIfNeeded();
    await frame.waitForTimeout(300);
    await picture.screenshot({ path: path.join(evidence, `gap2-${side}.png`) });
  });
  await inHost(t, GAP4, {}, 1, async (page, frame) => {
    const part = await drawn(frame, 0, head("C"));
    await hover(page, frame, part.middle);
    const outlines = await frame.locator("[data-okf-comment-pick-outline][data-okf-comment-pick-state=\"hover\"]").count();
    console.log(side, "gap 4, pick outlines with the pointer on the head of C:", outlines);
    await frame.locator(".myst-diagram img").first().screenshot({ path: path.join(evidence, `gap4-${side}.png`) });
  });
}

main().catch((error) => { console.error(error.message); process.exitCode = 1; })
  // The test server of the web host stops with its test file: here, with the script.
  .finally(async () => { for (const end of ends) await end(); process.exit(); });
