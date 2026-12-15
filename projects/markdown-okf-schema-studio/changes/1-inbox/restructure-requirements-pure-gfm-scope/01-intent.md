# Restructure requirements: pure GFM scope, fewer scopes, one wording

Reorganise the requirements base (requirements/) so that agents and humans can both exploit it.

Owner's request (summarised, French originally):
1. SwRS-MDOKFSTUDIO-GFM-040 (radio choice lists) is a custom extension, not GFM. The GFM scope must hold only what is valid GFM (compatibility with GFM). Everything else goes to another scope.
2. The GFM scope page of the requirements site has few StRS/SwRS. Is it because models are trusted to know GFM? Whatever the answer, be explicit about it: under GFM, only valid GFM.
3. Reduce the number of scopes. Example: there is a "table editing" scope but none for admonitions. Table editing should be reorganised into two scopes: gfm (what is GFM-compatible) and myst (the list-tables). Scopes are today the 16 e2e groups of test/shared/e2eGroups.ts: assess whether scopes should still mirror them.
4. No backward compatibility needed: IDs may be renumbered or renamed. The goal is a requirements base that agents and humans can both exploit.
5. Wording is inconsistent (title in the third person, description in the first person). The owner is not a specialist: propose a clear structure and guidelines (title / statement / rationale forms, wording rules, ID scheme, scope rules, what goes in a StRS vs a SwRS) so the base is clean and usable.

Constraints: the CR carries the update of requirements/guidelines; the @implements_req / @tests_req markers move with any renumbering (constitution, section 1).

