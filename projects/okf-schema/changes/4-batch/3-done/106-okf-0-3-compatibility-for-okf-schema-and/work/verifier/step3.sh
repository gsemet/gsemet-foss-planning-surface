source "$(dirname "$0")/lib.sh" "$1" step3
rm -rf "$RUN/s3"; mkdir -p "$RUN/s3/b/a"; cd "$RUN/s3"
printf -- '---\nokf_version: "0.3"\n---\n# B\n' > b/index.md
cat > b/a/x.md <<'X'
---
type: Note
title: X
description: A note
generated:
  at: "2026-06-15T00:00:00Z"
  by: human:alice
verified: [{by: "human:alice", at: "2026-06-16T00:00:00Z"}]
---
# X
X
okf-schema index --path b >/dev/null
say "## 3a. concept with a human: event after generated.at ($VAR)"
run okf-schema trust --path b a/x
say "## 3b. generated.at set to a LATER date than the event (content changed after review)"
sed -i 's/at: "2026-06-15T00:00:00Z"/at: "2026-07-01T00:00:00Z"/' b/a/x.md
run okf-schema trust --path b a/x
say "## 3c. stale_after: tomorrow"
sed -i 's/^description: A note/description: A note\nstale_after: tomorrow/' b/a/x.md
run okf-schema trust --path b a/x
run okf-schema list --path b
run okf-schema validate --path b
say "## 3d. date-only boundary, UTC: stale_after: 2026-01-01 (past) and 2999-01-01 (future)"
sed -i 's/stale_after: tomorrow/stale_after: 2026-01-01/' b/a/x.md
run okf-schema trust --path b a/x
sed -i 's/stale_after: 2026-01-01/stale_after: 2999-01-01/' b/a/x.md
run okf-schema trust --path b a/x
