# Names starting with two dots are still refused in seven other places

Seven copies of the check that treats a relative path starting with ".." as outside its folder remain after CR-722, so a name such as `..drafts` may still be refused elsewhere. List and analysis: CR-722 work/coder/r2.md (PR #864).
