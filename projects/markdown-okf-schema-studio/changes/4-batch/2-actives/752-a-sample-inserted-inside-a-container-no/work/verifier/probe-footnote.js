// Known gap 4 (footnote definition under a (label)= line): a sweep of shapes, to see the gap is real.
const { head, parse, place } = require("./lib");
const SHAPES = [
  "- a\n\n  (x)=\n  [^1]: no‸te\n\n# Head\n\ntail",
  "- a\n\n  (x)=\n[^1]: no‸te\n\n# Head\n\ntail",
  "- a‸a\n\n  (x)=\n[^1]: note\n\n# Head\n\ntail",
  "- a\n\n  (x)=\n  [^1]: note\nla‸zy\n\ntail",
  "(x)=\n[^1]: no‸te\n- item\n\ntail",
  "(x)=\n[^1]: no‸te\n\n    more\n\n# Head\n\ntail",
  "(x‸)=\n[^1]: note\n\n# Head\n\ntail",
  "- (x)=\n  [^1]: no‸te\n\n  # Head\n\ntail",
  "- a‸a\n  (x)=\n  [^1]: note\n- b\n\ntail",
  "- a‸a\n\n  [^1]: note\n\n      (x)=\n\n# Head\n\ntail",
  "- a‸a\n\n[^1]: note\n\n  (x)=\n\n# Head\n\ntail",
  "[^1]: note\n    (x)=\n# He‸ad\n\ntail",
];
for (const s of SHAPES) console.log(`${JSON.stringify(s)}\n  -> ${place(head, "mermaid", undefined, s)}`);
