"""Capture one element of a board page through headless Chrome's DevTools protocol.
usage: shot.py <url> <out.png> <profile dir> <css selector>
Masks nothing: the caller opens the image and looks before keeping it."""
import asyncio
import base64
import json
import subprocess
import sys
import time
import urllib.request

import websockets

URL, OUT, PROFILE, SEL, URL2 = sys.argv[1:6]
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 9341


async def main():
    proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                             f"--remote-debugging-port={PORT}", f"--user-data-dir={PROFILE}",
                             "--window-size=1200,900", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        page = None
        for _ in range(100):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
                page = next(t for t in tabs if t["type"] == "page")
                break
            except Exception:
                time.sleep(0.2)
        async with websockets.connect(page["webSocketDebuggerUrl"], max_size=50_000_000) as ws:
            n = 0

            async def call(method, **params):
                nonlocal n
                n += 1
                await ws.send(json.dumps({"id": n, "method": method, "params": params}))
                while True:
                    msg = json.loads(await ws.recv())
                    if msg.get("id") == n:
                        return msg.get("result", msg)

            await call("Page.enable")
            await call("Emulation.setDeviceMetricsOverride", width=1200, height=900,
                       deviceScaleFactor=1, mobile=False)
            await call("Emulation.setLocaleOverride", locale="en-US")
            await call("Page.navigate", url=URL)
            await asyncio.sleep(3)
            await call("Page.navigate", url=URL2)
            for _ in range(20):
                await asyncio.sleep(0.5)
                r = await call("Runtime.evaluate", returnByValue=True, expression=(
                    "(() => { const b = document.querySelector('[data-tab=\'limits\']');"
                    " if (!b) return false; b.click(); return true; })()"))
                if r.get("result", {}).get("value"):
                    break
            box = None
            for _ in range(60):
                await asyncio.sleep(0.5)
                r = await call("Runtime.evaluate", returnByValue=True, expression=(
                    f"(() => {{ const e = document.querySelector({json.dumps(SEL)});"
                    " if (!e || !document.querySelector('[data-limit-row=\"context.maximum\"]')) return null;"
                    " const b = e.getBoundingClientRect();"
                    " return {x: b.x, y: b.y + window.scrollY, w: b.width, h: b.height}; })()"))
                box = r.get("result", {}).get("value")
                if box:
                    break
            if not box:
                r = await call("Runtime.evaluate", returnByValue=True, expression=(
                    "location.pathname + location.search.replace(/k=[^&]*/, 'k=<key>') + location.hash"
                    " + ' | ' + document.body.innerText.slice(0, 400)"))
                print("element not found:", r.get("result", {}).get("value"))
                return
            await asyncio.sleep(1.0)
            shot = await call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                              clip={"x": box["x"], "y": box["y"], "width": box["w"],
                                    "height": box["h"], "scale": 1})
            open(OUT, "wb").write(base64.b64decode(shot["data"]))
            print(f"wrote {OUT} {box}")
    finally:
        proc.terminate()


asyncio.run(main())
