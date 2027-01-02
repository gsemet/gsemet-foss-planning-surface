# Usage: bash compare-skills.sh <repository> <tag> <installed plugin root>
# Compares <root>/skills with the skills/ blobs of the tag, without any line-ending filter.
repo="$1"; tag="$2"; root="$3"
expected=$(git -C "$repo" ls-tree -r "$tag" skills | awk '{print $3" "$4}' | sort -k2)
actual=$(cd "$root" && find skills -type f | sort | while read -r f; do echo "$(git -c core.longpaths=true hash-object --no-filters "$f") $f"; done | sort -k2)
echo "tag $tag = $(git -C "$repo" rev-parse --short "$tag^{commit}"); files in tag: $(echo "$expected" | wc -l); files installed: $(echo "$actual" | wc -l)"
if [ "$expected" = "$actual" ]; then echo "skills/ identical byte for byte (blob ids and paths)"; else echo DIFFERENT; diff <(echo "$expected") <(echo "$actual"); fi
