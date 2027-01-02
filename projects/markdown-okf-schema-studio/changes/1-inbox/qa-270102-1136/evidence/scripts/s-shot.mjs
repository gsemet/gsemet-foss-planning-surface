export default async ({ page, ws }) => { await page.screenshot({ path: ws + "/../full.png" }); console.log(await page.title()); };
