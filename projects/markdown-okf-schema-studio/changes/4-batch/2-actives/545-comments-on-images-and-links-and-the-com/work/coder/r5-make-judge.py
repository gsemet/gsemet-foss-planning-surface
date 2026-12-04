# Judges a difference also by the source ranges: narrower, or only cutting characters of e315's copy.
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "r5-compare.cjs")
text = io.open(path, "r", encoding="utf-8", newline="").read()
pairs = [
    ("/** The text between the two marker elements of the rendered result. */", """/** The non-whitespace characters of the source before each marker of a written result. */
function range(written) {
  const text = written.replace("[T]", "");
  const count = (part) => strip(part.split("{S}").join("").split("{E}").join("")).length;
  return { s: count(text.slice(0, text.indexOf("{S}"))), e: count(text.slice(0, text.indexOf("{E}"))) };
}

/** Whether every character of `part` is found in `whole`, in order. */
function within(part, whole) {
  let at = 0;
  for (const char of strip(whole)) if (char === strip(part)[at]) at += 1;
  return at === strip(part).length;
}

/** The text between the two marker elements of the rendered result. */"""),
    ("""          if (old === wanted) kind = "E315-EXACT-DIFFERS";
          else if (now === wanted) kind = "narrower, exact now";
          else if (old.includes(now) && now.length < old.length) kind = "narrower";
          else kind = "OTHER";""", """          const [a, b] = [range(before), range(after)];
          if (old === wanted) kind = "E315-EXACT-DIFFERS";
          else if (b.s >= a.s && b.e <= a.e) kind = now === wanted ? "narrower, exact now" : "narrower";
          else kind = "OTHER";"""),
    ("""        else if (String(copyBefore[k]).includes(String(copyAfter[k]).trim())) kind = "narrower";""",
     """        else if (within(String(copyAfter[k]), String(copyBefore[k]))) kind = "narrower";"""),
]
for old, new in pairs:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
io.open(path, "w", encoding="utf-8", newline="").write(text)
