source "$(dirname "$0")/lib.sh" "$1" step8
rm -rf "$RUN/s8"; mkdir -p "$RUN/s8"; cd "$RUN/s8"
okfreq init rq >/dev/null
RQ=rq/.agents/requirements
say "## 8. report format_version with supersession ($VAR)"
run okfreq new strs "Readable reports" --description "The tool SHALL produce readable reports." --project demo --user-need "Users need readable reports." --path $RQ
for t in First Second Third Fourth; do
  okfreq new swrs "$t report writer" --description "The tool SHALL write the $t report." --project demo --derives-from StRS-default-001 --path $RQ >/dev/null 2>&1
done
run okfreq supersede SwRS-default-001 SwRS-default-002 SwRS-default-003 SwRS-default-004 --path $RQ --yes
run okfreq update-coverage $RQ
run okfreq generate-report $RQ --output-json out/r.json --output-summary-md out/r.md
say "-- format_version, and the entries of SwRS-default-001 in the JSON"
python -I - <<'PY' 2>&1 | scrub >> "$LOG"
import json
d=json.load(open("out/r.json",encoding="utf-8"))
print("format_version:", d.get("format_version"))
def walk(o,path=""):
    if isinstance(o,dict):
        if o.get("id")=="SwRS-default-001" or o.get("requirement_id")=="SwRS-default-001":
            print(path, {k:o[k] for k in o if k in("id","requirement_id","superseded_by","replaced_by","status","req_lifecycle")})
        for k,v in o.items(): walk(v,path+"/"+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,path+f"[{i}]")
walk(d)
PY
say "-- Markdown summary lines mentioning supersession"
grep -niE "supersed|replac" out/r.md | head -20 | scrub >> "$LOG"
