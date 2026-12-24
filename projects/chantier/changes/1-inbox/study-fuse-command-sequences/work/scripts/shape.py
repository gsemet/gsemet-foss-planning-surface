"""The recorded first request of every session (records `api-request-shape`, `api-request-blob`, `attachment`): characters by part."""
import pickle
from lib import *
import glob
rows = []
def one(path, folder, main, meta):
    shape = None; blobs = []; atts = []; tok = None; model = None; first = None; ver = None; late = []; second = None; n = 0; route=None
    for line in open(path, encoding="utf-8", errors="replace"):
        try: r = json.loads(line)
        except ValueError: continue
        t = r.get("type")
        if t == "api-request-shape" and shape is None: shape = r["shape"]
        elif t == "api-request-blob": (blobs if n == 0 else late).append(r["message"])
        elif t == "attachment":
            ren = r.get("rendered") or []
            size = sum(len(x) if isinstance(x, str) else len(x.get("text", "") or json.dumps(x)) for x in ren)
            a = r["attachment"]
            extra = {k: (len(v) if isinstance(v, (list, dict, str)) else v) for k, v in a.items()}
            if a.get("type") == "instructions":
                extra["files"] = [(Path(str(f.get("path", ""))).name, len(json.dumps(f, ensure_ascii=False)), f.get("type")) for f in a.get("files", []) if isinstance(f, dict)]
            (atts if n == 0 else late).append((a.get("type"), size, extra))
        elif t == "user" and first is None and not r.get("isMeta"):
            first = b.text_of(r["message"]["content"])
        elif t == "assistant":
            m = r["message"]
            if m.get("model") == "<synthetic>" or not m.get("usage"): continue
            n += (tok is None) or (m["id"] != mid)
            if tok is None:
                mid = m["id"]; tok = costs._tokens(m["usage"], path, 0); model = m["model"]; ver = r.get("version"); ep = r.get("entrypoint")
            elif m["id"] != mid and second is None:
                second = costs._tokens(m["usage"], path, 0); break
    if shape is None or tok is None: return
    role, what = role_of(first or "", meta)
    rows.append({"folder": folder, "main": main, "meta": meta, "role": role, "tokens": sum(tok[:4]), "read": tok[3], "second": sum(second[:4]) if second else None,
                 "model": model, "version": ver, "entry": ep, "first_len": len(first or ""),
                 "system": [len(s.get("text", "")) for s in shape["system"]],
                 "tools": {t["name"]: (0 if t.get("defer_loading") else len(json.dumps(t, ensure_ascii=False))) for t in shape["tools"]},
                 "blobs": [(m.get("role"), [(c.get("type"), len(c.get("text", "")) or len(json.dumps(c, ensure_ascii=False))) for c in m["content"]] if isinstance(m.get("content"), list) else [("text", len(m.get("content") or ""))]) for m in blobs],
                 "late": [(m.get("role"), [(c.get("type"), len(c.get("text", "")) or len(json.dumps(c, ensure_ascii=False)), ((c.get("tool") or {}).get("definition") or {}).get("name")) for c in m["content"]] if isinstance(m.get("content"), list) else []) if isinstance(m, dict) else m for m in late],
                 "atts": atts, "path": str(path)})
for path, main, folder, meta in b.transcripts(PROJECTS, None):
    one(path, folder, main, meta)
pickle.dump(rows, open(Path(sys.argv[1]), "wb"))
print(len(rows), "sessions with a recorded first request")
for k, v in Counter((r["folder"][-45:], r["main"], r["role"], r["version"]) for r in rows).most_common(70): print(v, k)
