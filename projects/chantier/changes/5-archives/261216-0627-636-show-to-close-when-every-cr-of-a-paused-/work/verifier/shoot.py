# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe for CR-636: the Costs page of shop-api on a temporary demo with a paused batch.
usage: shoot.py <checkout> <out> <ended|open> <scratch-folder>
Takes costs-open-{pc,phone}.png and the 'Copy as image' PNG (copy-{pc,phone}.png)."""
import base64, json, shutil, sys, tempfile
from pathlib import Path

checkout, out, case, scratch = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds  # noqa: E402

demo = scratch / f"demo-{case}"
if demo.exists():
    shutil.rmtree(demo)
shutil.copytree(checkout / "docs" / "demo", demo)
bj = demo / "projects" / "shop-api" / "changes" / "4-batch" / "batch.json"
b = json.loads(bj.read_text("utf-8"))
b["status"] = "paused"
if case == "ended":
    kinds = ["merged", "done", "cancelled", "abandoned"]
    for i, c in enumerate(b["crs"]):
        c["status"] = kinds[i % 4] if c["id"] != "CR-141" else "merged"
        c["phase"] = None
        c["waits"] = []
        c["blocked_reason"] = None
bj.write_text(json.dumps(b, indent=2), "utf-8")

ds.Cfg.root = checkout
ds.Cfg.demo = demo
ds.Cfg.out = out.resolve()
ds.Cfg.only = {"costs-open"}

PATCH = """() => { window.__png = null; const w = navigator.clipboard.write.bind(navigator.clipboard);
 navigator.clipboard.write = async (items) => { window.__png = await items[0].getType('image/png').then(b => new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); })); }; }"""

def hook(page, name, size):
    page.evaluate(PATCH)
    page.locator("[data-copy-receipt]").click()
    page.wait_for_function("() => window.__png", timeout=20000)
    data = page.evaluate("() => window.__png").split(",", 1)[1]
    (ds.Cfg.out / f"copy-{size}.png").write_bytes(base64.b64decode(data))
    print("wrote copy", size)
    page.wait_for_timeout(3500)  # the toast leaves
    page.locator(".ticket").evaluate("el => el.scrollIntoView({block: 'start'})")
    page.wait_for_timeout(400)

ds.Cfg.out.mkdir(parents=True, exist_ok=True)
ds.Cfg.hook = hook
ds.run(sys.executable, "-m", "playwright", "install", "chromium")
work = Path(tempfile.mkdtemp(prefix="chantier-docs-"))
proc = None
try:
    ds.set_scrub(work)
    surface = ds.make_surface(work)
    home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    ds.capture(url)
finally:
    if proc is not None:
        ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
