export default async ({ page }) => {
  const s = await page.context().browser().newBrowserCDPSession();
  await s.send("Browser.close").catch(() => {});
};
