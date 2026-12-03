# A release CR's second order merged records again

# A release CR's second `order merged` records again

After a release CR's release PR merges, the CR is `queued` again, not `merged`, so a second `order merged` on it records a new order and event instead of saying it is already merged. Read in the code (`check_merged`, `release_merged`), not tried.

Found while specifying `t3-merged-worktrees-removed` (CR-563), which covers a CR already `merged` only and leaves this one out.
