source "$(dirname "$0")/lib.sh" "$1" step4c
cd "$RUN/s4"
F=kb/findings
OLD=$F/2026.12.15-13.26-old-finding.md
SHEEP=$F/2026.12.15-13.26-sheep-finding.md
say "## 4b. git diff of what lint did to the Old finding (before applying anything)"
{ git diff --stat; git diff -- $OLD; } 2>&1 | scrub >> "$LOG"
say "## 4c. apply the text printed for item [1] (gamma), no other source: superseded_by + replaced_by + status: deprecated"
python - "$OLD" <<'PY'
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf8',newline='').read()
s=re.sub(r"superseded_by: \[[^\]]*\]","superseded_by: /findings/2026.12.15-13.26-gamma-finding.md\nreplaced_by: [2026.12.15-13.26-beta-finding, 2026.12.15-13.26-delta-finding]\nstatus: deprecated",s)
open(p,'w',encoding='utf8',newline='').write(s)
PY
git add -A 2>/dev/null; git commit -qm applied 2>/dev/null
say "Old finding frontmatter now:"; sed -n 1,25p "$OLD" | scrub >> "$LOG"
say "Sheep finding body link before update:"; grep -n "old" "$SHEEP" | scrub >> "$LOG"
run okf-schema lint --path kb
run okfkb update kb
run okfkb validate kb
run okf-schema validate --path kb
say "Sheep finding link after update (should point to gamma):"; grep -n "finding.md" "$SHEEP" | grep -v "^.*links:" | scrub >> "$LOG"
say "git diff --stat after update:"; git diff --stat 2>&1 | scrub >> "$LOG"
