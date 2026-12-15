#!/bin/bash
# usage: scenario.sh <tree-src-dir> <bundle-dir> <tool: index|update>
SRC="$1"; B="$2"; TOOL="$3"
PY=C:/Users/gaeta/Projets/okf-schema.worktrees/batch-02-CR-114/.venv/Scripts/python.exe
run() {
  if [ "$TOOL" = index ]; then PYTHONPATH="$SRC" "$PY" -c "from okf_schema.cli import cli; cli()" index --path "$B"
  else PYTHONPATH="$SRC" "$PY" -c "from okf_schema.okfkb.cli import kb; kb()" update "$B" ; fi
  echo "exit=$?"
}
rm -rf "$B"; mkdir -p "$B/_schema" "$B/concepts/deep" "$B/sub" "$B/sc" "$B/hand"
cat > "$B/_schema/note.schema.yaml" <<'S'
$schema: "http://json-schema.org/draft-07/schema#"
type: object
properties:
  type: {type: string, const: note}
S
cat > "$B/_schema/bare.schema.yaml" <<'S'
$schema: "http://json-schema.org/draft-07/schema#"
type: object
properties:
  type: {type: string, const: bare}
S
cat > "$B/index.md" <<'S'
---
okf_version: "0.3"
---

# Bundle

Own intro text before.
S
mk() { printf -- '---\ntitle: %s\ndescription: %s\ntype: %s\n---\n\n# %s\n' "$2" "$3" "$4" "$2" > "$B/$1"; }
mk concepts/a.md A "first" note
mk concepts/c.md C "x" note
cat > "$B/concepts/ml.md" <<'S'
---
title: ML
description: |
  Orders of the day.

  One row per order.
type: note
---

# ML
S
cat > "$B/concepts/fold.md" <<'S'
---
title: Fold
description: >
  Para one line.

  Para two line.
type: note
---

# Fold
S
mk concepts/c.md C "tmp" note
printf -- '---\ntitle: Nod\ntype: note\n---\n\n# Nod\n' > "$B/concepts/nod.md"
printf 'Intro one.\n' > "$B/sub/index.md"
printf 'Deep one.\n' > "$B/concepts/deep/index.md"
printf -- '---\ntitle: D\ndescription: d\ntype: other\n---\n\n# D\n' > "$B/concepts/deep/d.md"
printf -- '---\ntitle: S1\ndescription: s1\ntype: bare\n---\n\n# S1\n' > "$B/sc/s1.md"
printf 'Bare intro.\n' > "$B/sc/index.md"
printf -- '---\ntitle: H\ndescription: h\ntype: note\n---\n\n# H\n' > "$B/hand/h.md"
printf -- '---\ntitle: Sb\ndescription: sb\ntype: other\n---\n\n# Sb\n' > "$B/sub/sb.md"
echo "=== run1"; run
echo "=== run2 (create nested indexes pickup)"; run
echo "--- root index"; cat "$B/index.md"
echo "--- concepts/index.md"; cat "$B/concepts/index.md"
echo "=== change a->second, sub intro -> Intro two., hand edit in zone, own text outside"
sed -i 's/description: first/description: second/' "$B/concepts/a.md"
printf 'Intro two.\n' > "$B/sub/index.md"
printf 'Deep two.\n' > "$B/concepts/deep/index.md"
# hand edits inside zones
sed -i 's/— Intro one\./— my hand sub/' "$B/index.md"
sed -i 's/— Deep one\./— my hand deep/' "$B/concepts/index.md"
sed -i 's/— first  \[note\]/— my own words  [note]/' "$B/concepts/index.md"
printf '\n## Mine\n\n* [A](./concepts/a.md) - mine outside\n' >> "$B/index.md"
printf '\n## Mine\n\n* [A](a.md) - mine outside\n' >> "$B/concepts/index.md"
cp "$B/index.md" "$B/../root-before.$TOOL.md" 2>/dev/null
echo "--- root BEFORE rerun"; cat "$B/index.md"
echo "--- concepts BEFORE rerun"; cat "$B/concepts/index.md"
echo "=== run3"; run
echo "--- root AFTER"; cat "$B/index.md"
echo "--- concepts AFTER"; cat "$B/concepts/index.md"
echo "--- sc index after (bare schema -> intro)"; cat "$B/index.md" | grep -n "sc"
echo "=== run4"; run
