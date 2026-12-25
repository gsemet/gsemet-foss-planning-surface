"""The "Waiting" section of each host, as the page shows it, beside what config.get gives."""

from lib import Board

b = Board()
b.open()
view = b.view()
for host in ("t3code", "claude", "copilot"):
    b.host(host)
    print("==", host)
    print(" | ".join(b.page.locator("#cfg-waiting").inner_text().split("\n")))
    print("timing_warnings:", view["hosts"][host].get("timing_warnings"))
print("page errors:", b.errors)
b.close()
