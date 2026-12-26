"""`chantier environments` (the worktree's) on hand-written root files of a scratch surface.
C3: the list the page wrote against the same list written by hand. C4: each refusal's words."""

import os
import subprocess
import sys

from setup_text import ROOT_FILE
from lib_paths import WORKTREE, root_file, surface

name = sys.argv[1]
path = root_file(name)
home = surface(name).parent / "home"
env = {
    **{k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "CHANTIER_PROJECT")},
    "HOME": str(home), "USERPROFILE": str(home), "CHANTIER_ROOT": str(surface(name)),
    "PYTHONUTF8": "1",
    "UV_CACHE_DIR": subprocess.run(["uv", "cache", "dir"], capture_output=True, text=True,
                                   check=True).stdout.strip(),
}


def environments(text):
    path.write_bytes(text.encode("utf-8"))
    done = subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(WORKTREE), "chantier", "--project",
         str(surface(name) / "projects" / "shop-api"), "environments"],
        env=env, capture_output=True, text=True, encoding="utf-8", cwd=surface(name),
    )
    out = (done.stdout + done.stderr).replace(str(surface(name)).replace("\\", "/"), "<surface>")
    return done.returncode, out.strip()


if sys.argv[2] == "same":
    paged = path.read_text("utf-8")
    hand = """environments:
- main: yes
  slots: 3
  name: "Workstation"
  tags: [linux, fast]
- name: "Laptop"
  slots: 2
  about: 'often closed in the evening'
  tags:
    - mac
- slots: 4
  tags:
  - gpu
  - windows
  name: Rig
  about: under the stairs
"""
    a, b = environments(paged), environments(hand)
    print("page-written file ->", a[0])
    print(a[1])
    print("hand-written same list ->", b[0])
    print(b[1])
    print("SAME:", a == b)
    path.write_bytes(paged.encode("utf-8"))
else:
    head = "environments:\n"
    one = "  - name: Mac\n    slots: 1\n"
    for label, text in (
        ("no name", head + "  - slots: 2\n"),
        ("equal names", head + one + "  - name: mac\n    slots: 1\n"),
        ("slots many", head + "  - name: Mac\n    slots: many\n"),
        ("no slots", head + "  - name: Mac\n"),
        ("two marks", head + one + "    main: yes\n  - name: B\n    slots: 1\n    main: yes\n"),
        ("empty entry", head + "  - {}\n"),
        ("bare dash", head + "  -\n"),
    ):
        code, out = environments(text)
        print(f"== {label}: exit {code}")
        print(out[:600])
    path.write_bytes(ROOT_FILE.encode("utf-8"))
