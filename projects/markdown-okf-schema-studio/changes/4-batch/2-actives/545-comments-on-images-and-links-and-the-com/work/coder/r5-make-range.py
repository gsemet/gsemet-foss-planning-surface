# A marker on its own quote line adds a `>`: the ranges ignore quote markers.
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "r5-compare.cjs")
text = io.open(path, "r", encoding="utf-8", newline="").read()
old = 'const count = (part) => strip(part.split("{S}").join("").split("{E}").join("")).length;'
assert text.count(old) == 1
text = text.replace(old, 'const count = (part) => strip(part.split("{S}").join("").split("{E}").join("")).replace(/>/gu, "").length;')
io.open(path, "w", encoding="utf-8", newline="").write(text)
