# r5-sweep.cjs reads its second argument as a tree only when run as a script.
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "r5-sweep.cjs")
text = io.open(path, "r", encoding="utf-8", newline="").read()
old = "const mod = process.argv[3] ?"
assert text.count(old) == 1
text = text.replace(old, "const mod = require.main === module && process.argv[3] ?")
io.open(path, "w", encoding="utf-8", newline="").write(text)
