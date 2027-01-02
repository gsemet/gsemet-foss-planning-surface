// which images of the open page loaded
export default async ({ page, studio, ws }) => { const f = await studio(); console.log(JSON.stringify(await f.evaluate(() => [...document.querySelectorAll("img")].map(i => [i.getAttribute("alt"), i.complete && i.naturalWidth > 0, i.getAttribute("src")?.replace(/^.*\/ws\//, "…/ws/").slice(-40)])))); await page.screenshot({ path: ws + "/../full.png" }); };
