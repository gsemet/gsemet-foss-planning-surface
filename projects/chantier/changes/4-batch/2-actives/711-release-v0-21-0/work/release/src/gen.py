HEAD = '<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#fff;font-family:Segoe UI,Arial,sans-serif}.l{font-size:18px;font-weight:600;color:#333;padding:0 0 6px}.c{overflow:hidden;position:relative}.c img{position:absolute;transform-origin:0 0}.r{display:flex;gap:24px;padding:12px}</style>'
def crop(src, x, y, w, h, s, nat, label=""):
    lab = f'<div class="l">{label}</div>' if label else ""
    return f'<div>{lab}<div class="c" style="width:{w*s:.0f}px;height:{h*s:.0f}px"><img src="{src}" style="width:{nat}px;left:{-x*s:.1f}px;top:{-y*s:.1f}px;transform:none;width:{nat*s:.1f}px"></div></div>'
def page(name, *parts):
    open(name, "w", encoding="utf-8").write(HEAD + '<div class="r">' + "".join(parts) + "</div>")
page("rename.html", crop("notif.png",280,266,764,126,.72,2824,"Before"), crop("notif.png",1707,266,764,126,.72,2824,"After"))
page("rounds.html", crop("rounds-before.png",526,388,196,167,2.4,1400,"Before"), crop("rounds.png",526,388,196,167,2.4,1400,"After"))
page("share.html", crop("share.png",281,1005,1087,360,1,1400))
term = """$ chantier surface read
no Chantier Board runs on this surface: links are the forge's pages or folder paths
harbor: batch-07 paused (stack), 1 of 1 merged, spent $52.40 of $50.00; inbox 0, backlog 0
  waits for you:
    batch-07 exceeded the budget: $52.40 of $50.00
orchard: batch-04 running (parallel), 0 of 3 merged, spent $31.50 of $80.00
  waits for you:
    CR-2 "Add a login page" [merge]: https://example.com/orchard/pull/12
  queued:
    CR-3 "Sort the search results" [queued]
  blocked:
    CR-1 "Import the price list" [blocked]"""
open("chief.html","w",encoding="utf-8").write('<!doctype html><meta charset="utf-8"><body style="margin:0;background:#1e1e1e"><pre style="margin:0;padding:24px;color:#ddd;font:18px/1.55 Consolas,monospace">' + term.replace("$ chantier","<b style=\'color:#7fd6a2\'>$</b> chantier",1) + "</pre>")
