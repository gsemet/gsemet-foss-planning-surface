#!/usr/bin/env bash
# C5 (script alone, on made-up files, not the real artifact). Argument: a new working folder that
# already holds gather.sh and check.sh, extracted from release.yml.
set -u
d="$1"
mkdir -p "$d/checkout/out/reports/package" "$d/runner/release-assets"
printf 'vsix bytes' > "$d/checkout/out/reports/package/markdown-okf-schema-studio.vsix"
printf 'embed bytes' > "$d/checkout/out/reports/package/markdown-okf-schema-studio-embed-1.2.3.tgz"
printf '# Notes\n' > "$d/checkout/release-notes.md"
printf 'png bytes' > "$d/runner/release-assets/two words.png"

# GitHub runs `shell: bash` as: bash --noprofile --norc -eo pipefail {0}
step() { bash --noprofile --norc -eo pipefail "$1"; }

echo "== gather (package)"
(cd "$d/checkout" && RUNNER_TEMP="$d/runner" GITHUB_OUTPUT="$d/output" GITHUB_STEP_SUMMARY="$d/summary" \
  ARTIFACT=release-files-v1.2.3-attempt-1 step "$d/gather.sh"); echo "exit $?"
echo "== job outputs file"
cat "$d/output"
checksums="$(sed -n '/^checksums<<END_OF_CHECKSUMS$/,/^END_OF_CHECKSUMS$/p' "$d/output" | sed '1d;$d')"

check() {
  echo "== check: $1"
  RUNNER_TEMP="$d/runner" CHECKSUMS="$2" step "$d/check.sh"
  echo "exit $?"
}
files="$d/runner/release-files"
check "the gathered files" "$checksums"
printf 'vsix byteZ' > "$files/markdown-okf-schema-studio.vsix"
check "one byte of the VSIX changed" "$checksums"
printf 'vsix bytes' > "$files/markdown-okf-schema-studio.vsix"
check "byte restored" "$checksums"
printf 'x' > "$files/assets/extra.png"
check "an extra file" "$checksums"
rm "$files/assets/extra.png"
mv "$files/release-notes.md" "$d/notes.keep"
check "a missing file" "$checksums"
mv "$d/notes.keep" "$files/release-notes.md"
ln -s "$files/release-notes.md" "$files/link.md" 2>/dev/null && check "an added link or copy" "$checksums"
rm -f "$files/link.md"
check "an empty list" ""
