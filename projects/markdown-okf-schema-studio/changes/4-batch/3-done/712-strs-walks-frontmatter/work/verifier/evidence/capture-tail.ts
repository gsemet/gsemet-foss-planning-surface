
const CAPTURE_OUT = process.env.CAPTURE_OUT ?? "";

test("CAPTURE focused link across a frontmatter edit", async (t) => {
  const walk = await open(t, linksSetup());
  if (!walk) return;
  const { page } = walk;
  await page.setViewportSize({ width: 800, height: 360 });
  const link = row(page, "implemented").locator("a.okf-frontmatter-link");
  await resolvedTo(page, "implemented", "b.md");
  await tabTo(page, link);
  await linkTooltip(page).waitFor({ timeout: TIMEOUT_MS });
  await drawn(page);
  await page.screenshot({ path: `${CAPTURE_OUT}/link-1-focused.png` });
  await walk.replaceInEditor("other: c.md", "other: d.md");
  await resolvedTo(page, "other", "d.md");
  await resolvedTo(page, "implemented", "b.md");
  await drawn(page);
  console.log(`CAPTURE link: focus=${await hasFocus(link)} tooltips=${await linkTooltip(page).count()}`);
  await page.screenshot({ path: `${CAPTURE_OUT}/link-2-after-edit.png` });
});

test("CAPTURE focused link that was out of view", async (t) => {
  const walk = await open(t, linksSetup(30));
  if (!walk) return;
  const { page } = walk;
  await page.setViewportSize({ width: 800, height: 360 });
  const link = row(page, "implemented").locator("a.okf-frontmatter-link");
  await resolvedTo(page, "implemented", "b.md");
  await drawn(page);
  await tabTo(page, link);
  await until("the page to have scrolled to the link", () => page.evaluate(() => window.scrollY > 0));
  await drawn(page);
  console.log(`CAPTURE scrolled: focus=${await hasFocus(link)} tooltips=${await linkTooltip(page).count()}`);
  await page.screenshot({ path: `${CAPTURE_OUT}/scrolled-link.png` });
});
