export default async ({ openStudio, studio, edit, sleep }) => {
  await openStudio("tables.md"); const f = await studio(); await edit(f);
  console.log(await f.evaluate(() => JSON.stringify([...document.querySelectorAll("[draggable=true], [class*=handle]")].map((e) => [e.tagName, String(e.className), e.getAttribute("aria-label")]).slice(0, 60))));
};
