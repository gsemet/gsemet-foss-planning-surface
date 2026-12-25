# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The planning sync publishes the root file the page saved: the bare origin holds it."""

import subprocess
import sys

from lib import board, click, put, surface, wait

url, name = sys.argv[1], sys.argv[2]
s = surface(name)
home = s.parent / "home"
(home / ".gitconfig").write_text("[user]\n\tname = demo\n\temail = demo@example.com\n", encoding="utf-8")


def git(cwd, *args):
    done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    return (done.stdout + done.stderr).strip()


with board(url, name, height=1500) as page:
    put(page, 1, "slots", "7")
    click(page, "[data-save]")
    for _ in range(40):
        page.wait_for_timeout(1000)
        if "slots: 7" in git(s.parent / "o.git", "show", "main:chantier.yaml"):
            break
    print("origin log:", git(s.parent / "o.git", "log", "--oneline", "-4", "main"))
    print("origin files of the last commits:", git(s.parent / "o.git", "log", "--name-only", "--format=%s", "-3", "main"))
    print("origin chantier.yaml:")
    print(git(s.parent / "o.git", "show", "main:chantier.yaml"))
    print("status:", git(s, "status", "--short"))
