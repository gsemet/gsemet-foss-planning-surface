"""Known gap 1: `okfkb update --check/--diff` writing index.md, head and base, fresh copy each."""

from concurrent.futures import ThreadPoolExecutor

from lib import HERE, changed, fresh, put, run, snap, tb
import nopending_variants as v

seed = HERE / "seed"


def one(job):
    variant, flag, side = job
    work = fresh(f"g-{variant}-{flag[2:]}-{side}", seed)
    put(work / "kb/concepts/broken.md", v.VARIANTS[variant])
    before = snap(work)
    code, out, err = run(side, work, "okfkb", "update", flag, "kb")
    return f"  {variant:8} update {flag:8} {side} x{code} tb={tb(out, err)} written={changed(before, snap(work))}"


JOBS = [(x, f, s) for x in v.VARIANTS for f in ("--check", "--diff") for s in ("head", "base")]
with ThreadPoolExecutor(8) as pool:
    print("\n".join(pool.map(one, JOBS)))
