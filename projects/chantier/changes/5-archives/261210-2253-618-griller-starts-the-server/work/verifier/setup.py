"""Verifier's probe helper: build the THROWAWAY external planning surface (own git repository,
own bare remote, own code repository) under work/scratch/verifier/v."""

from __future__ import annotations

import socket
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "scratch" / "verifier"
V = BASE / "v"


def sh(*args: str, cwd: Path) -> str:
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=True)
    return p.stdout.strip()


def repo(path: Path) -> None:
    path.mkdir(parents=True)
    sh("git", "init", "--quiet", "-b", "main", ".", cwd=path)
    sh("git", "config", "user.name", "probe", cwd=path)
    sh("git", "config", "user.email", "probe@example.com", cwd=path)


def publish(path: Path, bare: Path) -> None:
    bare.mkdir(parents=True)
    sh("git", "init", "--quiet", "--bare", "-b", "main", ".", cwd=bare)
    sh("git", "add", ".", cwd=path)
    sh("git", "commit", "--quiet", "-m", "init", cwd=path)
    sh("git", "remote", "add", "origin", str(bare), cwd=path)
    sh("git", "push", "--quiet", "-u", "origin", "main", cwd=path)
    sh("git", "remote", "set-head", "origin", "main", cwd=path)


def main() -> None:
    V.mkdir(parents=True)
    code = V / "c"
    repo(code)
    (code / "app.py").write_text("X = 1\n")
    (code / "AGENTS.md").write_text("# Rules\n\nDefault branch: `main`.\n")
    publish(code, V / "co.git")
    surface = V / "s"
    repo(surface)
    (surface / "AGENTS.md").write_text("# Surface rules\n\nPlan on the default branch.\n")
    demo = surface / "projects" / "demo"
    demo.mkdir(parents=True)
    (demo / "checkout.yml").write_text("repo: ../../../c\nworktrees: ../../../wt\n")
    (demo / "project.md").write_text(f"# demo\n\n- Remote: {V / 'co.git'}\n")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    (surface / "chantier.yaml").write_text(f"board:\n  port: {port}\n")
    publish(surface, V / "o.git")
    print(f"built; board port {port}")


if __name__ == "__main__":
    main()
