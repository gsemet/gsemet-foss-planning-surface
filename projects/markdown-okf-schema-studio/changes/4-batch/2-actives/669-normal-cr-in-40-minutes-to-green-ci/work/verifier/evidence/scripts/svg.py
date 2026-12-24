import sys, pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1240, 'height': 640})
    pg.goto(pathlib.Path(sys.argv[1]).as_uri()); pg.screenshot(path=sys.argv[2]); b.close()
