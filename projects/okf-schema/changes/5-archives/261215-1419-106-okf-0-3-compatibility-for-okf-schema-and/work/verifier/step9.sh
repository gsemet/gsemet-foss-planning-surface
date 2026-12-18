source "$(dirname "$0")/lib.sh" "$1" step9
rm -rf "$RUN/s9"; mkdir -p "$RUN/s9/b"; cd "$RUN/s9"
git init -q . ; git config core.autocrlf false; git config user.email v@example.invalid; git config user.name v
cat > b/index.md <<'X'
---
okf_version: "0.2"
---
# index
X
printf -- '---\ntype: note\ntitle:   "Odd   spacing"   # keep this comment\ndescription: >-\n  folded text\n  second line\nstatus: draft\nupdated: 2026-01-05\ntags: [[a, b], c]\nx-custom:  [ 1,2 ,3 ]\nunknown_key: {a: 1,   b: 2}\nsingle: '"'"'q'"'"'\n---\n# Page\n\nSee [other](other.md).\n' > b/page.md
printf -- '---\ntype: note\ntitle: Other\ndescription: o\n---\n# Other\n' > b/other.md
# CRLF file
printf -- '---\r\ntype: note\r\ntitle: Crlf\r\ndescription: c\r\nx:  [1,2]\r\n---\r\n# Crlf\r\n\r\nSee [p](page.md).\r\n' > b/crlf.md
git add -A; git commit -qm base
say "## 9. formatter byte preservation ($VAR)"
run okf-schema lint --path b
say "-- git diff --stat"; git diff --stat | scrub >> "$LOG"
say "-- git diff page.md"; git diff -- b/page.md | scrub >> "$LOG"
say "-- git diff crlf.md (cat -A)"; git diff -- b/crlf.md | cat -A | scrub >> "$LOG"
git add -A; git commit -qm lint1
run okf-schema lint --path b
say "-- second lint changed (git status --short):"; git status --short | scrub >> "$LOG"
run okf-schema lint --path b --no-links
git status --short | scrub >> "$LOG"
