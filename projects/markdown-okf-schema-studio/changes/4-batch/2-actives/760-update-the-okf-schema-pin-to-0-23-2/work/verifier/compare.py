"""Compare two JSON reports: raw differences, then with every list of scalars or objects sorted."""

import json
import sys


def canon(value):
    if isinstance(value, dict):
        return {key: canon(item) for key, item in value.items()}
    if isinstance(value, list):
        return sorted((canon(item) for item in value), key=lambda item: json.dumps(item, sort_keys=True))
    return value


def diff(a, b, path, out):
    if type(a) is not type(b):
        out.append((path, a, b))
    elif isinstance(a, dict):
        for key in sorted(set(a) | set(b)):
            diff(a.get(key), b.get(key), f"{path}.{key}", out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append((path, f"len {len(a)}", f"len {len(b)}"))
        else:
            for index, (left, right) in enumerate(zip(a, b)):
                diff(left, right, f"{path}[{index}]", out)
    elif a != b:
        out.append((path, a, b))


with open(sys.argv[1], encoding="utf-8") as handle:
    first = json.load(handle)
with open(sys.argv[2], encoding="utf-8") as handle:
    second = json.load(handle)

raw = []
diff(first, second, "$", raw)
ordered = []
diff(canon(first), canon(second), "$", ordered)
print(f"raw differing values: {len(raw)}")
print(f"differing values with lists sorted: {len(ordered)}")
for path, left, right in ordered[:20]:
    print(f"  {path}: {str(left)[:80]} -> {str(right)[:80]}")
