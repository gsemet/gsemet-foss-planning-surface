# Stand-in for npm (STUDIO_NPM) under the real `unit` recipe: each call goes to the real npm, except
# `run test:unit`, which runs the compiled studioInChromium test file only (low memory, no full suite).
# Each call is printed with its time and exit status.
start=$(date +%s.%N)
echo "standin: call: $*"
if [ "$*" = "run test:unit" ]; then
    fnm exec -- node scripts/node-test.mjs unit out/test/host-web/studioInChromium.test.js
else
    fnm exec -- npm.cmd --registry=https://registry.npmjs.org/ "$@"
fi
status=$?
end=$(date +%s.%N)
awk -v call="$*" -v a="$start" -v b="$end" -v s="$status" 'BEGIN { printf "standin: done: %s: %.1f s, exit %d\n", call, b - a, s }'
exit $status
