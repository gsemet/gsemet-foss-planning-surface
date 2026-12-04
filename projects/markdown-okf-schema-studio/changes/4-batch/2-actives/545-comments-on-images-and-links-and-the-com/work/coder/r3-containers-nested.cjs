// Nested forms, and the selection the page posts, for a list-table in a container that widens or not.
const run = require("./r2-harness.cjs");
const LT = ":::{list-table}\n* - Alpha\n  - Beta\n* - Gamma\n  - Delta words\n:::";
run([
  ["note", `Intro.\n\n::::{note}\n${LT}\n::::\n`, "words"],
  ["topic", `Intro.\n\n::::{topic} T\n${LT}\n::::\n`, "words"],
  ["dropdown-closed-title", `Intro.\n\n::::{dropdown} T\n:open:\nLead words.\n\n${LT}\n::::\n`, "Delta words"],
  ["tab-in-note", `Intro.\n\n::::::{note}\n:::::{tab-set}\n::::{tab-item} One\n${LT}\n::::\n:::::\n::::::\n`, "words"],
  ["card-in-dropdown", `Intro.\n\n:::::{dropdown} T\n:open:\n::::{card}\n${LT}\n::::\n:::::\n`, "words"],
  ["list-in-note", `Intro.\n\n::::{note}\n- item\n\n  :::{list-table}\n  * - Alpha\n    - Delta words\n  :::\n::::\n`, "words"],
  ["lt-backtick-in-note", "Intro.\n\n::::{note}\n```{list-table}\n* - Alpha\n  - Delta words\n```\n::::\n", "words"],
  ["lt-in-backtick-note", "Intro.\n\n````{note}\n```{list-table}\n* - Alpha\n  - Delta words\n```\n````\n", "words"],
  ["words-beside-in-note", `Intro.\n\n::::{note}\nLead words here.\n\n${LT}\n::::\n`, "here"],
]);
