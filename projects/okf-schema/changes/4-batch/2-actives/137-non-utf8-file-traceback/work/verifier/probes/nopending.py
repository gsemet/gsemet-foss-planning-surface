"""C4: lint/update --check/--diff exit codes when nothing but the broken file is at stake."""

from concurrent.futures import ThreadPoolExecutor

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed"
good = (seed / "kb/concepts/broken.md").read_bytes()


def with_line(line):
    return good.replace(b"tags: [probe]\n", b"tags: [probe]\n" + line + b"\n")


VARIANTS = {
    "clean": good,
    "yaml": good.replace(b"title: Broken", b"title: [unclosed"),
    "u8-fm": good.replace(b"title: Broken", b"title: caf\xe9"),
    "u8-body": good.replace(b"needle.", b"needle caf\xe9."),
    "utf16": good.decode().replace("\n", "\r\n").encode("utf-16"),
    "date": with_line(b"when: 2026-13-45"),
    "time": with_line(b"when: 2026-01-01T25:00:00"),
}
COMMANDS = {
    "lint --check": ["okf-schema", "lint", "--path", "kb", "--check"],
    "lint --diff": ["okf-schema", "lint", "--path", "kb", "--diff"],
    "kb update --check": ["okfkb", "update", "--check", "kb"],
    "kb update --diff": ["okfkb", "update", "--diff", "kb"],
}


def one(variant):
    work = fresh(f"np-{variant}", seed)
    put(work / "kb/concepts/broken.md", VARIANTS[variant])
    cells = []
    for name, argv in COMMANDS.items():
        for side in ("head", "base") if variant in ("clean", "yaml") else ("head",):
            before = snap(work)
            code, out, err = run(side, work, *argv)
            pending = [ln.strip()[-60:] for ln in out.splitlines() if ln.startswith(("---", "Would", "would"))]
            cells.append(f"  {variant:8} {name:18} {side} x{code} tb={tb(out, err)} written={changed(before, snap(work))}"
                         f" {pending[:3]}")
    return "\n".join(cells)


with ThreadPoolExecutor(7) as pool:
    print("\n".join(pool.map(one, VARIANTS)))
