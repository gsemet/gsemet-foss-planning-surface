const q = "> intro text\n>\n> ```\n> code\n> ```\n>\n> plain words\n";
const a = "> [!NOTE]\n> intro text\n>\n> ```\n> code\n> ```\n>\n> plain words\n";
module.exports = [
  ["quote-fence-first-page", q, { word: "plain" }],
  ["quote-fence-first-moved", q, { offsets: "plain" }],
  ["quote-fence-second-page", q, { word: "words" }],
  ["alert-fence-first-page", a, { word: "plain" }],
];
