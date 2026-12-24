"""C1, C2, C3, C19, C21 on the page of the scratch project."""

from lib import Board

b = Board()
page = b.open()

print("== C1 parts in order")
print("tab bar / role=tab count:", page.locator('[role="tablist"], [role="tab"]').count())
print("title row:", " | ".join(page.locator("#batch-mode, .phead, .bmode").first.inner_text().split("\n")))
print(
    "config children:",
    page.eval_on_selector(
        ".config",
        """el => [...el.children].flatMap(c => c.id === 'cfg-team'
             ? [...c.children].map(x => x.className + (x.dataset.flow ? ':' + x.dataset.flow : ''))
             : [c.tagName + '.' + c.className])""",
    ),
)
print("jumps:", page.locator(".jumps button").all_inner_texts())
top = lambda s: page.eval_on_selector(s, "el => Math.round(el.getBoundingClientRect().top)")
for jump, target in (("settings", "#cfg-settings"), ("team", "#cfg-team")):
    before = top(target)
    page.click(f'[data-jump="{jump}"]')
    b.settle()
    print(f"jump {jump}: top of {target} {before} -> {top(target)} (viewport 900)")
for hash_, target in (("#limits", "#cfg-settings"), ("#timing", "#cfg-waiting")):
    b.open(hash_)
    b.settle()
    print(f"{hash_}: top of {target} = {top(target)}; url kept: {page.url.endswith(hash_)}")
# a hash changed on the open page
b.open()
page.evaluate("location.hash = '#timing'")
b.settle()
print(f"hashchange #timing: top of #cfg-waiting = {top('#cfg-waiting')}")

b.open()
print("== flows")
for sec in page.locator(".fsec").all():
    head = sec.locator("h2").inner_text()
    sub = sec.locator(".sub").inner_text()
    steps = [
        s.get_attribute("data-role-card") or "[dashed] " + s.inner_text().replace("\n", " / ")
        for s in sec.locator(".flow .card-role").all()
    ]
    when = sec.locator(".when").all_inner_texts()
    print(f"{head} | {sub} | {steps} {when}")

print("== C2 one card per role")
view = b.view()
for host in ("t3code", "claude", "copilot"):
    b.host(host)
    roles = [r["role"] for r in view["hosts"][host]["roles"]]
    cards = page.eval_on_selector_all(
        "[data-role-card]", "els => els.map(e => e.dataset.roleCard)"
    )
    print(
        host,
        "roles",
        len(roles),
        "cards",
        len(cards),
        "missing",
        sorted(set(roles) - set(cards)),
        "extra",
        sorted(set(cards) - set(roles)),
        "dup",
        sorted({c for c in cards if cards.count(c) > 1}),
        "study-driver" in " ".join(cards),
    )
    study = page.locator('.fsec[data-flow="study"] [data-role-card]')
    print("  study flow:", [s.get_attribute("data-role-card") for s in study.all()])

print("== C3 cards without a click")
for host, names in (("t3code", ["coder", "cr-driver", "spec-critic"]), ("claude", ["coder"])):
    b.host(host)
    for n in names:
        print(host, n, "->", " / ".join(b.card(n).inner_text().split("\n")))
    print("  logos:", [b.card(n).locator("svg.logo, .logo").count() for n in names])

print("== C21 no Other settings / Files read")
body = page.locator(".config").inner_text()
for word in ("Other settings", "Files read"):
    print(word, "present:", word.lower() in body.lower())
print("details.catalog / .others:", page.locator("details.catalog, .others, .files").count())
b.host("t3code")
for role in ("coder", "researcher", "cr-driver"):
    b.focus(role)
    det = page.locator(".ed details")
    print(role, "details open before click:", det.get_attribute("open") is not None, "count", det.count())
    det.locator("summary").click()
    print("  ", " / ".join(det.inner_text().split("\n")))
    print("   agent input:", det.locator("[data-agent]").count())

print("== C19 Claude Code menu")
b.host("claude")
b.focus("coder")
print("rows:", b.rows())
page.click('.ed [data-pick="model"][data-index="0"]')
menu = page.locator(".mdl-menu")
print("menu:", " / ".join(menu.inner_text().split("\n")))
print("pin buttons:", menu.locator("[data-exact]").count(), "typed:", menu.locator("[data-typed]").count())
page.keyboard.press("Escape")
b.host("t3code")
b.focus("coder")
page.click('.ed [data-pick="model"][data-index="0"]')
print("t3 menu:", " / ".join(menu.inner_text().split("\n")))
page.click(".mdl-menu [data-exact]")
print("t3 pinned menu:", " / ".join(menu.inner_text().split("\n")), "typed:", menu.locator("[data-typed]").count())
page.keyboard.press("Escape")
b.host("copilot")
b.focus("coder")
page.click('.ed [data-pick="model"][data-index="0"]')
page.click(".mdl-menu [data-exact]")
print("copilot pinned menu:", " / ".join(menu.inner_text().split("\n"))[:600])
print("copilot effort controls:", page.locator(".ed [data-effort]").count())

print("== Board Griller note")
b.open(host="t3code")
b.focus("board-griller")
print(page.locator(".ed .what").inner_text())
print("== dashed cards are not buttons")
print(page.eval_on_selector_all(".card-role.card-lead, .card-role[class*=lead]", "els => els.map(e => e.tagName + ' ' + e.getAttribute('aria-expanded'))"))
b.focus("coder")
b.card("coder").click()
page.wait_for_timeout(200)
print("click focused card closes editor:", page.locator(".ed").count() == 0, b.card("coder").get_attribute("aria-expanded"))
print("page errors:", b.errors)
b.close()
