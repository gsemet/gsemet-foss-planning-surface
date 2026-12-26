#!/usr/bin/env bash
# C5: the 'Check the files' script of release.yml on a copy of the artifact of run 51950645619,
# with the checksums printed by the runner. usage: c5-artifact.sh <verifier scratch folder>
V="$1"
C="$V/c5"
list="$(cat "$C/checksums.runner")"
F="$C/release-files"
VSIX="$F/markdown-okf-schema-studio.vsix"
run() { # label, list, path prefix
  echo "== $1"
  env PATH="$3$PATH" RUNNER_TEMP="$C" CHECKSUMS="$2" bash --noprofile --norc -eo pipefail "$C/check.sh" 2>&1
  echo "exit $?"
}
run "without the --text wrapper (Git Bash sha256sum line format)" "$list" ""
run "downloaded files" "$list" "$V/bin:"
cp "$VSIX" "$C/vsix.orig"
python -I -c 'import sys; p=sys.argv[1]; b=bytearray(open(p,"rb").read()); i=len(b)//2; b[i]^=1; open(p,"wb").write(b)' "$VSIX"
echo "bytes differing: $(cmp -l "$C/vsix.orig" "$VSIX" | wc -l)"
run "one byte of the VSIX changed" "$list" "$V/bin:"
cp "$C/vsix.orig" "$VSIX"
run "byte restored" "$list" "$V/bin:"
echo x > "$F/extra.txt"
run "extra file" "$list" "$V/bin:"
rm "$F/extra.txt"
mv "$F/release-notes.md" "$C/notes.aside"
run "missing file" "$list" "$V/bin:"
mv "$C/notes.aside" "$F/release-notes.md"
run "empty list" "" "$V/bin:"
rm "$C/vsix.orig"
