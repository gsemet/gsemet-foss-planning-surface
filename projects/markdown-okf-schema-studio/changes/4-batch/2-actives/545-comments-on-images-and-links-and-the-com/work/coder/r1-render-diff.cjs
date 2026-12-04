// Run from a compiled tree: node --import ./scripts/register-myst-patches.mjs <this file> <case>
// Prints the Studio render of a document with and without hand-written markers.
const root = process.cwd().replace(/\\/g, "/");
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);

const IMG = '<img src="a.png" alt="alt">';
const S = "<!-- COMMENT:t_1:start -->";
const E = "<!-- COMMENT:t_1:end -->";
const CASES = {
  twoImgs: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, `${S}\nIntro.\n\n${IMG}\n${E}\n\n${IMG}\n\nAfter.\n`],
  twoImgsBeside: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, `Intro.${S}\n\n${IMG}\n${E}\n\n${IMG}\n\nAfter.\n`],
  upper: [`Intro.\n\n> <IMG SRC="a.png">\n\nAfter.\n`, `${S}\nIntro.\n\n> <IMG SRC="a.png">\n> ${E}\n\nAfter.\n`],
};

(async () => {
  const [before, after] = CASES[process.argv[2]];
  console.log((await renderMyst(before)).html);
  console.log("--- with markers");
  console.log((await renderMyst(after)).html);
})();
