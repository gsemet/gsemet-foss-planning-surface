source "$(dirname "$0")/lib.sh" "$1" step4b
cd "$RUN/s4"
F=kb/findings
OLD=$F/2026.12.15-13.26-old-finding.md
SHEEP=$F/2026.12.15-13.26-sheep-finding.md
say "## 4a. Old finding gets a superseded_by list of three, kb_status superseded ($VAR)"
python - "$OLD" <<'PY'
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf8').read()
s=s.replace("kb_status: active","kb_status: superseded\nsuperseded_by: [2026.12.15-13.26-beta-finding, 2026.12.15-13.26-gamma-finding, 2026.12.15-13.26-delta-finding]")
open(p,'w',encoding='utf8',newline='').write(s)
PY
printf '\nSee [the old one](2026.12.15-13.26-old-finding.md).\n' >> "$SHEEP"
cp "$OLD" /dev/null
git init -q . 2>/dev/null; git config user.email v@example.invalid; git config user.name v; git add -A; git commit -qm s4 2>/dev/null
run okf-schema lint --path kb
