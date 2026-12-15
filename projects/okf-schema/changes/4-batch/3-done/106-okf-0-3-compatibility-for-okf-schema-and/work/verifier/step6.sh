source "$(dirname "$0")/lib.sh" "$1" step6
rm -rf "$RUN/s6"; mkdir -p "$RUN/s6"; cd "$RUN/s6"
okfreq init rq >/dev/null
RQ=rq/.agents/requirements
say "## 6. requirements bundle: a stakeholder requirement then four SwRS ($VAR)"
run okfreq new strs "Readable reports" --description "The tool SHALL produce readable reports." --project demo --user-need "Users need readable reports." --path $RQ
for t in First Second Third Fourth; do
  run okfreq new swrs "$t report writer" --description "The tool SHALL write the $t report." --project demo --derives-from StRS-default-001 --path $RQ
done
run okfreq index $RQ
