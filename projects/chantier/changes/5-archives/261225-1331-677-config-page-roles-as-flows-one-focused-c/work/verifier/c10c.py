"""C10/C11: a project with no planning surface: read-only page, every control disabled, no
"All projects". Run with the plain board's address."""

from lib import Board

b = Board()
base = __import__("lib").URL
b.page.goto(base + "&v=config&lang=en")
b.page.wait_for_selector('.config[data-key="config"]')
b.page.wait_for_timeout(1200)
for host in ("t3code", "claude", "copilot"):
    b.host(host)
    b.focus("coder")
    controls = b.page.locator(".config input, .config select, .config button.pick, .config button.addc, .config button.ic, .config [data-effort], .config [data-every-run], .config [data-inherit]")
    total = controls.count()
    enabled = controls.evaluate_all("els => els.filter(e => !e.disabled).map(e => e.outerHTML.slice(0, 90))")
    print(host, "controls:", total, "| enabled:", enabled)
print("banner:", b.page.locator(".config .note").all_inner_texts()[:3])
print("sections:", b.page.locator("#cfg-settings h3, #cfg-settings .fsec h2, #cfg-settings h2").all_inner_texts())
print("'All projects' shown:", "All projects" in b.text("#cfg-settings"))
print("save bar:", b.page.locator("[data-save]").count())
print("page errors:", b.errors)
b.close()
