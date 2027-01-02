export default async ({ page, ws }) => { await page.screenshot({ path: ws + "/../win.png" }); };
