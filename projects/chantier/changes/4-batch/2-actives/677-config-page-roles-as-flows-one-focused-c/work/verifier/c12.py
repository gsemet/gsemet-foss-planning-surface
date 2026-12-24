"""C12: the whole path by the keyboard alone, then 375 px in every state of the page."""

from lib import FILE, Board, read
from scratch import PROJECT_YAML

FILE.write_bytes(PROJECT_YAML.encode())
AT = """() => { const e = document.activeElement; return [e.tagName, e.dataset.roleCard || e.dataset.key || e.dataset.choose || e.dataset.hostPick || e.dataset.jump || '',
  (e.innerText || e.value || '').replace(/\\s+/g, ' ').slice(0, 50), getComputedStyle(e).outlineStyle, getComputedStyle(e).boxShadow.slice(0, 30)] }"""

b = Board()
b.open(hash_="&transport=http")


def tab_to(want, limit=200, key="Tab"):
    for n in range(1, limit):
        b.page.keyboard.press(key)
        at = b.page.evaluate(AT)
        if at[1] == want:
            return n, at
    raise SystemExit(f"never reached {want}")


press = lambda k: (b.page.keyboard.press(k), b.page.wait_for_timeout(200))
print("to the investigator card:", tab_to("rc-investigator") if False else tab_to("investigator"))
press("Enter")
print("open:", b.card("investigator").get_attribute("aria-expanded"), "| focus stays:", b.page.evaluate(AT)[1])
print("to its first choice:", tab_to("pick-model-0"))
press("Enter")
print("menu open:", b.page.locator(".mdl-menu").count(), "| focus:", b.page.evaluate(AT)[:3])
press("Escape")
print("after Escape: menu", b.page.locator(".mdl-menu").count(), "| focus:", b.page.evaluate(AT)[1])
press("Enter")
print("to Newest Haiku by arrows:", tab_to("opt-newest-haiku", 20, "ArrowDown"))
press("Enter")
b.settle()
print("row now:", b.rows("model")[0], "| focus after choosing:", b.page.evaluate(AT)[:3])
print("to Save:", tab_to("save"))
press("Enter")
b.settle(2500)
print("dock:", b.dock()[:200])
print("file:", read().split("hosts:")[1])
print("page errors:", b.errors)
b.close()

print("== 375 px")
b = Board(375, 800, True)
b.open(hash_="&transport=http")
WIDE = """() => { const w = document.documentElement.clientWidth; const bad = [...document.querySelectorAll('.config *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > w + 0.5 || r.left < -0.5) && !e.closest('.vh') && !e.classList.contains('vh'); }).map(e => e.tagName + '.' + e.className).slice(0, 4);
  const m = document.querySelector('.main'); return { w, doc: document.documentElement.scrollWidth, main: [m.scrollWidth, m.clientWidth], outside: bad }; }"""
worst = []


def wide(label):
    got = b.page.evaluate(WIDE)
    over = got["doc"] > got["w"] or got["main"][0] > got["main"][1] or got["outside"]
    over and worst.append((label, got))
    return got


for host in ("t3code", "claude", "copilot"):
    b.host(host)
    b.focus("coder")
    print(host, "editor:", wide(f"{host} editor"))
    for role in b.page.locator("[data-role-card]").evaluate_all("els => els.map(e => e.dataset.roleCard)"):
        b.focus(role)
        b.page.locator(".ed [data-details]").click()
        wide(f"{host} {role} details")
        b.page.locator(".ed [data-details]").click()
        b.page.locator('.ed [data-pick="model"][data-index="0"]').click()
        wide(f"{host} {role} menu")
        if b.page.locator(".mdl-menu [data-exact]").count():
            b.page.click(".mdl-menu [data-exact]")
            wide(f"{host} {role} pinned menu")
        b.page.keyboard.press("Escape")
print("flows' columns:", b.page.locator(".flow").first.evaluate("e => getComputedStyle(e).display + ' ' + getComputedStyle(e).gridTemplateColumns"),
      "| arrows shown:", sum(1 for a in b.page.locator(".arr").all() if a.is_visible()))
b.host("t3code")
b.focus("coder")
b.choose("model", 0, "newest-opus")
print("save bar:", wide("save bar"), b.dock()[:90])
print("states that overflow:", worst[:8], "count", len(worst))
print("page errors:", b.errors)
b.close()
FILE.write_bytes(PROJECT_YAML.encode())
