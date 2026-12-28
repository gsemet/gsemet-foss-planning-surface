"""CR-702 C7: the whole printed address, opened in Chromium on a throwaway copy of docs/demo.
Keys and local paths are redacted in all output.

usage: uv run --offline --no-project --with playwright python -I browser.py \
       <head worktree> <base worktree> <data folder> <screenshot>
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
spec = importlib.util.spec_from_file_location("evidence", Path(__file__).with_name("evidence.py"))
e = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e)
SHOT = Path(sys.argv[4])

w = e.World("br", e.T3_VAR)
board = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
try:
    opened = w.cli("head", "open", str(w.ready[0]), "--default-branch", "main")
    opened.show("open")
    address = e.one_link("C7 the address as open printed it", opened)
    print(f"  opened in the browser, whole: {w.redact(address)}")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 800}, locale="en-US")
        page = context.new_page()
        answers: list[tuple[int, str]] = []
        page.on("response", lambda r: answers.append((r.status, r.url)))
        errors: list[str] = []
        page.on("pageerror", lambda x: errors.append(str(x)))
        welcomes: list[str] = []

        def socket(ws) -> None:
            ws.on("framereceived", lambda f: welcomes.extend(
                [f] if isinstance(f, str) and '"access"' in f else []))

        page.on("websocket", socket)
        page.goto(address)
        page.get_by_text("mobile-app", exact=False).first.wait_for(state="attached", timeout=60000)
        page.wait_for_timeout(2500)
        final = page.url
        print(f"  first answer: {answers[0][0]} {w.redact(answers[0][1])}")
        print(f"  final address: {w.redact(final)}")
        parts = urlsplit(final)
        query = parse_qs(parts.query)
        e.check("C7 final address holds p=mobile-app", query.get("p") == ["mobile-app"])
        e.check("C7 final address ends #t3progress", final.endswith("#t3progress"))
        e.check("C7 final address holds no k and no key",
                "k" not in query and w.state()["read_key"] not in final)
        access = [re.findall(r'"access":\s*"(\w+)"', f) for f in welcomes]
        print(f"  access in the socket's welcome frame(s): {access}")
        e.check("C7 read-only mode: the socket opens with access read",
                bool(access) and all(a == ["read"] for a in access))
        cookies = context.cookies()
        names = [c["name"] for c in cookies]
        print(f"  cookies: {names}")
        e.check("C7 the only cookie is the read-only one, holding the read key",
                len(cookies) == 1 and names[0].endswith("_read")
                and cookies[0]["value"] == w.state()["read_key"])
        for op in ("board.stop", "seats.register"):
            status, text = page.evaluate(
                """async (op) => {
                    const r = await fetch(`/api/v1/call/${op}`, {method: 'POST',
                        headers: {'Content-Type': 'application/json'}, body: '{}'});
                    return [r.status, await r.text()];
                }""",
                op,
            )
            print(f"  write {op} from the page -> {status}: {w.redact(text[:160])}")
            e.check(f"C7 read-only mode: {op} from the page is refused",
                    status == 403 and "read-only" in text)
        text = page.inner_text("body")
        marks = [x for x in text.splitlines() if "read" in x.lower() or "only" in x.lower()]
        print(f"  lines of the page naming read or only: {marks}")
        print(f"  document title: {page.title()}")
        print("  page text, first 40 lines:")
        for line in [x for x in text.splitlines() if x.strip()][:40]:
            print("    " + w.redact(line))
        controls = page.evaluate(
            """() => [...document.querySelectorAll('button')].filter(b => b.offsetParent)
                .map(b => [(b.innerText || b.getAttribute('aria-label') || '').trim()
                    .replace(/\\s+/g, ' '), b.disabled]).slice(0, 40)"""
        )
        print(f"  visible buttons (name, disabled): {controls}")
        named = [x for x in text.splitlines() if str(Path.home().name).lower() in x.lower()]
        print(f"  lines holding the login name: {len(named)}: {[x.lower().replace(Path.home().name.lower(), '<login>') for x in named][:5]}")
        # the Project card shows this machine's paths (the board as before the CR): the demo
        # copy's folder is shown as a made-up one before the screenshot
        left = page.evaluate(
            """([folder, login]) => {
                const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
                for (let n = walk.nextNode(); n; n = walk.nextNode()) {
                    let t = n.textContent.replaceAll('\\\\', '/');
                    const at = t.toLowerCase().indexOf(folder.toLowerCase());
                    if (at >= 0) n.textContent = 'C:/demo' + t.slice(at + folder.length);
                }
                document.querySelectorAll('[title]').forEach(x => x.removeAttribute('title'));
                const all = document.body.innerText + [...document.querySelectorAll('[title]')]
                    .map(x => x.title).join(' ');
                return all.toLowerCase().includes(login.toLowerCase());
            }""",
            [w.data.as_posix(), Path.home().name],
        )
        e.check("C7 the screenshot's page holds no home folder or login name", not left)
        e.check("C7 no page error", not errors, "; ".join(errors)[:200])
        page.screenshot(path=str(SHOT))
        browser.close()
finally:
    w.stop()
    board.end()
    e.rmtree(w.data)
print(f"\nFAILED CHECKS: {len(e.failures)}")
for f in e.failures:
    print(f"  - {f}")
