"""body-probe.py <CR worktree>: compare the posted body of PR 855 with work/pr-body.md and check how it renders."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

cr = Path(sys.argv[1]).resolve()
work = Path(__file__).resolve().parent.parent
pr = json.loads(subprocess.run(
    ["gh", "api", "graphql", "-f",
     'query={repository(owner:"gsemet",name:"markdown-okf-schema-studio"){pullRequest(number:855){title body bodyHTML headRefOid}}}'],
    capture_output=True, check=True).stdout.decode("utf-8"))["data"]["repository"]["pullRequest"]
body = pr["body"].replace("\r\n", "\n").strip()
local = (work / "pr-body.md").read_text(encoding="utf-8-sig").strip()
html = pr["bodyHTML"]
print("head", pr["headRefOid"])
print("title", pr["title"])
print("posted body equals work/pr-body.md:", body == local)
print("h2:", re.findall(r"<h2[^>]*>(.*?)</h2>", html))
print("details:", html.count("<details"), "summaries:", re.findall(r"<summary>(.*?)</summary>", html, re.S))
print("tables:", html.count("<table"), "| markdown tables:", len(re.findall(r"^\|\s*---", body, re.M)))
print("images:", html.count("<img"), "checkboxes:", html.count('type="checkbox"'))
print("leaked names:", sorted({m for m in re.findall(re.escape(os.environ["USERNAME"]) + r"|Users[\\/]\w+", body, re.I)}))
diagram = re.search(r"```mermaid\n(.*?)```", body, re.S).group(1)
mermaid = next(cr.glob("node_modules/mermaid/dist/mermaid.min.js"))
js = """
const { chromium } = require(process.argv[1] + '/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.addScriptTag({ path: process.argv[2] });
  const out = await page.evaluate(async (d) => {
    mermaid.initialize({ startOnLoad: false });
    const { svg } = await mermaid.render('m', d);
    document.body.innerHTML = svg;
    return [...document.querySelectorAll('svg text')].map((t) => t.textContent.trim()).filter(Boolean);
  }, process.argv[3]);
  console.log('mermaid texts:', JSON.stringify([...new Set(out)]));
  await browser.close();
})().catch((e) => { console.log('mermaid error:', e.message); process.exit(1); });
"""
done = subprocess.run(["node", "-e", js, cr.as_posix(), str(mermaid), diagram], capture_output=True)
sys.stdout.flush()
sys.stdout.buffer.write(done.stdout + done.stderr)
