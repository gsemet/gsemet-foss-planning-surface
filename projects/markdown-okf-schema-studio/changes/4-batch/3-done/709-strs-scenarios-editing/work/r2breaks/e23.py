M="src/core/mapping/blockMove.ts"
E="src/core/edits/sourceEdits.ts"
B="src/page/modules/blockSelection.ts"
T=["core/edits/sourceEdits.test.ts","core/edits/blocksDelete.test.ts","core/mapping/blockMove.test.ts","session/emptiedBlockDelete.test.ts","session/blockReq.requirements.test.ts","page/modules/blockSelection.test.ts"]
BREAKS=[
("backtick-only", M, '(?::{3,}|`{3,}|~{3,})', '(?:`{3,})', T),
("any-directive", M, '\\s*\\{include\\}/u', '\\s*\\{[a-z]+\\}/u', T),
("copy-included", E, 'return { refused: COPY_INCLUDED };', 'return { refused: "x" };', T),
("delete-included", E, 'return { refused: DELETE_INCLUDED };', 'return { refused: "x" };', T),
("paste-included", E, '? { refused: PASTE_NEXT_TO_INCLUDED }', '? undefined', T),
("included-anchor", B, 'if (blocked(anchor)) {', 'if (blocked(-1)) {', T),
]
