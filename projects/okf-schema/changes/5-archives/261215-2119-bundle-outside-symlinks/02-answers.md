Short name: `outside-links`

# Answers

## 2026-11-25: decisions taken in the grill of `56-show-extensionless-names`

- show-names-Q5, free answer: "Un bundle doit être auto contenu selon la specs donc on interdit
  les liens symbolique qui sortent".
- show-names-Q8: "A. show + nouveau CR (recommandé)": that CR changes `show` only; this item
  handles `validate`, `list`, `index`, `backlinks` and `lint`.
- show-names-Q11: "B. Nouvelle exigence": CR 56 creates a proposed requirement "stay inside the
  bundle"; this item adds the other commands to it rather than writing the rule again.

## 2026-12-15: grill of this item

- Check against main (commit ced5465, OKF 0.3 support, CR-106): SwRS-OKFSCHEMA-CORE-010 S4 already
  refuses a bundle whose links leave it, for `validate`, `list`, `index`, `backlinks`, `lint`,
  `stats` and `okfkb`; `BundleBoundaryError` is handled in the CLIs; tests are in
  `tests/test_okf03_boundary.py` and `tests/test_okfreq_boundary.py`.
- Decision, free answer from the options: close as done (recommended option chosen).
- Destination: none, the item is closed.
