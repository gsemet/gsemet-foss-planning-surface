// Round 4, seventh set: rows that look like a table's delimiter and are shown as text.
module.exports = [
  ["lazy-bare", "Intro.\n\n> plain words\nHead | Other\n--- | ---\n\nAfter.\n", ["plain", "Head", "---"]],
  ["lazy-piped", "Intro.\n\n> plain words\n| Head |\n| --- |\n\nAfter.\n", ["plain", "Head", "---"]],
  ["dash-item", "Intro.\n\nplain words\nHead | Other\n- | -\n\nAfter.\n", ["plain", "Head", "|"]],
  ["real-table", "Intro.\n\nHead | Other\n--- | ---\ncell | more\n\nAfter.\n", ["Head", "cell"]],
];
