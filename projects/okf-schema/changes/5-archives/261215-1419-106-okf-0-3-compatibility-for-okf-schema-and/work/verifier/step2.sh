source "$(dirname "$0")/lib.sh" "$1" step2
export MSYS=winsymlinks:nativestrict
rm -rf "$RUN/s2"; mkdir -p "$RUN/s2"; cd "$RUN/s2"
git init -q . ; git config user.email v@example.invalid; git config user.name v; git config core.autocrlf false
mkdir -p b/a outside/sub
cat > b/index.md <<'X'
---
okf_version: "0.2"
---
# Bundle

- [a](a/index.md)
X
printf '# Update Log\n\n## 2026-06-15\n\n- start\n' > b/log.md
cat > b/a/x.md <<'X'
---
type: Note
title: X
description: A note
generated:
  at: "2026-06-15T00:00:00Z"
  by: human:alice
verified:
  - by: human:alice
    at: "2026-06-16T00:00:00Z"
---
# X
X
okf-schema index --path b >/dev/null
printf -- '---\ntype: Note\ntitle: Ext\n---\n# Ext\n' > outside/ext.md
printf 'plain\n' > outside/plain.txt
printf -- '---\ntype: Note\ntitle: Deep\n---\n# Deep\n' > outside/sub/deep.md
git add -A; git commit -qm base
say "## 2a. a bundle declaring 0.2 ($VAR)"
run okf-schema validate --path b
say "## 2b. add notes.md with no frontmatter and a nested log.md"
printf '# Notes\n\njust an annex\n' > b/notes.md
mkdir -p b/a; printf '# Update Log\n\n## 2026-06-15\n\n- nested\n' > b/a/log.md
run okf-schema validate --path b
say "## 2c. declare v0.2"
sed -i 's/okf_version: "0.2"/okf_version: "v0.2"/' b/index.md
run okf-schema validate --path b
run okf-schema validate --path b --strict
sed -i 's/okf_version: "v0.2"/okf_version: "0.2"/' b/index.md
rm b/notes.md b/a/log.md
git status --short > /dev/null
H() { find outside b -type f -print0 | sort -z | xargs -0 md5sum; }
linkcase() { # kind(J|S) linkpath target
  local kind="$1" lp="$2" tg="$3"
  say "### link case: $kind $lp -> outside/$(basename "$tg")"
  if [ "$kind" = J ]; then cmd //c "mklink /J $(cygpath -w "$lp") $(cygpath -w "$tg")" >/dev/null; else ln -s "$(realpath "$tg")" "$lp"; fi
  H > /tmp/h1.$$ ; git status --short > /tmp/g1.$$
  say "git status before:"; { cat /tmp/g1.$$; } | scrub >> "$LOG"
  run okf-schema validate --path b
  run okf-schema validate --path b --strict
  run okf-schema list --path b
  run okf-schema index --path b
  run okf-schema backlinks --path b a/x
  run okf-schema lint --path b
  run okf-schema lint --path b --check
  run okf-schema lint --path b --diff
  run okf-schema stats --path b
  run okfkb validate b
  run okfkb update b
  run okf-schema show --path b a/x
  H > /tmp/h2.$$ ; git status --short > /tmp/g2.$$
  say "git status after:"; { cat /tmp/g2.$$; } | scrub >> "$LOG"
  if cmp -s /tmp/h1.$$ /tmp/h2.$$ && cmp -s /tmp/g1.$$ /tmp/g2.$$; then say "UNCHANGED: bundle and outside files byte-identical, git status same"; else say "CHANGED:"; diff /tmp/h1.$$ /tmp/h2.$$ | scrub >> "$LOG"; diff /tmp/g1.$$ /tmp/g2.$$ | scrub >> "$LOG"; fi
  rm -f /tmp/h1.$$ /tmp/h2.$$ /tmp/g1.$$ /tmp/g2.$$
  if [ "$kind" = J ]; then cmd //c "rmdir $(cygpath -w "$lp")" >/dev/null; else rm "$lp"; fi
  git checkout -q -- . 2>/dev/null; git clean -fdq -e outside
}
linkcase J b/lnk "$PWD/outside"
linkcase S b/lnk "$PWD/outside"
linkcase J b/a/lnkfile "$PWD/outside/sub"
# a linked file (not directory) that is Markdown outside
say "### link case: symlink to file outside (ext.md)"
ln -s "$PWD/outside/ext.md" b/ext-link.md
run okf-schema validate --path b
run okf-schema lint --path b
rm b/ext-link.md
say "### link case: symlink to non-Markdown file outside"
ln -s "$PWD/outside/plain.txt" b/plain-link.txt
run okf-schema validate --path b
rm b/plain-link.txt
# linked _schema/
say "### link case: _schema as junction/symlink to outside"
mkdir -p outside/schema; cp "$RUN/s1/kb/_schema/Base.schema.yaml" outside/schema/ 2>/dev/null
git add -A >/dev/null 2>&1; 
linkcase J b/_schema "$PWD/outside/schema"
linkcase S b/_schema "$PWD/outside/schema"
say "### link case: a link whose target is INSIDE the bundle keeps working"
mkdir -p b/inner; cp b/a/x.md b/inner/y.md
ln -s "$PWD/b/inner/y.md" b/a/yy.md
run okf-schema validate --path b
rm b/a/yy.md
