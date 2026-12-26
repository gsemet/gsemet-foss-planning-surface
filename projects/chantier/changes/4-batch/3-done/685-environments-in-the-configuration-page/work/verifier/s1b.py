# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""How long after Save the bar goes away, for a change of the machines."""

import sys
import time

from lib import board, dock, put, root_file, rows

url, name = sys.argv[1], sys.argv[2]
with board(url, name, height=1500) as page:
    for slots in ("7", "3"):
        t = time.time()
        put(page, 0, "slots", slots)
        page.wait_for_selector(".savebar [data-save]:not([disabled])")
        print("bar after", round(time.time() - t, 1), "s (includes the 1.5 s pause)")
        t = time.time()
        page.locator("[data-save]").click()
        page.wait_for_selector(".savebar", state="detached", timeout=60000)
        print("saved and redrawn after", round(time.time() - t, 2), "s; dock:", dock(page)["notes"])
        print(f"slots: {slots}" in root_file(name).read_text("utf-8"), rows(page)[0])
