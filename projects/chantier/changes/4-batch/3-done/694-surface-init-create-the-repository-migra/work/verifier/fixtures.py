"""A small clone that plans in its own folder, and its project in a surface: `make(name, surface)`.
`refused(...)` runs both forms of migrate and fingerprints the clone and the project."""

from h import ROOT, ch, git, tree, write

GONE = (r"changes/\.lifecycle\.lock",)


def surface(name: str) -> None:
    git("init", "--bare", "-q", f"{name}.git", cwd=ROOT, quiet=True)
    git("clone", "-q", ROOT / f"{name}.git", name, cwd=ROOT, quiet=True)
    write(ROOT / name, {"README.md": f"# {name}\n"})
    git("add", "-A", cwd=ROOT / name, quiet=True)
    git("commit", "-qm", "start", cwd=ROOT / name, quiet=True)
    git("push", "-q", "-u", "origin", "main", cwd=ROOT / name, quiet=True)


def make(name: str, s: str = "s", crs: tuple[str, ...] = ("Alpha",)) -> None:
    git("init", "--bare", "-q", f"{name}.git", cwd=ROOT, quiet=True)
    git("clone", "-q", ROOT / f"{name}.git", name, cwd=ROOT, quiet=True)
    clone = ROOT / name
    write(clone, {"README.md": f"# {name}\n", "AGENTS.md": "# AGENTS.md\n"})
    git("add", "-A", cwd=clone, quiet=True)
    git("commit", "-qm", "start", cwd=clone, quiet=True)
    git("push", "-q", "-u", "origin", "main", cwd=clone, quiet=True)
    git("remote", "set-head", "origin", "main", cwd=clone, quiet=True)
    ch("init", cwd=clone, check=True, quiet=True)
    for title in crs:
        ch("file", f"{title} text", "--title", title, cwd=clone, check=True, quiet=True)
    project = ROOT / s / "projects" / name
    ch("--project", project, "init", "--remote", ROOT / f"{name}.git", cwd=ROOT / s, check=True, quiet=True)


def prints(name: str, s: str = "s") -> tuple[dict[str, str], dict[str, str]]:
    clone, project = ROOT / name, ROOT / s / "projects" / name
    return (
        tree(clone) if clone.exists() else {},
        tree(project, skip=GONE) if project.exists() else {},
    )


def refused(label: str, name: str, s: str = "s", project: object = None, forms=("dry", "yes")) -> None:
    print(f"### {label}")
    at = project or ROOT / s / "projects" / name
    before = prints(name, s)
    for form in forms:
        ch("--project", at, "migrate", *(["--yes"] if form == "yes" else []), cwd=ROOT / s)
    print("clone and surface project unchanged:", prints(name, s) == before, "\n")


def dry(label: str, name: str, s: str = "s") -> None:
    print(f"### {label}")
    ch("--project", ROOT / s / "projects" / name, "migrate", cwd=ROOT / s)
