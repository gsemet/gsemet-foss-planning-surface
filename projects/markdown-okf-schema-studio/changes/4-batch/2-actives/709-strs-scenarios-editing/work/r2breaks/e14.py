M = "src/page/modules/textEditing.ts"
T = ["page/modules/textEditing.test.ts"]
BREAKS = [
 ("prose-two", M, ".length : 4;", ".length : 2;", T),
 ("no-box-reset", M, "? \"( ) \" : \"[ ] \"", "? list[4] : list[4]", T),
]
