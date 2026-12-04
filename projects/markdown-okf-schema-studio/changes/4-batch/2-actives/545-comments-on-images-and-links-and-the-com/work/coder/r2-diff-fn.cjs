const F = (h) => `x[^1]\n\n[^1]: First words.\n\n    ${h}\n\nAfter.\n`;
module.exports = [
  ["fnHead", F("## Head title"), F("## Head [[title]]"), F("## [[Head]] title"), F("## Head [[title]] x").replace(" x", "")],
  ["fnHeadOnly", "x[^1]\n\n[^1]: ## Head title\n", "x[^1]\n\n[^1]: ## Head [[title]]\n"],
  ["topHead", "# Head title\n", "# Head [[title]]\n"],
];
