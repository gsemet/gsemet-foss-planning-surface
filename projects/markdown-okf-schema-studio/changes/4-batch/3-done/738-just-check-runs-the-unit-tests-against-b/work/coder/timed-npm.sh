# Stand-in for npm (STUDIO_NPM) to time each call of the real `unit` recipe: it runs the real npm and
# appends "<arguments> <seconds> exit=<status>" to the file named by TIMES. With ONLY set, the call
# `run test:unit` runs only those compiled test files instead.
start=$(date +%s.%N)
if [[ -n "${ONLY:-}" && "$*" == "run test:unit" ]]; then
    fnm exec -- node scripts/node-test.mjs unit $ONLY
else
    fnm exec -- npm.cmd --registry=https://registry.npmjs.org/ "$@"
fi
status=$?
end=$(date +%s.%N)
awk -v call="$*" -v only="${ONLY:-}" -v a="$start" -v b="$end" -v s="$status" \
    'BEGIN { printf "%s%s: %.1f s, exit %d\n", call, (only != "" && call == "run test:unit" ? " (only " only ")" : ""), b - a, s }' >> "$TIMES"
exit $status
