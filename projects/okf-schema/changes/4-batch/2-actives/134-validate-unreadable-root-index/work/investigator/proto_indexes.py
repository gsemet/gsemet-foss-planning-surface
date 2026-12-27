"""Throwaway pytest plugin: give the public-spec test indexes a list of links.

Used with proto_w25_w28 to see what still fails in tests/test_public_specs.py once
``add_indexes`` writes real entries.
"""

from pathlib import Path


def _entries(folder: Path, title: str) -> str:
    links = [
        p.relative_to(folder).as_posix()
        for p in sorted(folder.rglob("*.md"))
        if p.name not in {"index.md", "log.md"}
        and not p.relative_to(folder).parts[0].startswith(("_", "."))
    ]
    body = "".join(f"- [{link}]({link})\n" for link in links)
    return f"# {title}\n\n{body}"


def pytest_collection_modifyitems(config, items):
    for item in items:
        module = item.module
        if module.__name__.endswith("test_public_specs"):
            break
    else:
        return

    def add_indexes(bundle: Path) -> None:
        for folder in {bundle} | {path.parent for path in bundle.rglob("*.md")}:
            relative = folder.relative_to(bundle)
            if relative.parts and relative.parts[0].startswith(("_", ".")):
                continue
            index = folder / "index.md"
            if index.exists():
                continue
            text = _entries(folder, folder.name)
            if folder == bundle:
                text = '---\nokf_version: "0.3"\n---\n\n' + text
            index.write_text(text, encoding="utf-8")

    module.add_indexes = add_indexes
