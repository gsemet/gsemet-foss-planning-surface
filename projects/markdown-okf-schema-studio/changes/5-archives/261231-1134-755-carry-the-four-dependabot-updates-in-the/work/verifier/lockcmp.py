"""Compare the lock files of the Dependabot heads with those of the PR head and of its base.

usage: python -I lockcmp.py <worktree> <dl-917> <dl-915> <dl-918>
"""
import json
import subprocess
import sys
import tomllib


def show(worktree, ref, path):
    return subprocess.run(
        ["git", "-C", worktree, "show", f"{ref}:{path}"], capture_output=True, check=True
    ).stdout.decode("utf-8")


def npm(text):
    return {k: v.get("version") for k, v in json.loads(text)["packages"].items() if k}


def uv(text):
    out = {}
    for p in tomllib.loads(text)["package"]:
        out.setdefault(p["name"], set()).add(p.get("version"))
    return {k: ",".join(sorted(map(str, v))) for k, v in out.items()}


def compare(label, parse, base_text, dep_text, head_text, fork_text):
    base, dep, head, fork = map(parse, (base_text, dep_text, head_text, fork_text))
    bumps = {k for k in set(fork) | set(dep) if fork.get(k) != dep.get(k)}
    carried = sorted(k for k in bumps if head.get(k) == dep.get(k))
    missing = sorted(k for k in bumps if head.get(k) != dep.get(k))
    extra = sorted(k for k in set(base) | set(head) if base.get(k) != head.get(k) and k not in bumps)
    print(f"== {label}: {len(bumps)} version changes in the Dependabot PR, {len(carried)} identical at head")
    for k in missing:
        print(f"   DIFFERS {k}: base {base.get(k)} dependabot {dep.get(k)} head {head.get(k)}")
    for k in extra:
        print(f"   ONLY IN PR {k}: base {base.get(k)} head {head.get(k)}")


def main():
    wt, d917, d915, d918 = sys.argv[1:5]
    cases = [
        ("#917 package-lock.json", npm, "package-lock.json", f"{d917}/package-lock.json",
         "79c8a19352cd2ef80c6fde24cbb35b515d9402a8"),
        ("#915 examples/embed-vite/package-lock.json", npm, "examples/embed-vite/package-lock.json",
         f"{d915}/package-lock.json", "f3f4e05b1d501f09fe5214bf7081a795050441ea"),
        ("#918 uv.lock", uv, "uv.lock", f"{d918}/uv.lock", "3da1631217f004d6706b0d70b151aa88e8a2754e"),
    ]
    for label, parse, path, dep_file, sha in cases:
        # the commit each Dependabot branch starts from, as the forge gives it
        fork = subprocess.run(
            ["gh", "api", f"repos/gsemet/markdown-okf-schema-studio/commits/{sha}", "--jq", ".parents[0].sha"],
            capture_output=True, check=True, cwd=wt).stdout.decode().strip()
        print(f"   ({label}: dependabot head {sha[:9]}, its parent {fork[:9]})")
        with open(dep_file, encoding="utf-8") as fh:
            dep_text = fh.read()
        compare(label, parse, show(wt, "origin/main", path), dep_text, show(wt, "HEAD", path),
                show(wt, fork, path))


main()
