const root = process.cwd().split(require("path").sep).join("/");
const { buildPage, launch, openPage } = require(`${root}/out/test/page/chromiumPage.js`);
(async () => {
  const browser = await launch({ skip: () => console.log("SKIP") });
  for (const source of ['Intro.\n\n:::{list-table}\n* - words\n  - B\n* - D\n  - <img src="a.png">\n:::\n', "x[^1]\n\n[^1]: First words.\n\n    ## Head title\n"]) {
    const page = await openPage(browser, await buildPage(source));
    console.log(await page.evaluate(() => document.querySelector("#sphinx-myst-preview-content").innerHTML.replace(/ data-sphinx[^= ]*="[^"]*"/g, "")));
    await page.close();
  }
  await browser.close();
})();
