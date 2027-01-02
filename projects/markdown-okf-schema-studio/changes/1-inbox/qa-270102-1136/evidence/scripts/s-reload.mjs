export default async ({ page, command, sleep }) => { await command("Developer: Reload Window"); await new Promise(r => setTimeout(r, 8000)); };
