source "$(dirname "$0")/lib.sh" "$1" step11
rm -rf "$RUN/s11"; mkdir -p "$RUN/s11/b/.hidden" "$RUN/s11/b/.git2"; cd "$RUN/s11"
say "## 11. dot names, W20-W22, E8, validate-md ($VAR)"
printf -- '---\nokf_version: "0.3"\n---\n# i\n' > b/index.md
printf -- 'no frontmatter at all\n' > b/.hidden/a.md
printf -- '---\ntype: note\n---\n# bad\n' > b/.hidden/b.md
printf -- '---\ntype: note\ntitle: D\ndescription: d\ngenerated:\n  at: 2026-01-01T00:00:00Z\nsources:\n  - id: s1\n    resource: /b/x.md\n  - id: s1\n    resource: /b/y.md\n  - id: s2\n---\n# D\n' > b/dup.md
printf -- '---\ntype: note\ntitle: E\ndescription: d\ngenerated:\n  by: someone\nverified:\n  - by: bob\n    at: 2026-02-01T00:00:00Z\n---\n# E\n' > b/noat.md
printf -- '---\ntype: note\ntitle: F\ndescription: d\ngenerated:\n  at: 2026-01-01T00:00:00Z\nverified:\n  - at: 2026-02-01T00:00:00Z\n---\n# F\n' > b/noby.md
run okf-schema validate --path b
say "-- validate-md: same rules and codes as validate (no frontmatter -> W19, no 'at' -> W3/W22, duplicate id -> E8)"
mkdir -p sch
run okf-schema validate-md --input b/dup.md --input b/noby.md --schemas-dir sch
printf 'plain\n' > plain.md
run okf-schema validate-md --input plain.md --schemas-dir sch
