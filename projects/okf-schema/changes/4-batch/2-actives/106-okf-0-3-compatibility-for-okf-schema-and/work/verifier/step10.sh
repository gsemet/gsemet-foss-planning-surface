source "$(dirname "$0")/lib.sh" "$1" step10
rm -rf "$RUN/s10"; mkdir -p "$RUN/s10"; cd "$RUN/s10"
say "## 10. version matrix: concept in a/, sources[].resource 'data/x.md' ($VAR)"
n=0
for v in '"0.1"' '"0.2"' NONE '"0.3"' '0.3' '"1.0"' '"v0.2"' '"0.2.1"'; do
 for where in root adir nowhere; do
  n=$((n+1)); d="m$n"; mkdir -p "$d/a"
  if [ "$v" = NONE ]; then printf -- '---\ntitle: idx\n---\n# i\n' > $d/index.md; else printf -- '---\nokf_version: %s\n---\n# i\n' "$v" > $d/index.md; fi
  printf -- '---\ntype: note\ntitle: X\ndescription: d\ngenerated:\n  at: 2026-01-01T00:00:00Z\n---\n# X\n' > $d/x.md
  case $where in root) mkdir -p $d/data; cp $d/x.md $d/data/x.md;; adir) mkdir -p $d/a/data; cp $d/x.md $d/a/data/x.md;; esac
  printf -- '---\ntype: note\ntitle: C\ndescription: d\ngenerated:\n  at: 2026-01-01T00:00:00Z\nsources:\n  - id: s1\n    resource: data/x.md\n---\n# C\n' > $d/a/c.md
  say "### okf_version=$v file at: $where"
  { echo "\$ okf-schema validate --path $d"; okf-schema validate --path $d 2>&1 | grep -E "W13|W24|\[exit|Bundle is|Validation|ERROR"; echo "[exit ${PIPESTATUS[0]}]"; } | scrub >> "$LOG"
 done
done
