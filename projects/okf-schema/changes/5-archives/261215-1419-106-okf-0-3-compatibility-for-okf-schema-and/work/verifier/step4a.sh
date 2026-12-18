source "$(dirname "$0")/lib.sh" "$1" step4a
rm -rf "$RUN/s4"; mkdir -p "$RUN/s4"; cd "$RUN/s4"
okfkb init kb >/dev/null
for t in Old Beta Gamma Delta Sheep; do okfkb new-finding kb --title "$t finding" --description "The $t finding" --confidence medium >/dev/null; done
okfkb update kb >/dev/null
ls kb/findings
