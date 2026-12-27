"""Tokens per character, by part, fitted on the first calls of every recorded session (least squares, no transcript text)."""
import pickle, sys, collections
import numpy as np
rows = pickle.load(open(sys.argv[1], "rb"))
def feats(r):
    tools = sum(r["tools"].values()); ntools = sum(v > 0 for v in r["tools"].values())
    sysc = sum(r["system"])
    att = collections.Counter()
    for a in r["atts"]: att[a[0]] += a[1]
    lists = att["skill_listing"] + att["agent_listing_delta"]
    names = att["deferred_tools_delta"]
    msg = sum(x[1] for m in r["blobs"] for x in m[1])
    return [tools, ntools, sysc, lists, names, msg - lists - names, 1.0]
use = [r for r in rows if r["version"] and tuple(map(int, r["version"].split("."))) >= (2, 1, 340) and r["blobs"]]
print(len(use), collections.Counter(r["model"] for r in use).most_common(6))
X = np.array([feats(r) for r in use]); y = np.array([r["tokens"] for r in use], float)
def fit(X, y, names):
    k, *_ = np.linalg.lstsq(X, y, rcond=None); e = X @ k - y
    print({n: round(float(v), 4) for n, v in zip(names, k)}, "median abs error", int(np.median(abs(e))), "p95", int(np.percentile(abs(e), 95)), "R2", round(1 - (e**2).sum() / ((y - y.mean())**2).sum(), 4))
    return k, e
names = ["tools", "n_tools", "system", "lists", "deferred_names", "other_msg", "const"]
fit(X, y, names)
A = np.column_stack([X[:, 0], X[:, 2] + X[:, 3] + X[:, 4] + X[:, 5], np.ones(len(X))]); k, e = fit(A, y, ["tools", "all_text", "const"])
for model in ("claude-sonnet-5-5", "claude-sonnet-5-6", "claude-opus-5-6", "claude-opus-5-5"):
    ix = [i for i, r in enumerate(use) if r["model"] == model]
    if len(ix) > 20: print(model, len(ix), end=" "); fit(A[ix], y[ix], ["tools", "all_text", "const"]); print("   ", end=""); fit(X[ix], y[ix], names)
