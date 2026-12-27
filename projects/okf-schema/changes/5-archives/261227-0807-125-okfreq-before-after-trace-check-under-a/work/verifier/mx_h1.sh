#!/usr/bin/env bash
# H1 and H8 in Git Bash. Usage: mx_h1.sh <okfreq> <matrix folder> <python of the worktree>
okfreq=$1
M=$2
py=$3
echo "shell: Git Bash $BASH_VERSION"
echo "PYTHONIOENCODING='${PYTHONIOENCODING-unset}' PYTHONUTF8='${PYTHONUTF8-unset}'"
for s in before after lost; do
    "$okfreq" trace "$M/proj-$s/requirements" --json > "$M/h1/$s.json"
    echo "h1/$s.json saved with >, first bytes:$(head -c 3 "$M/h1/$s.json" | od -An -tx1), CR bytes: $(tr -cd '\r' < "$M/h1/$s.json" | wc -c)"
done
printf '# exigences fusionn\303\251es\nSwRS-default-001: SwRS-default-006\nSwRS-default-002: SwRS-default-007\nSwRS-default-003: SwRS-default-007\nSwRS-default-004: null\n' > "$M/h1/map.yml"
printf '{"SwRS-default-001": "SwRS-default-006", "SwRS-default-002": "SwRS-default-007", "SwRS-default-003": "SwRS-default-007", "SwRS-default-004": null}\n' > "$M/h1/map.json"
for map in map.yml map.json; do
    for s in after lost; do
        echo "\$ okfreq trace-compare h1/before.json h1/$s.json --mapping h1/$map"
        "$okfreq" trace-compare "$M/h1/before.json" "$M/h1/$s.json" --mapping "$M/h1/$map"
        echo "[exit $?]"
    done
done

echo "--- H8: redirected output, a path outside cp1252"
"$py" -c 'import sys; sys.stderr.write("redirected stdout encoding: " + sys.stdout.encoding + "\n")' > "$M/out8/probe.txt"
"$py" -c 'print(chr(0x2192))' > "$M/out8/control.txt" 2> "$M/out8/control.err"
echo "control print of U+2192 redirected: exit $?, $(tail -n 1 "$M/out8/control.err")"
for s in before after; do
    "$okfreq" trace "$M/proj8-$s/requirements" --json > "$M/out8/$s.json"
done
echo '{}' > "$M/out8/map.yml"
"$okfreq" trace-compare "$M/out8/before.json" "$M/out8/after.json" --mapping "$M/out8/map.yml" > "$M/out8/bash.txt" 2> "$M/out8/bash.err"
echo "\$ okfreq trace-compare out8/before.json out8/after.json --mapping out8/map.yml > F 2> E"
echo "[exit $?]" > /dev/null
"$okfreq" trace-compare "$M/out8/before.json" "$M/out8/after.json" --mapping "$M/out8/map.yml" > "$M/out8/bash.txt" 2> "$M/out8/bash.err"
code=$?
cat "$M/out8/bash.txt"
echo "[exit $code] stderr bytes: $(wc -c < "$M/out8/bash.err")"
