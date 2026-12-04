const run = require("./r2-harness.cjs");
const CSV = ":::{csv-table}\nAlpha,Beta\nGamma,Delta words\n:::";
run([
  ["csv-top", `Intro.\n\n${CSV}\n`, "words"],
  ["csv-in-note", `Intro.\n\n::::{note}\n${CSV}\n::::\n`, "words"],
  ["csv-in-topic", `Intro.\n\n::::{topic} T\n${CSV}\n::::\n`, "words"],
  ["csv-in-quote", "Intro.\n\n> :::{csv-table}\n> Gamma,Delta words\n> :::\n", "words"],
  ["csv-in-list", "- item\n\n  :::{csv-table}\n  Gamma,Delta words\n  :::\n", "words"],
  ["lt-first-cell-quote", "Intro.\n\n> :::{list-table}\n> * - Alpha words\n>   - Delta\n> :::\n", "words"],
]);
