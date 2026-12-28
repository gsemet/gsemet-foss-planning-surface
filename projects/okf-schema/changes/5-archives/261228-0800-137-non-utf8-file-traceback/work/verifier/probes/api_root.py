"""C12: the same API functions with a root index.md, then a type schema, that cannot be read."""

from lib import HERE, fresh, put

from okf_schema import api

seed = HERE / "seed"
CALLS = {
    "validate_bundle": lambda kb: api.validate_bundle(kb),
    "validate_markdown_files": lambda kb: api.validate_markdown_files(
        [str(kb / "**" / "*.md")], kb / "_schema", bundle_root=kb),
    "list_bundle": api.list_bundle,
    "search_bundle": lambda kb: api.search_bundle(kb, "About"),
    "stats_bundle": api.stats_bundle,
    "graph_bundle": api.graph_bundle,
    "backlinks_bundle": lambda kb: api.backlinks_bundle(kb, ["concepts/target"]),
    "format_bundle": api.format_bundle,
    "lint_bundle": api.lint_bundle,
    "index_bundle": api.index_bundle,
    "rewrite_superseded_links": api.rewrite_superseded_links,
    "update_bundle": api.update_bundle,
}
root = (seed / "kb/index.md").read_bytes()
schema = (seed / "kb/_schema/Concept.schema.yaml").read_bytes()
base = (seed / "kb/_schema/Base.schema.yaml").read_bytes()
CASES = {
    "root index latin1": ("index.md", root + b"\ncaf\xe9\n"),
    "root index utf16": ("index.md", root.decode().encode("utf-16")),
    "root index date": ("index.md", root.replace(b"---\n", b"---\nwhen: 2026-13-45\n", 1)),
    "type schema latin1": ("_schema/Concept.schema.yaml", schema + b"\n# \xe9\n"),
    "Base schema date": ("_schema/Base.schema.yaml", base + b"\nzzz: 2026-13-45\n"),
}
for label, (rel, data) in CASES.items():
    failed = []
    for name, call in CALLS.items():
        work = fresh("api-root", seed)
        kb = work / "kb"
        put(kb / rel, data)
        try:
            call(kb)
        except Exception as exc:
            failed.append(f"{name}: {type(exc).__name__}: {str(exc)[:100]}")
        if (kb / rel).read_bytes() != data:
            failed.append(f"{name}: rewrote {rel}")
    print(f"{label:20} {len(CALLS)} functions; raised or rewrote: {failed}")
