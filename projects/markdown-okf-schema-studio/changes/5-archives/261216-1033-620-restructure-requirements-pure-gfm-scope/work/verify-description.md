# CR-620 description pass

Head: 4ddfa499770d6a3934d7482cbd8384c5026bcb37

Body read with `gh pr view 713 --repo gsemet/markdown-okf-schema-studio --json body,headRefOid`; headRefOid is 4ddfa499770d6a3934d7482cbd8384c5026bcb37.

Judged at 4ddfa49 against work/verify.md, the Driver's log notes and the diff:
- Counts: 665 in force at base, 671 at head, 6 split parts, marker lines 9,536 -> 9,556, 1,976 files, 13,418 citations, 52 hand changes: verify.md item 3 (`--check` output). 1,337 = 672 + 665. 683 warnings = 261+154+197+65+6: verify.md item 3, sums right.
- 13 scopes listed: 13 names. Six splits: id-mapping-2026-12.md lines 69-92 (CODE-001, CODE-039, GFM-002, GFM-009, GFM-016, GFM-021), each part in its own scope. Eight `relates_to` entries: counted in the added requirement files (EDIT-001 2, GFM-016 2, MDEXT-003 2, MYST-002 1, PREVIEW-015 1).
- StRS-MDEXT-001 reworded, owner's re-approval requested before merge: verify.md items 1 and 5.
- 16 approved StRS table: 16 rows.
- Boxes: Review "approved at 6e9fbcd, committed as 4ddfa49" = Driver note "r5 approved at 6e9fbcd, committed as 4ddfa499"; CI green at 4ddfa49 = "gh pr checks 713 at 4ddfa49: all pass" and verify.md item 4; tests and requirements boxes = verify.md item 3; Local gates box unticked, with the carried line, deliberately.
- No CR number, round, batch or role name appears. No image. Renders (sections, tables, details fold).

Wording: Summary/Deliverables: "related by `relates_to` links" -> "the parts of three of them share a parent and are related by `relates_to` links (eight entries); the others point to their parent in `derives_from`" (StRS-GFM-003/MDEXT-001, StRS-GFM-001/MYST-001 and SwRS-GFM-015/MDEXT-001 carry no `relates_to`)
Wording: Known gaps/Open points: "as the specification names them" -> "as the requirements brief names them" (undefined "specification")

VERIFIED
