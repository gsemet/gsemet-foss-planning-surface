export default async ({ page, command, sleep }) => { await page.getByRole("button", { name: "Don't Save" }).click(); await sleep(1000); await command("Notifications: Clear All Notifications"); };
