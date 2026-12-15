source "$(dirname "$0")/lib.sh" "$1" step6b
cd "$RUN/s6"; export MSYS=winsymlinks:nativestrict
RQ=rq/.agents/requirements
T=$RQ/tiers
F=$T/swrs/SwRS-default-001.md
say "## 6b. supersede 001 by 002 003 004 ($VAR)"
run okfreq supersede SwRS-default-001 SwRS-default-002 SwRS-default-003 SwRS-default-004 --path $RQ --yes
say "-- frontmatter of SwRS-default-001 (supersession keys)"
grep -nE "^(req_lifecycle|status|superseded_by|replaced_by|supersedes):|^- SwRS" $F | scrub >> "$LOG"
run okfreq lint $RQ
run okfreq validate $RQ
run okf-schema validate --path $T
say "-- 002 inverse (supersedes) and graph"
run okfreq graph $RQ
say "## 6c. main replacement follows the order given: same three, other order"
run okfreq supersede SwRS-default-001 SwRS-default-004 SwRS-default-002 SwRS-default-003 --path $RQ --yes
grep -nE "^(superseded_by|replaced_by):|^- SwRS" $F | scrub >> "$LOG"
run okfreq supersede SwRS-default-001 SwRS-default-002 --path $RQ --yes
grep -nE "^(superseded_by|replaced_by):" $F | scrub >> "$LOG"
say "-- (replaced_by absent above with one replacement)"
run okfreq supersede SwRS-default-001 SwRS-default-002 SwRS-default-003 SwRS-default-004 --path $RQ --yes
run okfreq update-coverage $RQ
run okfreq lint $RQ
run okfreq validate $RQ
say "## 6d. linked directory (junction) under tiers/ pointing outside; the target holds a non-Markdown file only"
mkdir -p outside6; printf 'not markdown\n' > outside6/z.txt
git init -q . 2>/dev/null; git config user.email v@example.invalid; git config user.name v; git add -A 2>/dev/null; git commit -qm s6 2>/dev/null
cmd //c "mklink /J $(cygpath -w $T/lnk) $(cygpath -w $PWD/outside6)" >/dev/null
run okfreq validate $RQ
run okfreq validate $RQ --json
run okfreq lint $RQ
run okfreq lint $RQ --check
run okfreq lint $RQ --diff
say "git status (only the junction untracked expected):"; git status --short 2>&1 | grep -v ^warning | scrub >> "$LOG"
cmd //c "rmdir $(cygpath -w $T/lnk)" >/dev/null
say "## 6e. symlink variant"
ln -s "$PWD/outside6" $T/slnk
run okfreq validate $RQ
rm $T/slnk
say "## 6f. annex with no frontmatter under tiers/"
printf '# Annex\n\nNo frontmatter\n' > $T/annex.md
run okfreq validate $RQ
run okfreq lint $RQ
run okfreq trace $RQ
run okfreq update-coverage $RQ
rm $T/annex.md
say "## 6g. link + another error in the same bundle (superseded_by written as an ID), then without the link"
sed -i 's/^superseded_by: .*/superseded_by: SwRS-default-002/' $F
cmd //c "mklink /J $(cygpath -w $T/lnk) $(cygpath -w $PWD/outside6)" >/dev/null
run okfreq validate $RQ
cmd //c "rmdir $(cygpath -w $T/lnk)" >/dev/null
run okfreq validate $RQ
