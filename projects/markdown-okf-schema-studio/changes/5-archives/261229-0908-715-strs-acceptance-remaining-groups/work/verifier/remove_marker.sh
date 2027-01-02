#!/usr/bin/env bash
# Usage: remove_marker.sh <copy of the repository> <file> <marker text> <raw log>
# Removes every "@<verb> <ID>#S<n>" occurrence of one marker (it must be the only one in the copy),
# runs `just requirements-update` then `just requirements-lint`, and restores the copy.
set -u
copy=$1 file=$2 marker=$3 log=$4
cd "$copy" || exit 9
keep=$(mktemp -d "$(dirname "$log")/keep.XXXXXX")
found=$(grep -r -I -o -E "${marker}\b" test src scripts | wc -l)
echo "marker '$marker': $found occurrence(s) in test/ src/ scripts/, removed from $file"
cp -a requirements "$keep/requirements" && cp -a "$file" "$keep/file" || exit 8
sed -i "s|${marker}\b|(marker removed)|" "$file"
echo "after removal: $(grep -r -I -o -E "${marker}\b" test src scripts | wc -l) occurrence(s)"
just requirements-update >"$log" 2>&1
echo "just requirements-update: exit $?"
just requirements-lint >>"$log" 2>&1
echo "just requirements-lint: exit $?"
grep -E "^requirements/.*: (StRS|SwRS)-|^scenario coverage|check_scenario_coverage\.py|^true run|^error:|^main paths|^requirement wording|files? would change" "$log" | cut -c1-260
rm -rf requirements && cp -a "$keep/requirements" requirements && cp -a "$keep/file" "$file"
rm -rf "$keep"
