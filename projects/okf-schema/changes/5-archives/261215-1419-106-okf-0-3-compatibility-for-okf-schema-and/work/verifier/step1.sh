source "$(dirname "$0")/lib.sh" "$1" step1
rm -rf "$RUN/s1"; mkdir -p "$RUN/s1"
cd "$RUN/s1"
say "## 1. init in three empty folders ($VAR)"
run okf-schema init sk
run okfkb init kb
run okfreq init rq
say "-- root index.md of each"
for f in sk/bundle/index.md kb/index.md rq/.agents/requirements/tiers/index.md; do say "-- $f"; head -8 $f | scrub >> "$LOG"; done
say "## validate each"
run okf-schema validate --path sk/bundle
run okf-schema validate --path kb
run okfkb validate kb
run okfreq validate rq/.agents/requirements
run okf-schema validate --path rq/.agents/requirements/tiers
say "## KB flow"
run okfkb new-finding kb --title "Step one finding" --confidence high --tags a,b
run okfkb update kb
run okfkb validate kb
say "## annex with no frontmatter"
printf '# Annex\n\nNo frontmatter here.\n' > kb/annex.md
run okfkb validate kb
run okf-schema validate --path kb --strict
