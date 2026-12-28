# Before and after, CR-137

Before: base `a1b286d`. After: head `2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2`.
The change is in text output of the CLIs, so the pairs are text, not screenshots.
The bundles are disposable ones written by the verifier; `<bundle>` stands for their folder.

## 1. validate, concept not UTF-8

A traceback becomes one E1 that names the file.

Reproduce: append the bytes `\ncaf\xe9\n` to `kb/broken.md`; then `okf-schema validate --path kb`.

Before (base a1b286d): exit 1, files written: none

```
Traceback (most recent call last):
  [frames cut]
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 78: invalid continuation byte
```

After (head 2b14e9e): exit 1, files written: none

```
-- stdout

<bundle>/kb/broken.md

<bundle>/kb/good.md

<bundle>/kb/index.md
-- stderr
  ERROR   [E1] File '<bundle>/kb/broken.md' is not valid UTF-8 (line 11, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
  WARNING [W3] No provenance timestamp in '<bundle>/kb/good.md'. Add 'generated.at: <ISO-8601-datetime>' to the frontmatter.
  WARNING [W27] File '<bundle>/kb/index.md' has no section of links: OKF 0.3 groups the entries of an index under a heading. Fix: write a heading such as '# Contents' and list the links below it. 'okf-schema index' or 'okfkb update' writes the list; when the file holds text with no heading, add the heading by hand above the list.

Validation failed: 1 error(s), 2 warning(s).
```

## 2. validate, impossible date

Same for `when: 2026-13-45`.

Reproduce: set `when: 2026-13-45` in `kb/broken.md`; then `okf-schema validate --path kb`.

Before (base a1b286d): exit 1, files written: none

```
Traceback (most recent call last):
  [frames cut]
ValueError: month must be in 1..12
```

After (head 2b14e9e): exit 1, files written: none

```
-- stdout

<bundle>/kb/broken.md

<bundle>/kb/good.md

<bundle>/kb/index.md
-- stderr
  ERROR   [E1] File '<bundle>/kb/broken.md' has frontmatter that cannot be read: month must be in 1..12. Fix: correct the value.
  WARNING [W3] No provenance timestamp in '<bundle>/kb/good.md'. Add 'generated.at: <ISO-8601-datetime>' to the frontmatter.
  WARNING [W27] File '<bundle>/kb/index.md' has no section of links: OKF 0.3 groups the entries of an index under a heading. Fix: write a heading such as '# Contents' and list the links below it. 'okf-schema index' or 'okfkb update' writes the list; when the file holds text with no heading, add the heading by hand above the list.

Validation failed: 1 error(s), 2 warning(s).
```

## 3. list, concept not UTF-8

The file was left out in silence; it is now listed, with an E1.

Reproduce: append the bytes `\ncaf\xe9\n` to `kb/broken.md`; then `okf-schema list --path kb`.

Before (base a1b286d): exit 0, files written: none

```
-- stdout
good.md  Note  Good
```

After (head 2b14e9e): exit 0, files written: none

```
-- stdout
broken.md    Broken
good.md  Note  Good
-- stderr

kb/broken.md
  ERROR   [E1] File 'kb/broken.md' is not valid UTF-8 (line 11, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
```

## 4. okfkb get on the unreadable file

A wrong `No node matches id` becomes the E1.

Reproduce: append the bytes `\ncaf\xe9\n` to `kb/concepts/broken.md`; then `okfkb get concepts/broken kb`.

Before (base a1b286d): exit 1, files written: none

```
-- stderr
Error: No node matches id 'concepts/broken' in bundle kb.
```

After (head 2b14e9e): exit 1, files written: none

```
-- stderr

kb/concepts/broken.md
  ERROR   [E1] File 'kb/concepts/broken.md' is not valid UTF-8 (line 17, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
```

## 5. okfreq validate, requirement not UTF-8

A traceback becomes one `Error:` line.

Reproduce: append the bytes `\ncaf\xe9\n` to a requirement document; then `okfreq validate proj`.

Before (base a1b286d): exit 1, files written: none

```
Traceback (most recent call last):
  [frames cut]
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 1211: invalid continuation byte
```

After (head 2b14e9e): exit 1, files written: none

```
-- stderr
Error: <bundle>/proj/.agents/requirements/tiers/swrs/SwRS-default-001.md: missing or invalid mapping frontmatter: not valid UTF-8 (line 54, byte 0xe9); save the file as UTF-8. Every .md file under tiers/ is a requirement. Restore the requirement's frontmatter (a mapping with its id), or, if the file is an annex, move it outside tiers/
```

## 6. okfreq retire, log.md not UTF-8

Before, the requirement was deleted and config.yml written, then a traceback. After, nothing is written.

Reproduce: append the bytes `\ncaf\xe9\n` to `tiers/log.md`; then `okfreq retire SwRS-default-002 --path proj --yes`.

Before (base a1b286d): exit 1, files written: proj/.agents/requirements/config.yml, proj/.agents/requirements/tiers/swrs/SwRS-default-002.md

```
Traceback (most recent call last):
  [frames cut]
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 32: invalid continuation byte
```

After (head 2b14e9e): exit 1, files written: none

```
-- stderr
Error: E1 <bundle>/proj/.agents/requirements/tiers/log.md: File '<bundle>/proj/.agents/requirements/tiers/log.md' is not valid UTF-8 (line 5, byte 0xe9), so nothing in it was read. Fix: save the file as UTF-8.
```

## 7. okfreq validate, type schema not UTF-8

A traceback becomes the W17 cause.

Reproduce: append the bytes `\n# caf\xe9\n` to `tiers/_schema/swrs.schema.yaml`; then `okfreq validate proj`.

Before (base a1b286d): exit 1, files written: none

```
Traceback (most recent call last):
  [frames cut]
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 1418: invalid continuation byte
```

After (head 2b14e9e): exit 1, files written: none

```
-- stderr
Error: missing requirement schema for type SwRS: <bundle>/proj/.agents/requirements/tiers/_schema (W17 <bundle>/proj/.agents/requirements/tiers/_schema/swrs.schema.yaml: schema file 'swrs.schema.yaml' cannot be parsed: not valid UTF-8 (line 52, byte 0xe9))
```

