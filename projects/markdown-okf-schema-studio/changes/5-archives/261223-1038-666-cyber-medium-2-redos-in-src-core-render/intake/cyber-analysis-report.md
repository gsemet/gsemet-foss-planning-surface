# 🔒 Cybersecurity Analysis Report

*Generated: 2026-12-07 22:29:57 UTC*

## Summary

**Total findings: 53**

| Severity | Count |
|----------|-------|
| 🟠 HIGH | 1 |
| 🟡 MEDIUM | 25 |
| 🔵 LOW | 27 |

| Status | Count |
|--------|-------|
| 🔴 OPEN | 53 |

## Findings

| ID | Severity | Confidence | Status | Fix | File | Title |
|----|----------|------------|--------|-----|------|-------|
| `c7a4533f` | 🟠 HIGH | 100% | OPEN | — | `src/core/security/html-sanitizer.ts` | CSP Bypass and Stored XSS via Attribute `>` Breakout in `injectContentSecurityPolicy` |
| `27c13972` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/security/svgSanitizer.ts` | Unbounded Recursion on Deeply Nested SVG Elements Causes Stack Overflow DoS in sanitizeSvg |
| `1ef4152e` | 🟡 MEDIUM | 90% | OPEN | — | `src/core/security/svgSanitizer.ts` | Polynomial ReDoS on Unbounded SVG Style Attribute Declarations in styleDeclarations |
| `8e8f504f` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/mystRawHtml.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in Raw HTML Tokenizer |
| `68f9e04e` | 🟡 MEDIUM | 88% | OPEN | — | `src/core/render/mystSyntaxDetect.ts` | Quadratic Time and Memory Complexity in Inline Dollar-Math Line Resolution |
| `9b9265a4` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/plantUmlIncludes.ts` | PlantUML Workspace Confinement Bypass and Arbitrary Local File Read in findEscapingPlantUmlInclude |
| `376e1f02` | 🟡 MEDIUM | 92% | OPEN | — | `src/core/render/renderPipeline.ts` | Bypass of restrictedReads File-Read Confinement via External PlantUML JAR Pipeline in renderPreviewDocument |
| `dd2d5a9d` | 🟡 MEDIUM | 90% | OPEN | — | `src/core/render/frontmatterValues.ts` | Polynomial ReDoS in Frontmatter Flow Value Whitespace Normalization (oneLine) |
| `1b462282` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/chartInline.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in CSV/TSV Cell Type Parser (`typed`) |
| `3cd47c3d` | 🟡 MEDIUM | 100% | OPEN | — | `src/core/render/chartInline.ts` | Exponential Data Expansion ("Billion Laughs" DoS) via Recursive Traversal of Inlined JSON Values in `inlineChartFiles` |
| `6af508da` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/mystGridToctree.ts` | Polynomial ReDoS in {toctree} Explicit Title Parsing (toctreeEntries) |
| `89ad99ea` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/mystGridToctree.ts` | Polynomial ReDoS in ATX Heading Extraction (scanFirstHeading) |
| `eac5676d` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/mystGridToctree.ts` | Polynomial ReDoS in Heading Markdown Stripping (cleanHeading) |
| `97a21950` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/mystContextTags.ts` | Polynomial ReDoS in Context Tag Boundary Regex (`UNSUPPORTED_CONTEXT_TAG`) |
| `b27fc994` | 🟡 MEDIUM | 90% | OPEN | — | `src/core/render/mystContextTags.ts` | Unbounded Recursive Re-Parsing and Stack Exhaustion in `splitGroupedContextTagHtml` |
| `0d104bd1` | 🟡 MEDIUM | 90% | OPEN | — | `src/core/render/mystBoxLines.ts` | Polynomial ReDoS and Quadratic Tag Scanning in htmlTags HTML Block Parser |
| `7cd9013e` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/mystBlockTransforms.ts` | Polynomial ReDoS in normalizeRawDetailsAndKbd via Overlapping Quantifiers in RAW_DETAILS_HEAD and RAW_DETAILS_WHOLE |
| `5e9de338` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/render/documentGlob.ts` | Regular Expression Denial of Service (ReDoS) in globToRegExp via Uncollapsed Wildcards |
| `806a4db8` | 🟡 MEDIUM | 100% | OPEN | — | `src/core/render/chartData.ts` | Exponential Graph Traversal DoS on Cyclic Chart Specs in chartDataUrls |
| `f16d9587` | 🟡 MEDIUM | 100% | OPEN | — | `src/core/render/chartData.ts` | Unchecked Cyclic YAML Alias Resolution in parseChartSource Enables Downstream Traversal DoS |
| `5a10dd1d` | 🟡 MEDIUM | 100% | OPEN | — | `src/core/preview/previewStatus.ts` | Unescaped String.prototype.replace Dollar-Pattern Injection in setPreviewStatus Causes Raw HTML Injection and Quadratic DoS |
| `09d0a977` | 🟡 MEDIUM | 100% | OPEN | — | `src/core/frontmatter/okfFrontmatter.ts` | Path Traversal in Schema `$ref` Resolution Allows Arbitrary File Read Outside Schema and Workspace Directories |
| `426006b6` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/export/exportContent.ts` | Bypass of javascript: URL Sanitization in guardAttributes Allows Stored XSS in Exported HTML |
| `500a08b6` | 🟡 MEDIUM | 100% | OPEN | — | `src/core/comments/inlineThread.ts` | Polynomial ReDoS in parseThreadBody via Trailing Whitespace and Newline Regular Expressions |
| `4769e3b7` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/comments/inFileThreads.ts` | Quadratic O(N^2) Comment Scanning and Overlapping Range Explosion in findThreadComments |
| `186a2498` | 🟡 MEDIUM | 95% | OPEN | — | `src/core/comments/inFileThreads.ts` | Quadratic O(N^2) Full-Block Re-Splitting and Unclosed Tag Scanning in readThreadBlock |
| `ce6bba9e` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/linkEditActions.ts` | Polynomial ReDoS in linkDraft via Overlapping Whitespace Quantifiers in LINK_PATTERN |
| `4c8d175e` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/linkEditActions.ts` | Polynomial ReDoS in imageDraft via Overlapping Whitespace Quantifiers in IMAGE_PATTERN |
| `ce5093a5` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/linkEditActions.ts` | Polynomial ReDoS in imageAltExit on Enter Keypress via Overlapping Whitespace Quantifiers in IMAGE_PATTERN |
| `6e4aa39c` | 🔵 LOW | 85% | OPEN | — | `src/page/modules/markdownTable.ts` | Polynomial ReDoS in Markdown Table Block-ID Lifting (`serializePipe` / `BLOCK_ID_END`) |
| `a6914c6b` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/listTableMove.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in readListTable Directive and Option Parsing |
| `fd3c6917` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/listTableMove.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in moveListTableColumn Widths Option Parsing |
| `eb714788` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/figureDirective.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in parseFigure via openPattern and optionPattern |
| `e06608e6` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/figureDirective.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in locateFigure via openPattern |
| `b4c10f79` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/codeBlockDirective.ts` | Cubic Polynomial ReDoS in Code-Block Directive Parser (`parse`) via Overlapping Whitespace Quantifiers |
| `91c260d6` | 🔵 LOW | 90% | OPEN | — | `src/page/modules/codeBlockDirective.ts` | Cubic Polynomial ReDoS in Code-Block Directive Locator (`locate`) via Overlapping Whitespace Quantifiers |
| `bc2e30bc` | 🔵 LOW | 95% | OPEN | — | `src/page/modules/exportSnapshot.ts` | Polynomial ReDoS in localizeChartReferences URL Fragment Regex (PAGE_URL_REFERENCE) |
| `938d07cf` | 🔵 LOW | 90% | OPEN | — | `src/core/render/plantUmlIncludes.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in PlantUML Include Directive Parser |
| `7d3c198e` | 🔵 LOW | 100% | OPEN | — | `src/core/paste/htmlToMarkdown.ts` | Unbounded mso-list Level Causes Excessive Memory Allocation and Host OOM Crash in wordListItem |
| `88e710d3` | 🔵 LOW | 100% | OPEN | — | `src/core/paste/htmlToMarkdown.ts` | Quadratic Table Cell Padding Amplification Causes Host OOM Crash and DoS in renderTable |
| `77f894de` | 🔵 LOW | 100% | OPEN | — | `src/core/paste/htmlToMarkdown.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in wrap |
| `38247e7a` | 🔵 LOW | 95% | OPEN | — | `src/core/paste/htmlToMarkdown.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in cleanParagraph |
| `92d926ea` | 🔵 LOW | 95% | OPEN | — | `src/core/paste/htmlToMarkdown.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in inline CSS Strikethrough Detection |
| `f4bcaa16` | 🔵 LOW | 95% | OPEN | — | `src/core/navigation/previewNavigation.ts` | Quartic ReDoS in markdownFragmentRange ATX Heading Regex via Unsplit Line Terminators |
| `a47da389` | 🔵 LOW | 90% | OPEN | — | `src/core/mapping/rawCopyScan.ts` | Polynomial ReDoS in ATX Heading Trailing-Hash Regex in scanSource |
| `3b20928a` | 🔵 LOW | 85% | OPEN | — | `src/core/mapping/rawCopyScan.ts` | Quadratic Line Rescanning in htmlBlockEnd for Unclosed HTML Blocks Inside Containers |
| `bfb10a6a` | 🔵 LOW | 100% | OPEN | — | `src/core/mapping/mystTargets.ts` | Cubic Regular Expression Denial of Service (ReDoS) in bibKeys Title Parsing |
| `79c3cadf` | 🔵 LOW | 100% | OPEN | — | `src/core/mapping/mystTargets.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in documentTargets Heading Extraction |
| `f2151dd4` | 🔵 LOW | 100% | OPEN | — | `src/core/mapping/insertion.ts` | Exponential ReDoS via Ambiguous Trailing Line-Break Regex in insertionText |
| `c8f061e6` | 🔵 LOW | 100% | OPEN | — | `src/core/mapping/dropReferences.ts` | Cubic Regular Expression Denial of Service (ReDoS) in firstHeadingTitle via Unsplit U+2028/U+2029 Line Terminators |
| `6165a7c6` | 🔵 LOW | 100% | OPEN | — | `src/core/edits/findReplace.ts` | Exponential ReDoS in REFERENCE_DEFINITION Blockquote Prefix Matching inside hiddenSpans |
| `bc945d43` | 🔵 LOW | 85% | OPEN | — | `src/core/comments/inlineThread.ts` | HTML Comment Breakout and Content Injection via Unsanitized '-->' in cleanThreadAuthor |
| `32ae6677` | 🔵 LOW | 100% | OPEN | — | `src/core/comments/anchoring.ts` | Polynomial Regular Expression Denial of Service (ReDoS) in plainInline during comment re-anchoring |

## Details

### 1. 🔴 CSP Bypass and Stored XSS via Attribute `>` Breakout in `injectContentSecurityPolicy` (`c7a4533f`)

- **Severity**: 🟠 HIGH
- **Status**: OPEN
- **Type**: CWE-79
- **File**: `src/core/security/html-sanitizer.ts` (L591–604)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Summary
`injectContentSecurityPolicy` (lines 591–604) injects the preview `<meta http-equiv="Content-Security-Policy" ...>` tag and strips existing CSP `<meta>` tags via regex-based string splicing (`HEAD_OPENING` at line 574 and `CSP_META` at line 576) rather than operating on the parsed HTML AST. Both regular expressions use `[^>]*` to match tag attributes, assuming `>` cannot appear inside an attribute value. However, `parse5.serialize` (called by `rewriteSphinxHtml` at line 569) follows the WHATWG HTML serialization specification and escapes only `&`, `\u00a0`, and `"` in double-quoted attribute values—leaving `<` and `>` unescaped. Because `rewriteSphinxHtml` allows `<head>` and `<meta>` elements (`ALLOWED_ELEMENTS`, line 58) along with attributes such as `title`, `class`, `id`, `name`, `content`, and `data-okf-*` (`ALLOWED_ATTRIBUTES` / `ALLOWED_ATTRIBUTE_PREFIXES`, lines 75–94), an attacker can place `>` inside an attribute on `<head>` or `<meta>` to break the regex splice, completely swallow the injected Content Security Policy `<meta>` tag into `<head>`'s attributes, and inject arbitrary inline `<script>` / HTML into the preview webview.

### Data-Flow Trace
1. **Source**: Untrusted Markdown / Sphinx HTML (`sphinxHtml`) enters `buildPreviewWebviewHtml` (`src/session/webview.ts:171`), which calls `rewriteSphinxHtml(sphinxHtml, ...)` (`src/core/security/html-sanitizer.ts:542`) and then `injectContentSecurityPolicy(withFrontmatter, csp)` (`src/session/webview.ts:299` -> `src/core/security/html-sanitizer.ts:591`).
2. **Sanitization / Validation & Why It Is Insufficient**:
   - In `rewriteSphinxHtml` (lines 542–572), `parse(html)` parses the input using `parse5`'s full document parser. When raw HTML begins with `<head ...>`, the HTML5 tree builder ("before html" -> "before head" insertion modes) creates `<html>` with no attributes and adopts the `<head>` token—preserving its attributes—as the document `<head>`.
   - `rewriteNode` (lines 270–508) permits `<head>` and `<meta>` (`ALLOWED_ELEMENTS`, line 58) and retains allowed attributes (`title`, `class`, `id`, `name`, `content`, `data-okf-*`, etc.) without restricting `<` or `>`.
   - `serialize(document)` (line 569) serializes `<` and `>` literally inside double-quoted attribute values.
   - In `injectContentSecurityPolicy` (lines 591–604), `SERIALIZED_PREFIX` (lines 582–583) carefully accounts for quoted `>` inside `<html ...>` attributes (`(?:\s+[^\s"'>/=]+(?:="[^"]*")?)*`), as noted in the comment at lines 593–594. However, `HEAD_OPENING = /<head(?:\s[^>]*)?>/iu` (line 574) and `CSP_META = /<meta\s[^>]*?\bhttp-equiv\s*=\s*["']?content-security-policy["']?[^>]*>/giu` (line 576) both use `[^>]*`, prematurely terminating at the first `>` inside a double-quoted attribute value.
3. **Sink**: Line 603 splices `${meta}` and `headContent.replace(CSP_META, "")` directly into raw HTML at `headStart`:
   ```ts
   return `${html.slice(0, headStart)}${meta}${headContent.replace(CSP_META, "")}${headEnd === -1 ? "" : html.slice(headEnd)}`;
   ```

### Concrete Triggering Input Trace
**Vector 1 — Full CSP Bypass + Arbitrary `<script>` Execution via `<head>` attributes:**
Consider a Markdown document starting with the following CommonMark HTML block:
```html
<head title=">" class="><script>alert(1)</script>">
```
1. `rewriteSphinxHtml` parses and serializes this into:
   `<html><head title=">" class="><script>alert(1)</script>"></head><body><main ...></main></body></html>`
2. In `injectContentSecurityPolicy`:
   - `HEAD_OPENING.exec(html)` matches `<head title=">` (`opening.index = 6`, `headStart = 20`).
   - `html.slice(0, 6)` is `"<html>"`, which passes `SERIALIZED_PREFIX.test(...)` at line 595, taking the string-splice path instead of `injectContentSecurityPolicyInTree`.
   - Line 603 splices `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; ...">` immediately after `<head title=">`, producing:
     `<html><head title="><meta http-equiv="Content-Security-Policy" content="default-src 'none'; ...">" class="><script>alert(1)</script>">...</head><body>...`
3. When the webview browser parses this HTML:
   - The opening `"` of `http-equiv="` closes `title="`, so `title` gets value `><meta http-equiv=`.
   - `Content-Security-Policy"` and `content="default-src 'none'; ..."` are parsed as attributes on `<head>`, and the `>` at the end of `${meta}` closes the `<head>` start tag. The CSP `<meta>` element is completely swallowed into `<head>`'s attributes, leaving the document with **no Content Security Policy**.
   - The remaining characters `" class="><script>alert(1)</script>">` are parsed in HTML Data state outside `<head>`'s start tag, creating and executing a live `<script>alert(1)</script>` element with unrestricted scripting and network access.

**Vector 2 — Post-Sanitization HTML Injection via `CSP_META` on `<meta>`:**
Even when `<head>` itself has no attributes, a `<meta>` tag inside `<head>`:
```html
<meta name="author" content="http-equiv=content-security-policy" title="><script src=x></script>">
```
passes `rewriteSphinxHtml` (no `http-equiv` attribute is present, while `name`, `content`, and `title` are in `ALLOWED_ATTRIBUTES`). At line 603, `headContent.replace(CSP_META, "")` matches from `<meta ` up to the `>` inside `title=">`, deleting that prefix and leaving raw `<script src=x></script>">` unescaped in `<head>`.

### Remediation
Avoid regex string splicing on tags that can carry user-controlled attributes: either tighten `HEAD_OPENING` to `^<head>$` (falling back to `injectContentSecurityPolicyInTree` whenever `<head>` has attributes) and remove `CSP_META` tags in the AST during `rewriteSphinxHtml` (where `<meta http-equiv="content-security-policy">` is already stripped because `http-equiv` is not in `ALLOWED_ATTRIBUTES`), or always inject the CSP `<meta>` node directly into the `parse5` AST before serialization in `rewriteSphinxHtml`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function injectContentSecurityPolicy(html: string, contentSecurityPolicy: string): string {
  const opening = HEAD_OPENING.exec(html);
  // The splice is safe only when everything before the head is the serializer's own prefix; a head-like
  // text inside an attribute value of the root element would otherwise swallow the policy.
  if (!opening || !SERIALIZED_PREFIX.test(html.slice(0, opening.index))) {
    return injectContentSecurityPolicyInTree(html, contentSecurityPolicy);
  }
  const headStart = opening.index + opening[0].length;
  HEAD_CLOSING.lastIndex = headStart;
  const headEnd = HEAD_CLOSING.exec(html)?.index ?? -1;
  const headContent = headEnd === -1 ? html.slice(headStart) : html.slice(headStart, headEnd);
  const meta = `<meta http-equiv="Content-Security-Policy" content="${escapeAttributeValue(contentSecurityPolicy)}">`;
  return `${html.slice(0, headStart)}${meta}${headContent.replace(CSP_META, "")}${headEnd === -1 ? "" : html.slice(headEnd)}`;
}
```

</details>

---

### 2. 🔴 Unbounded Recursion on Deeply Nested SVG Elements Causes Stack Overflow DoS in sanitizeSvg (`27c13972`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-674
- **File**: `src/core/security/svgSanitizer.ts` (L295–304)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Analysis
`sanitizeSvg` (lines 295–304) parses untrusted SVG markup via `parse5.parseFragment(source)` and traverses the resulting syntax tree using unbounded call-stack recursion in `collectIds` (lines 139–144), `sanitizeNode` (lines 245–263), and `textOf` (lines 240–243), without enforcing a maximum element nesting depth or using an explicit heap stack.

1. **Source**: Untrusted SVG markup enters `sanitizeSvg(source, idPrefix)` (line 295), called during Markdown rendering in `src/core/render/svgPictures.ts` (line 161) for `svg` fenced code blocks and raw `<svg>` blocks, as well as via the exported `sanitizeSvg` API.
2. **Sanitization/Validation**: Line 296 checks only `if (source.length > MAX_SOURCE_LENGTH) return undefined;` (`MAX_SOURCE_LENGTH = 400_000`). Unlike `src/core/security/html-sanitizer.ts` (which uses an explicit `WalkFrame[]` heap stack and caps nesting at `MAX_SANITIZER_DEPTH = 256`), `svgSanitizer.ts` enforces no nesting depth limit. Because `parse5.parseFragment` constructs the DOM tree iteratively using an explicit `openElements` array rather than JS recursion, an input well under `400,000` bytes produces an arbitrarily deep `ParsedNode` tree (up to ~133,331 nested `<g>` elements).
3. **Sink**:
   - Line 300 calls `collectIds(svg, ids)`, which recurses directly on `childNodes` at line 143 (`for (const child of node.childNodes ?? []) collectIds(child, ids);`).
   - Line 302 calls `sanitizeNode(svg, ids, run)`, which recurses via `Array.prototype.flatMap` at line 261 (`(node.childNodes ?? []).flatMap((child) => sanitizeNode(child, ids, run))`, pushing two stack frames per tree level) and via `textOf` at line 242 (`(node.childNodes ?? []).map(textOf)`).

### Concrete Triggering Input Trace
Consider a Markdown document containing an `svg` fenced code block of ~45 KB (or ~105 KB with explicit closing tags):
````markdown
```svg
<svg><g><g><g>... (repeated 15,000 times) ...</g></g></g></svg>
```
````
1. `renderSvgNodes` (`src/core/render/svgPictures.ts:161`) passes the 105,011-character string (`<svg>` + `<g>`.repeat(15000) + `</g>`.repeat(15000) + `</svg>`) to `sanitizeSvg(source, "okf-svg-1-")`.
2. Line 296 passes because `105,011 <= 400,000`.
3. Line 297 (`parseFragment(source)`) iteratively constructs a `ParsedNode` chain of depth 15,001 without overflowing the call stack.
4. Line 300 invokes `collectIds(svg, ids)` (lines 139–144), pushing 15,001 stack frames (and even at ~5,000 nested `<g>` tags, `sanitizeNode` + `flatMap` at lines 245–263 pushes ~10,000 frames), exceeding V8's call stack limit and throwing an uncaught `RangeError: Maximum call stack size exceeded` before `html-sanitizer.ts` ever runs, crashing the document render pass.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function sanitizeSvg(source: string, idPrefix: string): SanitizedSvg | undefined {
  if (source.length > MAX_SOURCE_LENGTH) return undefined;
  const svg = findSvg(parseFragment(source) as unknown as ParsedNode);
  if (!svg) return undefined;
  const ids = new Set<string>();
  collectIds(svg, ids);
  const run: Run = { prefix: idPrefix, removed: new Set() };
  const [element] = sanitizeNode(svg, ids, run);
  return element?.type === "element" ? { element, removed: [...run.removed] } : undefined;
}
```

</details>

---

### 3. 🔴 Polynomial ReDoS on Unbounded SVG Style Attribute Declarations in styleDeclarations (`1ef4152e`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/security/svgSanitizer.ts` (L178–191)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Analysis
`styleDeclarations` (lines 178–191) strips trailing `!important` annotations from SVG `style` attribute declarations using an unanchored regular expression with a leading unbounded quantifier (`/\s*!important$/iu`) BEFORE any attribute-level length cap is enforced, causing quadratic `O(N^2)` CPU time consumption on inputs up to `MAX_SOURCE_LENGTH` (`400,000` characters).

1. **Source**: Untrusted SVG markup enters `sanitizeSvg(source, idPrefix)` (line 295, called from `src/core/render/svgPictures.ts:161` on Markdown `svg` fenced blocks and raw `<svg>` blocks), which passes element attributes to `sanitizeAttributes` (lines 193–238) and `style` attribute values directly to `styleDeclarations(value, run)` (line 216).
2. **Sanitization/Validation**: While `safeValue` enforces `value.length > 4000` (line 157), `sanitizeAttributes` invokes `styleDeclarations(value, run)` on line 216 **before** calling `safeValue` on line 233. Thus, `style` is bounded only by `MAX_SOURCE_LENGTH = 400_000` (line 296). Furthermore, `declaration.slice(separator + 1).trim()` on line 185 removes only leading and trailing whitespace, preserving arbitrary runs of internal whitespace when bounded by non-whitespace characters.
3. **Sink**: Line 185 executes `.replace(/\s*!important$/iu, "")` on the untrusted declaration value. Because `\s*` is unanchored at the start and nullable (`0` to `∞` characters), V8's Irregexp engine cannot anchor the match start from `$` and cannot skip internal whitespace runs via QuickCheck or Boyer-Moore lookahead (since `' '` is a valid character at every lookahead offset `0..9` of `\s*!important`). At each starting index `i` across a run of `K` internal spaces followed by a non-`!` character, `\s*` scans all remaining `K - i` spaces before failing on `!`, performing `K * (K + 1) / 2` steps.

### Concrete Triggering Input Trace
Consider a single-line `<svg>` block (or `svg` fenced code block) of `399,927` bytes (`<= MAX_SOURCE_LENGTH`):
```xml
<svg style="fill:a                                 ... (399,900 spaces) ...                                 a"></svg>
```
1. `sanitizeSvg` accepts `source` (`399,927 <= 400_000`) and parses `<svg>` via `parseFragment`.
2. `sanitizeAttributes` sees `name === "style"` (line 215) and passes the `399,907`-character `value` directly to `styleDeclarations(value, run)` (line 216), prior to the 4,000-character check in `safeValue` (line 233).
3. In `styleDeclarations`, `property` resolves to `"fill"`, which passes `PRESENTATION.has("fill")` (line 184).
4. `declaration.slice(separator + 1).trim()` produces `"a" + " ".repeat(399900) + "a"` (`399,902` characters).
5. `.replace(/\s*!important$/iu, "")` (line 185) scans from every space index `1..399,900` to index `399,901` (`'a' !== '!'`), executing `~7.996 * 10^10` (~80 billion) character comparisons and freezing the JavaScript thread for tens of seconds on a single SVG block.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function styleDeclarations(style: string, run: Run): Array<[string, string]> {
  const declarations: Array<[string, string]> = [];
  for (const declaration of style.split(";")) {
    const separator = declaration.indexOf(":");
    if (separator < 0) continue;
    const property = declaration.slice(0, separator).trim().toLowerCase();
    if (PRESENTATION.has(property)) {
      declarations.push([property, declaration.slice(separator + 1).trim().replace(/\s*!important$/iu, "")]);
    } else if (property !== "") {
      run.removed.add(`style: ${property}`);
    }
  }
  return declarations;
}
```

</details>

---

### 4. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in Raw HTML Tokenizer (`8e8f504f`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/mystRawHtml.ts` (L93–132)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

`mystRawHtml.ts` defines the regular expression `TAG` at line 43:
```ts
const TAG = /<!--[\s\S]*?-->|<\/([A-Za-z][\w-]*)\s*>|<([A-Za-z][\w-]*)((?:"[^"]*"|'[^']*'|[^>"'])*)>/gu;
```
and evaluates it against untrusted raw HTML node text in `tokenize` (`const scan = new RegExp(TAG.source, "gu"); for (let match = scan.exec(value); ...)` at lines 104-105) as well as `holdsElements` (`value.matchAll(TAG)` at line 75). This introduces polynomial `O(N^2)` regular expression complexity (ReDoS) via three distinct mechanisms:

1. **Overlapping tag-name and attribute quantifiers (`[\w-]*` vs `[^>"']*`)**: In the third alternation branch `<([A-Za-z][\w-]*)((?:"[^"]*"|'[^']*'|[^>"'])*)>`, `[A-Za-z][\w-]*` is immediately followed by `((?:"[^"]*"|'[^']*'|[^>"'])*)` without requiring whitespace or `/` between the tag name and attributes (unlike `OPENING_TAG` in `./blockTagTitle.ts:11`). Because `[\w-]` is a subset of `[^>"']`, an unclosed `<` followed by `N` word characters and no closing `>` causes `[\w-]*` to greedily consume all `N - 1` characters, fail at `>`, and backtrack one character at a time while Group 3 re-scans all remaining `k` characters to EOF and backtracks on every step (`N * (N - 1) / 2` steps).
2. **Unbounded `<` matching in `[^>"']`**: Because `[^>"']` matches `<`, a sequence of `M` unclosed `<a ` substrings without `>` causes `scan.exec(value)` (and `value.matchAll(TAG)` at line 75) to scan from each `<` all the way to EOF, fail to find `>`, and repeat from the next `<` (`O(M^2)` steps).
3. **Unclosed HTML comments in alternation (`<!--[\s\S]*?-->`)**: When `M` occurrences of `<!--` appear without a closing `-->`, `holdsElements` (line 75) and `tokenize` (line 105) scan `[\s\S]*?` to EOF from every `<!--` offset (`O(M^2)` steps), unlike `DROPPED_WITH_CONTENT` at lines 111-115 which jumps `scan.lastIndex` to `value.length` when a closing tag is absent.

### Data Flow Trace
- **Source**: Untrusted Markdown/MyST text passed to `renderMyst(source, context)` (`src/core/render/mystRenderer.ts:454`, invoked via `renderPreviewSource` in `src/core/render/renderPipeline.ts:233` on opened documents and `{include}` files up to 5 MB, or directly via `expandRawHtmlElements` at `src/core/render/mystRawHtml.ts:307`).
- **Sanitization/Validation**: Source passes (`stripFrontmatter`, `prepareRawSvg`, `prepareCheckboxMarkers`, `expandGithubAlertsWithLines`, `prepareDollarAmounts`) pass non-SVG raw HTML blocks through untouched, and `mystParse` groups CommonMark Type 6 (`<div>\n...`) and Type 2 (`<!--...`) HTML blocks verbatim into a single `{ type: "html", value }` AST node with no length cap or syntax validation.
- **Sink**: `expandRawHtmlElements` (line 333) passes `child.value` into `tokenize` (lines 93-132), executing `scan.exec(value)` at line 105 (and `holdsElements` executes `value.matchAll(TAG)` at line 75).

### Concrete Triggering Input Trace
Consider the ~100 KB Markdown document:
```markdown
<div>
<aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa... (100,000 'a' characters, no '>')
```
1. `mystParse` sees `<div>` at the start of line 1 (matching CommonMark HTML Block Type 6) and consumes line 1 and line 2 verbatim into a single AST node `{ type: "html", value: "<div>\n<" + "a".repeat(100000) }`.
2. In `expandRawHtmlElements` (line 310), `holdsElements(child.value)` matches `<div>` at index 0 on the first iteration of `value.matchAll(TAG)` (line 75) and immediately returns `true`.
3. `tokenize(child.value, ...)` (line 333 -> line 93) matches `<div>` on the first `scan.exec(value)` call (`offset = 5`), then invokes `scan.exec(value)` at index 5 (`"\n<" + "a".repeat(100000)`). At index 6, `<([A-Za-z][\w-]*)((?:"[^"]*"|'[^']*'|[^>"'])*)>` performs `~5 * 10^9` backtracking operations before failing, blocking the rendering thread/process for tens of seconds (and minutes for larger inputs within the 5 MB include limit). Similarly, `"<!--".repeat(50000)` forms a CommonMark Type 2 HTML block that triggers `O(M^2)` re-scanning directly in `holdsElements` at line 75.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function tokenize(value: string, firstLine: number | undefined): Token[] {
  const tokens: Token[] = [];
  const lineAt = (offset: number): number | undefined =>
    firstLine === undefined ? undefined : firstLine + (value.slice(0, offset).match(/\n/gu)?.length ?? 0);
  let offset = 0;
  const text = (end: number): void => {
    const raw = value.slice(offset, end);
    if (raw !== "") {
      tokens.push({ kind: "text", name: "", attrs: [], raw, line: lineAt(offset), endLine: lineAt(end) });
    }
  };
  const scan = new RegExp(TAG.source, "gu");
  for (let match = scan.exec(value); match; match = scan.exec(value)) {
```

</details>

---

### 5. 🔴 Quadratic Time and Memory Complexity in Inline Dollar-Math Line Resolution (`68f9e04e`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333, CWE-407
- **File**: `src/core/render/mystSyntaxDetect.ts` (L74–185)
- **Confidence**: 88%

<details>
<summary>Analysis</summary>

### Summary
`detectMystSyntax` exhibits quadratic ($\Theta(N^2)$) CPU and memory allocation complexity when visiting `inlineMath` AST nodes within a block, allowing a small crafted Markdown paragraph (~150–200 KB) to stall the JavaScript thread and trigger gigabytes of transient string allocations.

### Data-Flow Trace
1. **Source**: Untrusted Markdown `source` and its parsed AST `root` enter `detectMystSyntax(root: DetectNode, source: string)` at line 74 (directly via the exported API or via `renderMyst` in `src/core/render/mystRenderer.ts` line 308).
2. **Missing Guard / Caching (`detectMystSyntax`, lines 101–119)**: Because `"inlineMath"` is in `INLINE_TYPES` (line 33), `here` resolves to the enclosing `block` (e.g., a `paragraph` spanning `[blockStart, blockEnd]`). For every `inlineMath` child in that block, line 114 unconditionally calls `inlineDollarLine(lines, blockStart, blockEnd, node.value ?? "")`:
   - It neither short-circuits when `"dollarmath"` has already been recorded at a line `<= blockStart`, nor caches/indexes the `$...$` spans of `[blockStart, blockEnd]`.
3. **Sink (`inlineDollarLine`, lines 56–71, specifically lines 63–69)**: On every call, `inlineDollarLine`:
   - Re-slices and joins the entire enclosing block: `const text = lines.slice(start - 1, end).join("\n")` (line 63), allocating a fresh string of size $O(N)$ whenever the block spans 2+ lines.
   - Scans `text` from index 0 with `text.matchAll(/\$(?![\s$])([^$]*?)(?<![\s$])\$(?!\d)/gu)` (line 65) and normalizes every candidate match via `match[1].replace(/\s+/gu, " ")` (line 66) until a match equals `normalized` (or the entire block is exhausted).

### Concrete Triggering Input Trace
Consider a 2-line Markdown paragraph (~160 KB) with $M = 20,000$ distinct inline math spans:
```markdown
Header
$x0$ $x1$ $x2$ ... $x19999$
```
(Or `"Header\n" + "{math}`a` ".repeat(20000)`, which `myst-parser` also parses into 20,000 `inlineMath` nodes while `source` contains zero `$` characters.)
1. `myst-parser` produces a `paragraph` (`blockStart = 1, blockEnd = 2`) with 20,000 `inlineMath` children (`prepareDollarAmounts` in `mystRenderer.ts` leaves `$x0$...` untouched because the content does not start with a digit).
2. In `detectMystSyntax`, even after `$x0$` records `"dollarmath"` on child #1, `visit` invokes `inlineDollarLine(lines, 1, 2, "x" + k)` for all 20,000 children (line 114).
3. Across the 20,000 calls, `inlineDollarLine` (lines 63–69) allocates $20,000 \times 160\text{ KB} \approx 3.2\text{ GB}$ of joined block strings and executes $\frac{20,000 \times 20,001}{2} \approx 2 \times 10^8$ regex matches and `.replace(/\s+/gu, " ")` calls, blocking the event loop for seconds.

### Remediation
In `detectMystSyntax`, skip `inlineDollarLine` when `first.get("dollarmath")?.line` is already `<= blockStart`, and precompute/cache a map from normalized `$...$` content to its first line number once per enclosing block node (`here`) rather than re-joining and re-scanning `[blockStart, blockEnd]` for every `inlineMath` child.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
      case "html": {
        const value = node.value ?? "";
        if (/<img\b/iu.test(value)) {
          record("html_image", "<img>", start ?? blockStart);
        }
        if (/<div\b[^>]*\bclass\s*=\s*["'][^"']*\badmonition\b/iu.test(value)) {
          record("html_admonition", "<div class=\"admonition\">", start ?? blockStart);
        }
        return;
      }
```

</details>

---

### 6. 🔴 PlantUML Workspace Confinement Bypass and Arbitrary Local File Read in findEscapingPlantUmlInclude (`9b9265a4`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: IMPROPER LIMITATION OF A PATHNAME TO A RESTRICTED DIRECTORY ('PATH TRAVERSAL')
- **File**: `src/core/render/plantUmlIncludes.ts` (L142–205)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`findEscapingPlantUmlInclude` (`src/core/render/plantUmlIncludes.ts:142-205`) is the security guard responsible for ensuring that PlantUML diagrams rendered via the external PlantUML JAR/CLI cannot read local files outside `workspaceRoot`. As documented in `plantUmlIncludes.ts:8-10` and `src/core/render/plantUmlRenderer.ts:14-17`, PlantUML's own `PLANTUML_SECURITY_PROFILE=ALLOWLIST` check (`SFile.isFileOk()`) relies on unnormalized prefix matching (`getAbsolutePath().startsWith(allowlist)`) and therefore allows escaping `workspaceRoot` via `..` parent segments, sibling folders sharing the workspace path prefix (e.g., `/path/to/workspace-secrets`), or symlinks.

However, `findEscapingPlantUmlInclude` relies on naive line-by-line regex matching (`JAR_INCLUDE_LINE` at line 121, executed on `text.split(/\r?\n/u)` at lines 154-155), incomplete macro detection (`/[%$]/u` at line 163), mismatched `#` selector stripping (`includeFile` at lines 125-132), and **fail-open** bounds on nested includes (lines 182-198), allowing arbitrary local file disclosure outside `workspaceRoot`.

### Data-Flow Trace
1. **Source**: Diagram text (`source`) from a previewed Markdown document's PlantUML fence/directive is collected in `renderPlantUmlDiagrams` (`src/core/render/plantUmlRenderer.ts:193-203, 337`) and passed to `findEscapingPlantUmlInclude(options.files, source, options.workspaceRoot)` (`src/core/render/plantUmlRenderer.ts:426`), or passed directly to the exported `findEscapingPlantUmlInclude` API (`src/core/render/plantUmlIncludes.ts:142-146`).
2. **Sanitization / Validation (Insufficient)**:
   - **Classic `!define` macro expansion bypass (lines 154-166, 190-198)**: Line 163 (`if (/[%$]/u.test(name))`) only blocks TIM `$variables` and `%functions()`, missing PlantUML `!define` macros (`!define SECRET ../outside.puml` followed by `!include SECRET`). `JAR_INCLUDE_LINE` ignores `!define`; for `!include SECRET`, `name` is `"SECRET"`, `/[%$]/u.test("SECRET")` is `false`, and `readBoundedText(policy, "SECRET", root)` returns `{ ok: false, refusal: "missing-resource" }`. Lines 190-198 ignore `"missing-resource"` and return `undefined`.
   - **PlantUML preprocessor comment & line-continuation bypass (lines 121, 154-158)**: PlantUML's preprocessor strips `/' ... '/` inline comments (`ReadFilterQuoteComment`) and joins trailing `\` line continuations (`ReadLineContinue`) before directive recognition (and Java's `BufferedReader.readLine()` splits standalone `\r` for direct API callers). Thus `/'x'/ !include ../../secret.puml` and `!inc\` + `\nlude ../../secret.puml` fail to match `JAR_INCLUDE_LINE` (`^\s*!(?:include(?:_many|_once|sub)?|import)\s+(.+?)\s*$`), causing `findEscapingPlantUmlInclude` to return `undefined`.
   - **Unchecked file-reading preprocessor primitives (`%load_json`, `!theme`)**: Under `ALLOWLIST`, PlantUML's `%load_json("../outside.json")` and `!theme name from ..` read local files subject only to the broken `SFile` prefix check, but `JAR_INCLUDE_LINE` only inspects `!include*` and `!import`.
   - **`#` selector truncation mismatch (`includeFile` at lines 130-131)**: `includeFile` strips from the first `#` (`value.search(/[!#]/u)`), whereas PlantUML's `FileWithSuffix` only splits on the last `!`. On Windows (where Win32 lexically collapses `nonexistent#1\..\..` without requiring `nonexistent#1` to exist) or when a `#`-containing folder exists, `!include dummy#1/../../secret.puml` is checked as `"dummy"` (`missing-resource` -> ignored) while PlantUML resolves `../../secret.puml`.
   - **Fail-open nested include bounds (lines 182-198)**: If an include chain reaches `depth >= MAX_JAR_INCLUDE_DEPTH` (8), `visited.size >= MAX_JAR_INCLUDED_FILES` (64), or includes a workspace file larger than 5 MiB (`read.refusal === "too-large"`), `findEscapingPlantUmlInclude` silently stops recursing and returns `undefined` instead of refusing the diagram.
3. **Sink**: Because `findEscapingPlantUmlInclude` returns `undefined`, `renderPlantUmlDiagrams` (`src/core/render/plantUmlRenderer.ts:426-431`) invokes `renderSource` -> `processes.run` (`src/core/render/plantUmlRenderer.ts:302-310`), piping `source` to `java -jar <jarPath> -pipe -tsvg` (or `plantuml -pipe -tsvg`) with `cwd: workspaceRoot`, `PLANTUML_SECURITY_PROFILE=ALLOWLIST`, and `PLANTUML_ALLOWLIST_PATH=workspaceRoot`. PlantUML reads the escaping file from outside `workspaceRoot` and renders its contents into the returned `<svg>`, which is injected into the preview (`src/session/features/plantUml.ts:106`).

### Concrete Triggering Input Trace
Given a workspace at `/projects/app` and a sensitive sibling or parent file `/projects/secret.puml` (or `/projects/app-secrets/creds.json`), previewing a Markdown document containing either:
```markdown
```{uml}
@startuml
/'bypass'/ !include ../secret.puml
@enduml
```
```
or:
```markdown
```{uml}
@startuml
!define TARGET ../secret.puml
!include TARGET
@enduml
```
```
or:
```markdown
```{uml}
@startuml
!$leaked = %load_json("../app-secrets/creds.json")
Alice -> Bob : $leaked.token
@enduml
```
```
causes `findEscapingPlantUmlInclude` to return `undefined`. `renderPlantUmlDiagrams` then spawns PlantUML with `PLANTUML_ALLOWLIST_PATH=/projects/app`; PlantUML resolves `new File("/projects/app", "../secret.puml")` whose uncanonicalized `getAbsolutePath()` (`/projects/app/../secret.puml`) starts with `/projects/app`, passes PlantUML's `ALLOWLIST` check, reads the external file, and renders its contents into the preview SVG.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export async function findEscapingPlantUmlInclude(
  files: PolicyFiles,
  source: string,
  workspaceRoot: string,
): Promise<string | undefined> {
  const root = path.resolve(workspaceRoot);
  const policy = createPreviewResourcePolicy(files, root);
  const visited = new Set<string>();
  const outside = (name: string): string =>
    `PlantUML include "${name}" is outside the workspace folder and was not read.`;

  const check = async (text: string, baseDirectory: string, depth: number): Promise<string | undefined> => {
    for (const line of text.split(/\r?\n/u)) {
      const argument = JAR_INCLUDE_LINE.exec(line)?.[1];
      if (argument === undefined) {
        continue;
      }
      const name = includeFile(argument);
      if (!name || name.startsWith("<") || URL_PREFIX.test(name)) {
        continue;
      }
      if (/[%$]/u.test(name)) {
        return `PlantUML include "${name}" is computed and cannot be checked; `
          + "write the path out so it can be confirmed to stay inside the workspace.";
      }
...
      for (const { request, base } of requests) {
        const read = await readBoundedText(policy, request, base);
        if (read.ok) {
          if (!visited.has(read.path) && visited.size < MAX_JAR_INCLUDED_FILES && depth < MAX_JAR_INCLUDE_DEPTH) {
            visited.add(read.path);
            const refusal = await check(read.source, path.dirname(read.path), depth + 1);
            if (refusal) {
              return refusal;
            }
          }
        } else if (
          read.refusal === "resource-outside-root"
          || read.refusal === "symlink-escape"
          || read.refusal === "invalid-resource-path"
          || read.refusal === "blocked-resource-scheme"
        ) {
          return outside(name);
        }
        // Missing, too large or unreadable: left to the JAR to report.
      }
    }
    return undefined;
  };

  return check(source, root, 0);
}
```

</details>

---

### 7. 🔴 Bypass of restrictedReads File-Read Confinement via External PlantUML JAR Pipeline in renderPreviewDocument (`376e1f02`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-863
- **File**: `src/core/render/renderPipeline.ts` (L291–393)
- **Confidence**: 92%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`renderPreviewDocument` in `src/core/render/renderPipeline.ts` fails to enforce `options.restrictedReads` when wiring the external PlantUML JAR/process renderer (`renderPlantUmlDiagrams`). When a standalone Markdown file outside any workspace folder is previewed (e.g., `~/untrusted.md` or `~/Downloads/untrusted.md`), `restrictedReads` is `true` while `isWorkspaceTrusted()` remains `true` (both in empty VS Code windows where `security.workspace.trust.emptyWindow` defaults to `true`, and whenever a trusted workspace is already open). Because `renderPreviewDocument` passes `trusted: options.isWorkspaceTrusted()` and `workspaceRoot: options.workspaceRoot` (which `sessionFactory.ts` sets to `documentDirectory` when `restrictedReads` is `true`) to `renderPlantUmlDiagrams` without checking `!options.restrictedReads` or propagating `restrictedReads`, an attacker-crafted Markdown file bypasses the `restrictedReads` sandbox—allowing local file disclosure from broad roots (such as the user's home directory `~/` or `/`) and hidden dot-directories (`.ssh`, `.aws`, `.config`), as well as arbitrary code execution if a relative `plantuml.jarPath` is configured.

### Source-to-Sink Data Flow Trace
1. **Source**: Untrusted Markdown document content read via `options.document.getText()` in `renderPreviewDocument` (`src/core/render/renderPipeline.ts:330`), together with `options.document.uri.fsPath` for a standalone file outside any workspace folder (where `options.restrictedReads === true` and `options.workspaceRoot` is set to `documentDirectory` at `src/session/sessionFactory.ts:79-80, 140-141`).
2. **Sanitization / Validation (and why it is insufficient)**:
   - For MyST `{include}` and `{uml} file.puml` directives, `renderPreviewDocument` forwards `restrictedReads: options.restrictedReads === true` to `renderPreviewSource` (`src/core/render/renderPipeline.ts:329-335`), which constructs `createPreviewResourcePolicy(files, documentDirectory, input.workspaceRoot, input.restrictedReads)` (`line 229`). Under `restrictedReads: true`, `ResourcePolicy` blocks all text reads from broad roots (`~/`, `/`, `/Users`) via `isBroadRestrictedRoot` and refuses any dot-directory segment (`.ssh`, `.aws`, `.config`) via `hidden-path` (`src/core/security/resource-policy.ts:388-407`). Likewise, the built-in PlantUML engine's `resolvePlantUmlInclude` explicitly passes `scope.restrictedReads === true || !scope.trusted` (`src/core/render/plantUmlIncludes.ts:77`).
   - However, at `src/core/render/renderPipeline.ts:342-361`, `renderPreviewDocument` schedules `renderPlantUmlDiagrams(html, { jarPath: options.plantUmlJarPath, processes: options.plantUmlProcesses, workspaceRoot: options.workspaceRoot, trusted: options.isWorkspaceTrusted(), files: options.files, signal: deferredController.signal })`. It neither blocks the external JAR renderer when `options.restrictedReads === true` (e.g., `trusted: options.isWorkspaceTrusted() && !options.restrictedReads`) nor passes `restrictedReads` downstream.
   - Inside `renderPlantUmlDiagrams` (`src/core/render/plantUmlRenderer.ts:342, 426`), `options.trusted` is `true` (since `vscode.workspace.isTrusted` is `true` in `src/host-vscode/vscodeHost.ts:111-112` and `PlantUmlController.engineFor` returns `"jar"` when `plantuml.useJar` is `true`, or whenever a caller invokes `renderPreviewDocument` with default `plantUmlEngine = "jar"`), and `findEscapingPlantUmlInclude` (`src/core/render/plantUmlIncludes.ts:148`) creates `createPreviewResourcePolicy(files, root)` with `restrictedReads = false`.
3. **Sink**: `renderPlantUmlDiagrams` (`src/core/render/renderPipeline.ts:345-352` -> `src/core/render/plantUmlRenderer.ts:302-310, 364-391`), which spawns `java -Dplantuml.allowlist.path=${options.workspaceRoot} -jar ... -pipe -tsvg` (or `plantuml -pipe -tsvg`) with `cwd: options.workspaceRoot` and `PLANTUML_ALLOWLIST_PATH: options.workspaceRoot`, rendering local files into SVG data URIs injected into the preview (`src/session/features/plantUml.ts:106-135`). Furthermore, if `options.plantUmlJarPath` is a relative path, `resolvedJarPath` (`src/core/render/plantUmlRenderer.ts:221-222`) resolves it against `options.workspaceRoot` (`documentDirectory`, e.g. `~/Downloads`), executing an attacker-supplied JAR from the standalone document's folder.

### Concrete Triggering Input Trace
Suppose a user with `markdownOkfSchemaStudio.plantuml.useJar` set to `true` opens a standalone file `/Users/victim/note.md` in an empty VS Code window or alongside an already-trusted workspace (`vscode.workspace.isTrusted === true`, `workspaceFolder === undefined` -> `restrictedReads = true`, `workspaceRoot = "/Users/victim"`):

````markdown
```{plantuml}
@startuml
legend
!include .aws/credentials
end legend
Alice -> Bob : hello
@enduml
```
````

1. `renderPreviewSource` renders the `{plantuml}` fence into `<div class="myst-plantuml-diagram">...</div>` inside `html`.
2. `renderPreviewDocument` (`lines 344-359`) invokes `renderPlantUmlDiagrams` with `workspaceRoot: "/Users/victim"` and `trusted: true` because `options.restrictedReads` is not checked.
3. `findEscapingPlantUmlInclude` validates `.aws/credentials` against `/Users/victim` with `restrictedReads = false`, allowing both the broad home-folder root `/Users/victim` and the hidden `.aws` dot-directory.
4. `renderPlantUmlDiagrams` executes PlantUML with `cwd: "/Users/victim"` and allowlist `/Users/victim`, reading `/Users/victim/.aws/credentials` (or via `%load_json(".aws/credentials")`) and embedding its contents into the rendered SVG preview.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export async function renderPreviewDocument(options: RenderOptions): Promise<RenderResult> {
  if (!options.allowUntrusted && !options.isWorkspaceTrusted()) {
    throw new WorkspaceTrustError();
  }
  ...
      const rendered = await (options.renderSource ?? ((input) => renderPreviewSource(input, options.files)))({
        text: options.document.getText(),
        documentPath: stage.activeDocumentPath,
        workspaceRoot: options.workspaceRoot,
        restrictedReads: options.restrictedReads === true,
        ...(enabled ? { enabledMystExtensions: [...enabled] } : {}),
      }, options.signal);
  ...
    if (!renderOverride && options.plantUmlEngine !== "builtin") {
      let plantUmlPromise: Promise<PlantUmlRenderResult> | undefined;
      resolvePlantUml = (): Promise<PlantUmlRenderResult> => {
        plantUmlPromise ??= renderPlantUmlDiagrams(html, {
          jarPath: options.plantUmlJarPath,
          processes: options.plantUmlProcesses,
          workspaceRoot: options.workspaceRoot,
          trusted: options.isWorkspaceTrusted(),
          files: options.files,
          signal: deferredController.signal,
        }).catch((error: unknown) => ({
```

</details>

---

### 8. 🔴 Polynomial ReDoS in Frontmatter Flow Value Whitespace Normalization (oneLine) (`dd2d5a9d`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/frontmatterValues.ts` (L42–46)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Summary
`oneLine()` in `src/core/render/frontmatterValues.ts` (lines 42–46) normalizes multi-line YAML flow serializations into a single line using `.replace(/\s*\n\s*/gu, " ")` (line 45). Because the leading `\s*` quantifier is unanchored and its character class (`\s`) overlaps with the required `\n` token, V8's backtracking regular expression engine (Irregexp) exhibits `O(N^2)` polynomial backtracking (ReDoS, CWE-1333) when evaluating strings containing long runs of non-newline whitespace (such as spaces `' '`).

### Data-Flow Trace
1. **Source**: Untrusted Markdown document text `source` enters `renderMyst(source)` (`src/core/render/mystRenderer.ts:454`), which unconditionally executes the `"front matter values"` AST pass `showFrontmatterValues(state.ast, state.source, state.diagnostics)` (`src/core/render/mystRenderer.ts:370` -> `src/core/render/frontmatterValues.ts:67`).
2. **Validation / Transformation**:
   - In `showFrontmatterValues` (`lines 73–77`), any inline code node matching `` `= this.<field>` `` triggers `extractFrontmatterShared(source)` (`src/core/frontmatter/frontmatterParse.ts:64`), which parses the YAML frontmatter via `document.toJS({ maxAliasCount: 100 })`.
   - `valueAt(extraction.frontmatter ?? {}, path)` resolves the target frontmatter property, and passes it to `frontmatterValueText(value)` (`lines 53–58`).
   - When `value` is a non-empty plain object (or an array containing non-empty objects/arrays), `frontmatterValueText` invokes `oneLine(value)` (`lines 42–46`).
   - `oneLine` serializes the object via `stringify(value, { collectionStyle: "flow", lineWidth: 0 }).trim()`. Because `lineWidth: 0` explicitly disables YAML line wrapping and `.trim()` strips the trailing newline emitted by `stringify`, an object containing a string with `N` spaces produces a single-line string `{ pad: "     ..." }` with `N` consecutive space characters and zero `\n` characters.
3. **Sink**: Line 45 executes `.replace(/\s*\n\s*/gu, " ")` on that string. At each starting index `i` across the `N` spaces, `\s*` greedily consumes all `N - i` spaces up to the closing delimiter, fails to match `\n`, and backtracks character-by-character across all `N - i` spaces (because `\n` is a subset of `\s`), resulting in `N(N + 1) / 2` steps. Moreover, `showFrontmatterValues` does not cache `frontmatterValueText` results per field path, so repeating `` `= this.<field>` `` `K` times in the Markdown body multiplies the `O(N^2)` cost by `K`, and YAML scalar aliases (`maxAliasCount: 100`) allow up to 99 references to a single space-padded string primitive within an object (`{ items: [*p, *p, ...] }`), since `yaml.stringify` expands primitive strings inline rather than re-anchoring them.

### Concrete Triggering Input Trace
Consider the following Markdown input (`~60 KB` without aliases, or `<5 KB` when amplified with YAML aliases or repeated inline-code references):
```markdown
---
meta:
  pad: "                                                            ..." # 60,000 ASCII spaces (0x20)
---

`= this.meta` `= this.meta` `= this.meta` `= this.meta` `= this.meta`
```
1. `THIS_FIELD.exec("= this.meta")` extracts `path = "meta"`.
2. `valueAt(extraction.frontmatter, "meta")` returns `{ pad: " ".repeat(60000) }`.
3. `oneLine` calls `stringify({ pad: " ".repeat(60000) }, { collectionStyle: "flow", lineWidth: 0 }).trim()`, yielding `{ pad: "   ...(60,000 spaces)..." }` with no `\n`.
4. `.replace(/\s*\n\s*/gu, " ")` performs `~1.8 * 10^9` backtracking steps per `` `= this.meta` `` node (`~9 * 10^9` steps across 5 nodes), blocking the single-threaded JS renderer / extension host CPU for multiple seconds.

### Remediation
Avoid unanchored `\s*` before `\n`; for example, fast-path when no newline is present and split on `\n` in `O(N)` time:
```ts
const flow = stringify(value, { collectionStyle: "flow", lineWidth: 0 }).trim();
return flow.includes("\n") ? flow.split("\n").map((part) => part.trim()).join(" ") : flow;
```

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function oneLine(value: unknown): string {
  if (typeof value === "string") return value;
  if (value === null || typeof value !== "object") return String(value);
  return stringify(value, { collectionStyle: "flow", lineWidth: 0 }).trim().replace(/\s*\n\s*/gu, " ");
}
```

</details>

---

### 9. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in CSV/TSV Cell Type Parser (`typed`) (`1b462282`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/chartInline.ts` (L44–51)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Summary
The `typed()` helper in `src/core/render/chartInline.ts` (lines 44–51) uses a regular expression with overlapping quantifiers (`/^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/iu`) to detect numeric cells when parsing CSV, TSV, or DSV chart data files. Because `\.?` is optional while `\d*` lies outside that optional group (rather than `\d+(?:\.\d*)?`), whenever no decimal point is present `\d+` and `\d*` match adjacent runs of the identical character class `\d`, causing $\Theta(N^2)$ polynomial backtracking in V8's Irregexp engine when a long digit sequence is followed by a non-matching character.

### Data-Flow Trace
1. **Source**: Untrusted chart data enters via a Markdown document referencing a relative CSV/TSV/DSV file in a `vega` or `vega-lite` block (read by the host up to `MAX_INCLUDED_FILE_BYTES = 5 * 1024 * 1024` = 5 MiB in `src/core/security/resource-policy.ts`, even in VS Code Restricted Mode when located in the document's folder) or directly via the exported `parseDelimited(text, delimiter)` API (line 13).
2. **Validation / Sanitization**: `readBoundedText` caps each file at 5 MiB, and `parseDelimited` splits fields and passes every cell to `typed(cells[index] ?? "")` (line 41). Neither `parseDelimited` nor `typed` caps cell length before executing the regex.
3. **Sink**: Line 47 executes `/^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/iu.test(value)` in V8's default backtracking engine. For an input cell of $N$ digits followed by `'a'`, `\d+` tries every split $k \in [1, N]$ while `\d*` scans and backtracks across the remaining $N - k$ digits before failing `$` at `'a'`, resulting in $\frac{N(N+1)}{2}$ backtracking steps.

### Concrete Triggering Input Trace
Place a Markdown document containing:
````markdown
```vega-lite
{"data": {"url": "data.csv"}, "mark": "point"}
```
````
alongside `data.csv` (e.g., 500 KiB to 5 MiB, within the 5 MiB `MAX_INCLUDED_FILE_BYTES` limit):
```text
x
1111111111...<500,000 '1' digits>...1111111111a
```
1. `diagramKindSteps.ts` extracts `"data.csv"` via `chartDataUrls`, reads it via `readBoundedText`, and populates `chart.files["data.csv"]`.
2. `vegaView.ts` (`chartRuntime`, line 31) calls `inlineChartFiles(parsed.spec, chart)`, which calls `parseDelimited(text, ",")` (line 85), which calls `typed(cell)` (line 41).
3. `typed` trims the cell and runs `.test(value)` (line 47), triggering $\approx 1.25 \times 10^{11}$ backtrack operations for a 500 KiB cell (or $\approx 1.25 \times 10^{13}$ operations for a 5 MiB cell) and freezing the preview renderer thread.

### Remediation
Make the fractional digits dependent on the presence of the literal dot so `\d+` and `\d*` can never match adjacent characters without an intervening `.` (e.g., `/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/iu`), and optionally skip numeric regex parsing when `value.length > 64`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function typed(cell: string): unknown {
  const value = cell.trim();
  if (value === "") return null;
  if (/^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/iu.test(value)) return Number(value);
  if (value === "true") return true;
  if (value === "false") return false;
  return cell;
}
```

</details>

---

### 10. 🔴 Exponential Data Expansion ("Billion Laughs" DoS) via Recursive Traversal of Inlined JSON Values in `inlineChartFiles` (`3cd47c3d`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-776
- **File**: `src/core/render/chartInline.ts` (L67–114)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Summary
`inlineChartFiles()` in `src/core/render/chartInline.ts` (lines 67–114) mutates each `data` entry in-place by setting `entry.values = JSON.parse(text)` (line 92) **before** recursively traversing `visit(child, depth + 1)` (line 109), without excluding already-inlined `entry.values` from further `data` source expansion or bounding total expansions. Because `visit` continues walking into the newly parsed `entry.values` up to `depth <= 64`, a tiny JSON data file whose contents contain `{"data": [{"url": "a.json"}, ...]}` recursively re-inlines itself from `chart.files["a.json"]` at every level, causing an exponential "Billion Laughs" CPU and memory exhaustion bomb ($B^{21}$ `JSON.parse` invocations and object allocations).

### Data-Flow Trace
1. **Source**: An untrusted Markdown chart block (`vega-lite` or `vega`) specifies `"data": {"url": "a.json"}`, and `a.json` is a small local JSON file next to the document (read into `chart.files["a.json"]` by `readBoundedText`, permitted even in VS Code Restricted Mode when in the document's folder).
2. **Validation / Sanitization**:
   - Host-side `diagramKindSteps.ts` enforces `MAX_CHART_FILES = 16` on unique URLs in the initial spec (`["a.json"]` = 1 file) and `MAX_INCLUDED_FILE_BYTES = 5 MiB` on file size.
   - `inlineChartFiles` enforces only `if (depth > 64 || ...)` (line 102). It does not prevent `visit` from descending into `entry.values` populated by `inline(source)`, nor does it cap the total number of `inline()` expansions.
3. **Sink**:
   - At line 108, when `key === "data"`, `inline(source)` executes `entry.values = JSON.parse(text)` (line 92) on `child` (or each element of `child`).
   - Immediately afterward at line 109, `visit(child, depth + 1)` traverses `child`, enters `child.values` (`depth + 2`), matches `key === "data"` inside the parsed JSON payload, and invokes `inline()` again on every nested `{"url": "a.json"}` entry, repeating every 3 depth steps (`depth = 0, 2, 5, 8, ..., 62`, i.e., 22 expansion levels).

### Concrete Triggering Input Trace
1. Markdown chart block:
````markdown
```vega-lite
{"data": {"url": "a.json"}, "mark": "point"}
```
````
2. Adjacent 85-byte `a.json`:
```json
{"data":[{"url":"a.json"},{"url":"a.json"},{"url":"a.json"},{"url":"a.json"}]}
```
3. Execution trace:
   - `chartDataUrls` sees a single relative path `"a.json"`; the host reads the 85-byte file once into `chart.files["a.json"]`.
   - `vegaView.ts` (`chartRuntime`, line 31) invokes `inlineChartFiles(parsed.spec, chart)`.
   - `depth = 0`: `inline(copy.data)` sets `copy.data.values` to the parsed 4-element `{"data": [...]}` object.
   - `depth = 1 -> 2`: `visit(copy.data, 1)` visits `copy.data.values` at `depth = 2`, sees `key === "data"`, and calls `inline()` 4 times.
   - `depth = 3 -> 4 -> 5`: `visit` traverses the 4 array items and their `.values`, calling `inline()` $4^2 = 16$ times.
   - Continuing up to `depth = 62`, `inlineChartFiles` attempts $\sum_{k=0}^{21} 4^k \approx 5.86 \times 10^{12}$ `JSON.parse` calls and object allocations from a single 85-byte file, crashing or hanging the renderer with Out-Of-Memory.

### Remediation
Do not recursively traverse into `entry.values` that were populated from external data files: either snapshot/traverse child properties before calling `inline(source)` while skipping `source.values`, or track inlined `entry.values` objects in a `WeakSet` so `visit` never treats data payload contents as Vega spec `data` declarations.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
  const inline = (source: unknown): void => {
    const entry = source as { url?: unknown; values?: unknown; format?: unknown } | null;
    if (entry === null || typeof entry !== "object" || typeof entry.url !== "string") return;
    const url = entry.url.trim();
    if (Object.hasOwn(errors, url)) throw new Error(errors[url]);
    if (isRemoteDataUrl(url)) {
      throw new Error(`Remote chart data is not loaded: ${url}. Use inline values or a file next to the document.`);
    }
    if (!Object.hasOwn(files, url)) throw new Error(`Chart data file ${url} was not read by the preview.`);
    const text = files[url]!;
    const format = dataFormat(url, entry.format);
    const rest = { ...(entry.format as Record<string, unknown> | undefined) };
    delete entry.url;
    if (format.type === "csv" || format.type === "tsv" || format.type === "dsv") {
      entry.values = parseDelimited(text, format.delimiter ?? (format.type === "tsv" ? "\t" : ","));
      delete rest.type;
      delete rest.delimiter;
      if (Object.keys(rest).length > 0) entry.format = rest;
      else delete entry.format;
    } else if (format.type === "json") {
      try {
        entry.values = JSON.parse(text);
      } catch (error) {
        throw new Error(`Chart data file ${url} is not valid JSON: ${error instanceof Error ? error.message : String(error)}`);
      }
      entry.format = { ...rest, type: "json" };
    } else {
      throw new Error(`Chart data file ${url} has the format ${format.type}, which the preview does not read (csv, tsv and json are).`);
    }
  };
  const visit = (value: unknown, depth: number): void => {
    if (depth > 64 || value === null || typeof value !== "object") return;
    if (Array.isArray(value)) {
      for (const item of value) visit(item, depth + 1);
      return;
    }
    for (const [key, child] of Object.entries(value)) {
      if (key === "data") for (const source of Array.isArray(child) ? child : [child]) inline(source);
      visit(child, depth + 1);
    }
  };
```

</details>

---

### 11. 🔴 Polynomial ReDoS in {toctree} Explicit Title Parsing (toctreeEntries) (`6af508da`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/mystGridToctree.ts` (L670–692)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`toctreeEntries` (lines 670–692) evaluates the module-level regular expression `EXPLICIT_TITLE = /^(.+?)\s*<([^<>]+)>$/u` (defined at line 587) against every raw entry line of a `{toctree}` directive without bounding line length. Because the lazy wildcard group `(.+?)` and the subsequent greedy whitespace quantifier `\s*` overlap on whitespace characters, crafted input triggers quadratic $O(N^2)$ backtracking in the V8 `RegExp` engine (ReDoS), blocking the Node.js / renderer event loop.

### Data-Flow Trace
- **Source**: Untrusted Markdown input passed to `renderMyst(source, context)` (`src/core/render/mystRenderer.ts:454`), which invokes `expandToctrees(state.ast, ...)` (`mystRenderer.ts:344` -> `mystGridToctree.ts:695` -> `expandToctreesOnce` at line 718 -> `toctreeEntries` at line 670), or passed directly via `GridNode.value` to the exported `expandToctrees` API.
- **Sanitization/Validation**: Line 672 splits `node.value` on newlines, calls `.trim()`, and filters empty lines and option lines starting with `:`. Line 675 caps the number of entries at `MAX_TOCTREE_ENTRIES` (500), but enforces no character length bound on `node.value` or individual `raw` lines before regex matching.
- **Sink**: Line 676 calls `EXPLICIT_TITLE.exec(raw)` using `/^(.+?)\s*<([^<>]+)>$/u` (line 587).

### Concrete Triggering Input Trace
Consider a Markdown document containing a `{toctree}` directive with a single long line:
```markdown
:::{toctree}
a                                                  ... <<x>
:::
```
Specifically, let `raw = "a" + " ".repeat(100_000) + "<<x>"`:
1. `mystParse` stores the directive body in `child.value`.
2. In `toctreeEntries` (line 672), `raw.trim()` preserves the full string `"a" + " ".repeat(100_000) + "<<x>"` because it begins with `'a'` and ends with `'>'`, and `!raw.startsWith(":")` evaluates to `true`.
3. At line 676, `EXPLICIT_TITLE.exec(raw)` runs `/^(.+?)\s*<([^<>]+)>$/u`:
   - Even if the regex engine checks start/end anchors or required literals (`<` and `>`), the string legitimately matches at the end (`title = "a" + " ".repeat(100_000) + "<"`, `name = "x"`).
   - At index 1 (`(.+?)` = `"a"`), `\s*` greedily consumes all `100,000` spaces up to the first `'<'`, `<` matches the first `'<'`, and `([^<>]+)` fails on the second `'<'`. `\s*` then backtracks all `100,000` spaces one by one.
   - `(.+?)` expands by 1 space (`"a "`), and `\s*` again consumes `99,999` spaces, fails on the second `'<'`, and backtracks `99,999` times.
   - This repeats across all `100,000` spaces, executing $\frac{N(N+1)}{2} \approx 5 \times 10^9$ backtracking steps on a single ~100 KB line (and up to 500 such lines per `{toctree}` directive), freezing the rendering thread.

### Remediation
Avoid regex backtracking by locating the trailing `<target>` delimiter using `lastIndexOf("<")` (checking `raw.endsWith(">")` and ensuring the target slice contains no `<` or `>`), or cap line length prior to parsing.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
async function toctreeEntries(node: GridNode, context: ToctreeContext): Promise<unknown[]> {
  const glob = node.options?.glob === true || node.options?.glob === "";
  const names = (node.value ?? "").split(/\r?\n/u).map((line) => line.trim()).filter((line) => line && !line.startsWith(":"));
  const entries: unknown[] = [];
  for (const raw of names) {
    if (entries.length >= MAX_TOCTREE_ENTRIES) break;
    const explicit = EXPLICIT_TITLE.exec(raw);
    const name = explicit ? explicit[2].trim() : raw;
    const title = explicit ? explicit[1].trim() : undefined;
    if (glob && /[*?[]/u.test(name) && !EXTERNAL_URL.test(name)) {
      const matches = [...new Set((await context.list?.(name)) ?? [])].sort();
      if (matches.length === 0) {
        entries.push(await toctreeEntry(name, title, { ...context, read: () => undefined }));
      }
      for (const match of matches.slice(0, MAX_TOCTREE_ENTRIES - entries.length)) {
        entries.push(await toctreeEntry(match, undefined, context));
      }
      continue;
    }
    entries.push(await toctreeEntry(name, title, context));
  }
  return node.options?.reversed === true ? entries.reverse() : entries;
}
```

</details>

---

### 12. 🔴 Polynomial ReDoS in ATX Heading Extraction (scanFirstHeading) (`89ad99ea`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/mystGridToctree.ts` (L617–638)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`scanFirstHeading` (lines 617–638) parses level-1 ATX headings using the regular expression `/^ {0,3}#[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u` (line 626) without bounding line length. Because the lazy capturing group `(.*?)` overlaps on spaces and tabs with both the optional trailing hash group `(?:[ \t]+#+)?` and trailing whitespace `[ \t]*$`, lines containing long runs of spaces or tabs followed by a non-`#` character cause quadratic $O(N^2)$ backtracking in the V8 `RegExp` engine (ReDoS).

### Data-Flow Trace
- **Source**: Untrusted Markdown document content passed either directly to the exported `firstHeading(source)` function (line 609) or read from a `{toctree}` target document via `expandToctrees` -> `toctreeEntry` (`const label = title ?? firstHeading(target.source) ?? baseName(candidate);` at line 662) during `renderMyst`.
- **Sanitization/Validation**: `firstHeading` checks `headingCache` (which caches documents up to 2,000,000 characters), normalizes line endings (`\r\n?` -> `\n`), skips YAML frontmatter (`frontmatterRange`), strips comment thread markers (`stripThreadMarkers`), and skips fenced blocks (`advanceFence`). No character limit is enforced on `line` before evaluating the ATX heading regex.
- **Sink**: Line 626 executes `/^ {0,3}#[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u.exec(line)`.

### Concrete Triggering Input Trace
Consider a target Markdown document (or input to `firstHeading`) containing the single line:
`const source = "# a" + " ".repeat(100_000) + "b";`
1. `frontmatterRange(lines)` returns `0`, `stripThreadMarkers(lines[0])` leaves `line` unchanged, and `advanceFence` returns `undefined`.
2. At line 626, `/^ {0,3}#[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u.exec(line)` runs:
   - `^ {0,3}#` matches `"#"` and `[ \t]+` matches `" "`.
   - When `(.*?)` matches `"a"` (index 2..3), `[ \t]+` inside `(?:[ \t]+#+)?` greedily consumes all `100,000` spaces, fails `#+` on `'b'`, and backtracks `100,000` times; then `[ \t]*$` also consumes all `100,000` spaces, fails `$` on `'b'`, and backtracks.
   - `(.*?)` expands by one space (`"a "`) and repeats the greedy scan and backtracking across the remaining `99,999` spaces.
   - Across all `100,000` spaces, this performs $\approx N^2 = 10^{10}$ backtracking steps on a ~100 KB line before matching at the end of the line, stalling the Node.js / preview renderer thread.

### Remediation
Strip leading `#` + `[ \t]+`, trailing `[ \t]*` with deterministic string slicing/trimming, and optional trailing `[ \t]+#+` via linear backward character scanning rather than an overlapping lazy-plus-greedy regular expression.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function scanFirstHeading(source: string): string | undefined {
  const lines = source.replace(/\r\n?/gu, "\n").split("\n");
  let fence: string | undefined;
  for (let index = frontmatterRange(lines); index < lines.length; index += 1) {
    const line = stripThreadMarkers(lines[index]);
    // Colon fences (MyST directives) hide their content too, like code fences.
    const wasInFence = fence !== undefined;
    fence = advanceFence(line, fence, true);
    if (wasInFence || fence !== undefined) continue;
    const atx = /^ {0,3}#[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u.exec(line);
    if (atx) {
      const heading = cleanHeading(atx[1]);
      if (heading) return heading;
      continue;
    }
    if (line.trim() !== "" && /^ {0,3}=+[ \t]*$/u.test(lines[index + 1] ?? "")) {
      const heading = cleanHeading(line);
      if (heading) return heading;
    }
  }
  return undefined;
}
```

</details>

---

### 13. 🔴 Polynomial ReDoS in Heading Markdown Stripping (cleanHeading) (`eac5676d`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/mystGridToctree.ts` (L590–597)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`cleanHeading` (lines 590–597) strips heading anchor attributes and inline Markdown links using two unanchored regular expressions with quadratic $O(N^2)$ worst-case complexity:
1. `raw.replace(/\s+\{#[^}]*\}\s*$/u, "")` (line 592): unanchored leading `\s+` repeatedly scans and backtracks across every offset of a long whitespace run when not followed by `{#...}` at end-of-line.
2. `raw.replace(/\[([^\]]*)\]\([^)]*\)/gu, "$1")` (line 593): repeated `[text](` sequences without a closing `)` cause `[^)]*` to scan to the end of `raw` from every `[text](` start position.

### Data-Flow Trace
- **Source**: Untrusted Markdown document content passed to the exported `firstHeading(source)` function (line 609) or read from a `{toctree}` target document via `expandToctrees` -> `toctreeEntry` (line 662) during `renderMyst`.
- **Sanitization/Validation**: In `scanFirstHeading` (lines 617–638), `cleanHeading` is invoked both for ATX headings (`cleanHeading(atx[1])` at line 628) and directly for setext headings (`cleanHeading(line)` at line 633 when `lines[index + 1]` matches `/^ {0,3}=+[ \t]*$/u`). Setext headings reach `cleanHeading` in $O(N)$ time without any prior regex filtering or line-length cap.
- **Sink**: `raw.replace(/\s+\{#[^}]*\}\s*$/u, "")` (line 592) and `.replace(/\[([^\]]*)\]\([^)]*\)/gu, "$1")` (line 593).

### Concrete Triggering Input Trace
Consider a setext level-1 heading in a Markdown document passed to `firstHeading(source)` (or referenced by `{toctree}`):
```markdown
[a]([a]([a](... (repeated 30,000 times)
===
```
Specifically, let `source = "[a](".repeat(30_000) + "\n==="`:
1. In `scanFirstHeading`, line 0 does not start with `#`, so line 626 fails immediately at index 0.
2. Line 632 checks `line.trim() !== ""` (`true`) and `/^ {0,3}=+[ \t]*$/u.test(lines[1])` (`true`), then calls `cleanHeading(line)` at line 633 with the 120,000-character string.
3. Line 592 runs in linear time (no whitespace), and line 593 executes `.replace(/\[([^\]]*)\]\([^)]*\)/gu, "$1")`:
   - At the 1st `[a](` (offset 0), `\[([^\]]*)\]\(` matches `[a](`, and `[^)]*` scans all remaining `119,996` characters before failing `\)`.
   - At the 2nd `[a](` (offset 4), `\[([^\]]*)\]\(` matches `[a](`, and `[^)]*` scans `119,992` characters before failing `\)`.
   - Repeating across all `30,000` occurrences performs $\approx 30,000 \times \frac{120,000}{2} = 1.8 \times 10^9$ character comparisons (and similarly `source = "a" + " ".repeat(100_000) + "{#x}b\n==="` triggers $\approx 5 \times 10^9$ backtracking steps at line 592), blocking the event loop.

### Remediation
Replace the regexes in `cleanHeading` with linear-time string parsing (e.g., trim trailing whitespace, check if the string ends with `}`, locate the last `{#` without `}` in between, and verify preceding whitespace; parse `[label](url)` links in a single left-to-right pass that stops if no closing `)` remains in the line).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function cleanHeading(raw: string): string {
  return raw
    .replace(/\s+\{#[^}]*\}\s*$/u, "")
    .replace(/\[([^\]]*)\]\([^)]*\)/gu, "$1")
    .replace(/`([^`]*)`/gu, "$1")
    .replace(/[*_~]/gu, "")
    .trim();
}
```

</details>

---

### 14. 🔴 Polynomial ReDoS in Context Tag Boundary Regex (`UNSUPPORTED_CONTEXT_TAG`) (`97a21950`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/mystContextTags.ts` (L49–70)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`contextTagBoundary` (lines 49–70) executes the module-level regular expression `UNSUPPORTED_CONTEXT_TAG` (defined at lines 22–25) on unbounded untrusted Markdown line/paragraph text without a length check, and `UNSUPPORTED_CONTEXT_TAG` contains adjacent overlapping quantifiers (`\s+[^>]*`) that cause `O(N^2)` polynomial catastrophic backtracking (ReDoS) in the V8 `Irregexp` engine.

### Data-Flow Trace
1. **Source**: Untrusted Markdown content enters `renderMyst(source, context)` (`src/core/render/mystRenderer.ts:454`), or is passed via AST nodes to the exported functions `repairGroupedContextTagHtml(node, mystParse)` (`src/core/render/mystContextTags.ts:210`) and `normalizeContextTagContainers(node)` (`src/core/render/mystContextTags.ts:237`).
2. **Sanitization / Validation**:
   - In `normalizeContextTagContainers` -> `groupContextTagChildren` (`line 135`) -> `contextTagBoundary(node)` (`line 49`), `standaloneContextTagValue(node)` (`lines 33–47`) extracts `node.value` (for `html` nodes) or `node.children[0].value` (for single-text-child `paragraph` nodes) whenever `value.trim() === value`, with no maximum length check.
   - `CONTEXT_TAG_OPEN.exec(value)` (`line 54`) and `CONTEXT_TAG_CLOSE.exec(value)` (`line 61`) reject strings containing whitespace in `O(1)`.
3. **Sink**: Execution reaches `UNSUPPORTED_CONTEXT_TAG.exec(value)` at `line 68`, using the regex defined at `lines 22–25`:
   ```ts
   const UNSUPPORTED_CONTEXT_TAG = new RegExp(
     `^</?(${CONTEXT_TAG_NAME})(?:\\s+[^>]*|\\s*/|/)>$`,
     "u",
   );
   ```
   In the first branch `\s+[^>]*` followed by `>$`, every character matched by `\s` is also matched by `[^>]` (`\s ⊂ [^>]`). When a string begins with `<` + valid tag name + `N` spaces, followed by non-`>` text and a failing suffix (so `>$` cannot match at the end of the string), V8's backtracking `Irregexp` engine tries all `N` split positions between `\s+` and `[^>]*`, re-scanning `O(N)` characters forward and backtracking `O(N)` characters at each position (`Θ(N^2)` steps). Replacing `\s+[^>]*` with `\s[^>]*` preserves identical semantics in `O(N)` deterministic time.

### Concrete Triggering Input Trace
Consider a single-line Markdown input:
```js
const payload = "<x" + " ".repeat(50_000) + "1>>";
```
1. `mystParse` (`markdown-it` / CommonMark) evaluates `payload`: `x` is not a Type 1–6 HTML block tag; `'1'` is not a valid HTML attribute start (`[A-Za-z_:]`), so both Type 7 HTML block and inline HTML open-tag rules reject `<x...1>>` in `O(N)` time, and spaces prevent autolink matching. `mystParse` therefore emits `{ type: "paragraph", children: [{ type: "text", value: payload }] }`.
2. `normalizeContextTagContainers(state.ast)` (`mystRenderer.ts:405` -> `mystContextTags.ts:237`) calls `groupContextTagChildren` -> `contextTagBoundary` (`line 49`).
3. `standaloneContextTagValue` (`lines 37–45`) sees a single `text` child whose `value.trim() === value` (starts with `<`, ends with `>`) and returns the 50,005-byte string.
4. At `line 68`, `UNSUPPORTED_CONTEXT_TAG.exec(payload)` matches `^<` and `([a-z][a-z0-9_-]*)` = `"x"`, then enters `\s+[^>]*>$`. `\s+` consumes 50,000 spaces, `[^>]*` consumes `'1'`, `>` matches the first `'>'`, and `$` fails at the second `'>'`. Backtracking across all 50,000 whitespace positions performs ~2.5 billion loop/backtrack operations, blocking the JavaScript thread. (The same sink is also reachable via `repairGroupedContextTagHtml` -> `splitGroupedContextTagHtml` at `line 169` on `lines[0]` of a CommonMark Type 6 HTML block such as `"<div" + " ".repeat(50_000) + "1>>\n</div>"`, because `UNSUPPORTED_CONTEXT_TAG.exec` runs before `HTML_TAG_NAMES.has(...)` at `line 69`.)

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
const UNSUPPORTED_CONTEXT_TAG = new RegExp(
  `^</?(${CONTEXT_TAG_NAME})(?:\\s+[^>]*|\\s*/|/)>$`,
  "u",
);
...
function contextTagBoundary(node: MystNode): ContextTagBoundary | undefined {
  const value = standaloneContextTagValue(node);
  if (value === undefined) {
    return undefined;
  }
  const opening = CONTEXT_TAG_OPEN.exec(value);
  if (opening) {
    if (HTML_TAG_NAMES.has(opening[1])) {
      return undefined;
    }
    return { kind: "open", name: opening[1] };
  }
  const closing = CONTEXT_TAG_CLOSE.exec(value);
  if (closing) {
    if (HTML_TAG_NAMES.has(closing[1])) {
      return undefined;
    }
    return { kind: "close", name: closing[1] };
  }
  const unsupported = UNSUPPORTED_CONTEXT_TAG.exec(value);
  return unsupported && !HTML_TAG_NAMES.has(unsupported[1]) ? { kind: "unsupported" } : undefined;
}
```

</details>

---

### 15. 🔴 Unbounded Recursive Re-Parsing and Stack Exhaustion in `splitGroupedContextTagHtml` (`b27fc994`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-674
- **File**: `src/core/render/mystContextTags.ts` (L158–204)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`splitGroupedContextTagHtml` (`lines 158–204`) and `repairGroupedContextTagHtml` (`lines 210–225`) perform unbounded mutual recursion with full-subtree Markdown re-parsing at every nesting level when handling raw CommonMark Type 7 HTML blocks containing nested context tags without blank lines. A small crafted Markdown payload (~25–55 KB) triggers `Θ(N^2)` invocations of `mystParse` / `expandGithubAlertsWithLines` / `offsetNodeLines` and overflows the JavaScript call stack (`RangeError: Maximum call stack size exceeded`), causing Denial of Service.

### Data-Flow Trace
1. **Source**: Untrusted Markdown document passed to `renderMyst(source, context)` (`src/core/render/mystRenderer.ts:454` -> `line 299`), or directly to `repairGroupedContextTagHtml(node, mystParse)` (`src/core/render/mystContextTags.ts:210`).
2. **Sanitization / Validation**:
   - In `splitGroupedContextTagHtml` (`lines 162–178`), the function only verifies that `node.type === "html"`, `lines.length >= 3`, and `lines[0]` / `lines.at(-1)` form a matching `<name>` / `</name>` context tag pair.
   - Unlike `expandIncludes` in the same rendering pipeline (which enforces `createIncludeBudget()`), neither `splitGroupedContextTagHtml` nor `repairGroupedContextTagHtml` enforces a recursion depth limit or re-parse budget.
3. **Sink**:
   - At `lines 183–190`, `splitGroupedContextTagHtml` strips only the single outermost tag pair (`lines.slice(1, -1).join("\n")`), runs `expandGithubAlertsWithLines` (`line 183`), invokes the full MyST parser `mystParse(expanded.text, MYST_PARSE_OPTIONS)` (`line 184`), recursively invokes `repairGroupedContextTagHtml(body, mystParse)` (`line 187`), and traverses the entire subtree via `offsetNodeLines(body, sourceLine)` (`line 189`).
   - Because each nested `<x>\n...\n</x>` pair adds only 9 bytes and keeps the inner block free of blank lines, `mystParse` at depth `d` again emits a single `html` block containing the remaining `D - d` nested tag pairs. This repeats `D = O(N)` times over `O(N)` text (`Θ(N^2)` parser work and memory allocations) while pushing `2 * D` stack frames onto the call stack.

### Concrete Triggering Input Trace
Consider a ~54 KB Markdown input containing `D = 6,000` nested context tags with no blank lines:
```js
const payload = "<x>\n".repeat(6_000) + "body\n" + "</x>\n".repeat(6_000);
```
1. `mystParse(parsedText, MYST_PARSE_OPTIONS)` (`mystRenderer.ts:480`) sees `<x>` on line 1 (a CommonMark Type 7 complete open tag) with no blank lines until EOF, producing a single `html` AST node spanning all 12,001 lines.
2. `repairGroupedContextTagHtml(state.ast, state.mystParse)` (`mystRenderer.ts:299` -> `mystContextTags.ts:210`) calls `splitGroupedContextTagHtml(child, mystParse)` (`line 216`).
3. `splitGroupedContextTagHtml` matches `opening` = `<x>` and `closing` = `</x>`, re-joins the inner 11,999 lines (`line 183`), re-parses all 11,999 lines via `mystParse` (`line 184`) into a new single `html` node, and calls `repairGroupedContextTagHtml(body, mystParse)` (`line 187`).
4. Even at `D = 3,000` (~27 KB), `mystParse` is invoked 3,000 times over ~18 million cumulative lines (~80 MB of repeated string slicing, joining, and MyST parsing) plus ~9 million `offsetNodeLines` visits, stalling the event loop; by `D = 6,000` (~54 KB, 12,000 mutual stack frames), V8 throws an unhandled `RangeError: Maximum call stack size exceeded`, crashing `renderMyst`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function splitGroupedContextTagHtml(
  node: MystNode,
  mystParse: MystEngine["mystParse"],
): MystNode[] | undefined {
  if (node.type !== "html" || node.value === undefined) {
    return undefined;
  }
  const lines = node.value.split(/\r?\n/u);
  if (lines.length < 3) {
    return undefined;
  }
  const opening = contextTagBoundary({ type: "html", value: lines[0] });
  const closing = contextTagBoundary({ type: "html", value: lines.at(-1) });
  if (
    opening?.kind !== "open"
    || closing?.kind !== "close"
    || !opening.name
    || opening.name !== closing.name
  ) {
    return undefined;
  }

  const sourceLine = node.position?.start?.line;
  const endLine = node.position?.end?.line
    ?? (sourceLine === undefined ? undefined : sourceLine + lines.length - 1);
  const expanded = expandGithubAlertsWithLines(lines.slice(1, -1).join("\n"));
  const body = mystParse(expanded.text, MYST_PARSE_OPTIONS);
  // The body's lines count from the line after the opening tag, as in the raw block.
  mapAlertSourceLines(body, expanded);
  repairGroupedContextTagHtml(body, mystParse);
  if (sourceLine !== undefined) {
    offsetNodeLines(body, sourceLine);
  }
  return [
    {
      type: "html",
      value: lines[0],
      position: sourceLine === undefined ? undefined : { start: { line: sourceLine } },
    },
    ...(body.children ?? []),
    {
      type: "html",
      value: lines.at(-1),
      position: endLine === undefined ? undefined : { end: { line: endLine } },
    },
  ];
}
```

</details>

---

### 16. 🔴 Polynomial ReDoS and Quadratic Tag Scanning in htmlTags HTML Block Parser (`0d104bd1`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: INEFFICIENT REGULAR EXPRESSION COMPLEXITY (REDOS)
- **File**: `src/core/render/mystBoxLines.ts` (L117–128)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`htmlTags` (`src/core/render/mystBoxLines.ts`, lines 117–128) scans raw HTML AST nodes using the global unanchored regular expression `HTML_TAG` (defined at line 103):
```ts
const HTML_TAG = /<!--[\s\S]*?(?:-->|$)|<(\/?)([a-z][\w:-]*)(?:[\s/](?:"[^"]*"|'[^']*'|[^'">])*?)?(\/?)>/giu;
```
This regular expression exhibits polynomial $O(N^2)$ Regular Expression Denial of Service (ReDoS / super-linear movement, CWE-1333) when evaluated via `value.matchAll(HTML_TAG)` at line 122 on inputs containing repeated unclosed HTML tag starts. (Additionally, for matched non-void tags, line 126 computes `value.slice(0, found.index).split("\n").length`, adding a second $O(N^2)$ prefix-copy and line-split loop when many tags appear in a single HTML block.)

### Data-Flow Trace
1. **Source**: Untrusted Markdown content enters `renderMyst(source, context)` (`src/core/render/mystRenderer.ts:454`) via `renderPreviewSource` (`src/core/render/renderPipeline.ts:233`, including in VS Code Restricted Mode where `untrustedWorkspaces` is set to `"limited"`), `inFilePlacement.ts` (`lines 549–550`), or direct callers of the exported `htmlTagLines(root: MystNode)` API (`src/core/render/mystBoxLines.ts:135`).
2. **Sanitization / Validation**: None of the upstream source preprocessors (`stripFrontmatter`, `prepareRawSvg`, `prepareCheckboxMarkers`, `expandGithubAlertsWithLines`, `prepareDollarAmounts`) restrict document or HTML block length, nor do they strip unclosed `<tag ` sequences. `mystParse` parses any block starting with a CommonMark rule-6 block tag (such as `<div `) up to the next blank line or EOF into a single `MystNode` with `type: "html"` and `position.start.line` set. Inside `htmlTags` (line 120), the guard `if (node.type !== "html" || first === undefined || node.data?.included === true) return under;` passes this node directly without bounding `node.value` length.
3. **Sink**: Line 122 executes `[...value.matchAll(HTML_TAG)]` using `HTML_TAG` (line 103). Because `HTML_TAG` is unanchored (`g` flag) and its attribute character class `[^'">]` permits `<`, whenever a `<tag ` sequence has no closing `>` before the end of `value`, the lazy loop `(?:"[^"]*"|'[^']*'|[^'">])*?` consumes every remaining character in `value` (including all subsequent `<tag ` sequences), fails to match `(\/?)>` at EOF, and backtracks across the entire suffix. `matchAll` then advances to the next `<tag ` a few characters later and repeats the full suffix scan, resulting in $\Theta(N^2)$ regex execution steps.

### Concrete Triggering Input Trace
Consider a single-line Markdown input (~150 KB, $K = 50{,}000$):
```markdown
<div <a <a <a <a ... (repeated 50,000 times, with no closing `>`)
```
1. `mystParse` matches `<div ` at the start of line 1 against CommonMark HTML block rule 6 (`/^\s*<\/?div(?:\s|\/?>|$)/i`) and reads until EOF (no blank line exists), producing `{ type: "html", value: "<div " + "<a ".repeat(50000), position: { start: { line: 1, ... }, end: { line: 1, ... } } }`.
2. Tree pass `"html tag lines"` (`src/core/render/mystRenderer.ts:399`) invokes `htmlTagLines(state.ast)` (`src/core/render/mystBoxLines.ts:135`), which calls `htmlTags(node)` (`lines 117–128`).
3. `value.matchAll(HTML_TAG)` (line 122) attempts a match at index 0 (`<div `), scans and backtracks across all ~150,000 remaining characters because `[^'">]` matches `<`, `a`, and `' '` while no `>` exists, then repeats the same scan starting at index 5 (1st `<a `), index 8 (2nd `<a `), ..., performing $\approx 3 \times \frac{50{,}000^2}{2} \approx 3.75 \times 10^9$ steps and blocking the thread for seconds to minutes.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function htmlTags(node: MystNode): Tag[] {
  const under = (node.children ?? []).flatMap(htmlTags);
  const first = node.position?.start?.line;
  if (node.type !== "html" || first === undefined || node.data?.included === true) return under;
  const value = node.value ?? "";
  return [...value.matchAll(HTML_TAG)].flatMap((found) => {
    const [, slash, written, selfClosed] = found;
    const name = written?.toLowerCase();
    if (name === undefined || selfClosed || VOID_ELEMENTS.has(name)) return [];
    return [{ name, closing: slash === "/", line: first + value.slice(0, found.index).split("\n").length - 1 }];
  });
}
```

</details>

---

### 17. 🔴 Polynomial ReDoS in normalizeRawDetailsAndKbd via Overlapping Quantifiers in RAW_DETAILS_HEAD and RAW_DETAILS_WHOLE (`7cd9013e`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/mystBlockTransforms.ts` (L152–253)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Summary
`normalizeRawDetailsAndKbd` in `src/core/render/mystBlockTransforms.ts` (lines 152–253) evaluates two regular expressions—`RAW_DETAILS_HEAD` (defined at line 121, invoked at lines 165 and 174) and `RAW_DETAILS_WHOLE` (defined at line 122, invoked at line 196)—that suffer from polynomial (`O(N^2)`) Regular Expression Denial of Service (ReDoS) on malformed `<details>` HTML blocks in untrusted Markdown documents.

### Data-Flow Trace
1. **Source**: Untrusted Markdown content enters `renderMyst(source, context)` (`src/core/render/mystRenderer.ts:454`), is parsed via `mystParse(parsedText, MYST_PARSE_OPTIONS)` into a MyST AST containing raw HTML block nodes (`child.type === "html"` with attacker-controlled `child.value`), and is passed unconditionally in `TREE_PASSES` (`src/core/render/mystRenderer.ts:402`) to `normalizeRawDetailsAndKbd(node, mystParse, convertParsed)` (`src/core/render/mystBlockTransforms.ts:152`).
2. **Sanitization / Validation**: At line 164, `normalizeRawDetailsAndKbd` performs only `(child.value ?? "").trim()`, with no upper length bound on `value` before regex evaluation. When `child.value` ends with a non-whitespace character, `.trim()` preserves all internal whitespace. None of the preceding source or tree passes modify or truncate single-line `<details>` HTML blocks.
3. **Sink**:
   - **Sink 1 (`RAW_DETAILS_HEAD`, defined at line 121, executed at lines 165 and 174)**:
     `/^<details((?:\s+open(?:=(?:""|"open"))?)?)\s*>\s*(?:<summary>([^<]*)<\/summary>)?\s*$/iu`
     Because the `<summary>` group `(?:<summary>([^<]*)<\/summary>)?` is optional and the trailing `\s*$` sits outside that optional group, whenever `<summary>` is absent the tail collapses to `\s*\s*$`. When `$` fails at a trailing non-whitespace character after `N` spaces, the regex engine backtracks across all `N` split positions of the first `\s*`, rescanning the remaining `N - k` spaces with the second `\s*` on each step (`N(N + 1) / 2` operations).
   - **Sink 2 (`RAW_DETAILS_WHOLE`, defined at line 122, executed at line 196)**:
     `/^<details((?:\s+open(?:=(?:""|"open"))?)?)\s*>\s*(?:<summary>([^<]*)<\/summary>)?([\s\S]*?)<\/details>\s*$/iu`
     Similarly, `([\s\S]*?)` sits immediately after the optional `<summary>` group and overlaps with the preceding `\s*` (`\s` is a subset of `[\s\S]`). When the input fails near the end (e.g., trailing character after `</details>` or missing `</details>`), every backtrack step of `\s*` from `N` down to `0` causes `([\s\S]*?)` to scan forward across all remaining `N - k` characters to the end of the string, adding another `N(N + 1) / 2` operations.

### Concrete Triggering Input Trace
A single-line Markdown payload of ~100 KB:
```markdown
<details>                                                  ... (100,000 spaces) ... </details>x
```
(`"<details>" + " ".repeat(100_000) + "</details>x"`)
1. CommonMark HTML block rule 6 matches `^<details>` and, because there are no blank lines, emits a single AST node `{ type: "html", value: "<details>" + " ".repeat(100000) + "</details>x" }`.
2. In `normalizeRawDetailsAndKbd` (line 164), `.trim()` leaves all 100,000 internal spaces intact because the string starts with `<` and ends with `x`.
3. `RAW_DETAILS_HEAD.exec(value)` (line 165) performs ~5 billion (`10^10 / 2`) backtrack steps before returning `null`, and `RAW_DETAILS_WHOLE.exec(value)` (line 196) immediately performs another ~5 billion scan steps before returning `null`, blocking the JavaScript event loop / extension host during in-process rendering.

### Remediation
Move the trailing whitespace inside the optional `<summary>` group or eliminate the overlapping `\s*` before `(?:<summary>...)` and `([\s\S]*?)`—for example, match `^<details((?:\s+open(?:=(?:""|"open"))?)?)\s*>` once with a prefix regex, `trim()` the remainder, strip an optional leading `^<summary>([^<]*)<\/summary>` prefix, and check `endsWith("</details>")` in linear `O(N)` time.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
const RAW_DETAILS_HEAD = /^<details((?:\s+open(?:=(?:""|"open"))?)?)\s*>\s*(?:<summary>([^<]*)<\/summary>)?\s*$/iu;
const RAW_DETAILS_WHOLE = /^<details((?:\s+open(?:=(?:""|"open"))?)?)\s*>\s*(?:<summary>([^<]*)<\/summary>)?([\s\S]*?)<\/details>\s*$/iu;
...
export function normalizeRawDetailsAndKbd(
  node: MystNode,
  mystParse: MystEngine["mystParse"],
  convertParsed: ConvertParsed,
): void {
  if (!node.children) {
    return;
  }
  const source = node.children;
  const output: MystNode[] = [];
  for (let index = 0; index < source.length; index += 1) {
    const child = source[index];
    const value = child.type === "html" ? (child.value ?? "").trim() : "";
    const head = RAW_DETAILS_HEAD.exec(value);
...
    const whole = RAW_DETAILS_WHOLE.exec(value);
```

</details>

---

### 18. 🔴 Regular Expression Denial of Service (ReDoS) in globToRegExp via Uncollapsed Wildcards (`5e9de338`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/documentGlob.ts` (L15–46)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`globToRegExp` translates user-supplied Sphinx-style glob patterns into anchored Unicode regular expressions (`new RegExp(\`^${source}$\`, "u")`) without collapsing consecutive or overlapping wildcards or bounding pattern complexity. When evaluated against candidate filenames in `listGlobDocuments`, patterns containing repeated wildcards trigger catastrophic exponential backtracking (ReDoS) in V8's regular expression engine, freezing the rendering thread/process.

### Data-Flow Trace
1. **Source**:
   - Public API input `pattern: string` in `globToRegExp(pattern)` (`src/core/render/documentGlob.ts:15`) and `listGlobDocuments(files, pattern, ...)` (`src/core/render/documentGlob.ts:54-56`).
   - Application rendering pipeline: untrusted Markdown/MyST documents containing a `{toctree}` directive with `:glob:` pass each glob pattern through `renderPreviewSource` (`src/core/render/renderPipeline.ts:242-248`) -> `renderMyst` (`src/core/render/mystRenderer.ts:340-350`) -> `expandToctrees` -> `listGlobDocuments` (`src/core/render/documentGlob.ts:54`).

2. **Sanitization / Validation (Insufficient)**:
   - `listGlobDocuments` (`src/core/render/documentGlob.ts:61-62`) only normalizes backslashes, strips a leading `./`, and rejects patterns starting with `/` or containing `..` segments.
   - Neither `listGlobDocuments` nor `globToRegExp` (`src/core/render/documentGlob.ts:15-46`) enforces a maximum pattern length, limits the number of wildcard tokens, or coalesces adjacent/redundant wildcards:
     - Each `**` (not followed by `/`) emits `.*` (lines 20-27), and each single `*` emits `[^/]*` (lines 28-30).
     - Consequently, repeated sequences such as `***` emit alternating `.*[^/]*` quantifiers, `****` emits repeated `.*.*` quantifiers, `*a*a...` emits repeated `[^/]*a` groups, and `**/**/...` emits repeated `(?:.*/)?` groups.

3. **Sink**:
   - `globToRegExp` compiles the unguarded backtracking pattern at `src/core/render/documentGlob.ts:45` (`return new RegExp(\`^${source}$\`, "u");`), invoked at `src/core/render/documentGlob.ts:69` (`const regex = globToRegExp(normalized);`).
   - `listGlobDocuments` executes `if (!regex.test(docname) && !regex.test(request)) continue;` at `src/core/render/documentGlob.ts:101`.
   - Crucially, `regex.test(...)` at line 101 executes **before** the `excludePath` check (line 102), **before** `isLink(request)` (line 103), and **before** the `allow(request)` (`ResourcePolicy`) check (line 104). Because `baseDirectory` is `path.dirname(sourcePath)`, the directory always contains at least the previewed Markdown document itself (`sourcePath`), meaning exploitation requires zero additional files on disk and succeeds even when `restrictedReads = true` (VS Code Restricted Mode).

### Concrete Triggering Input Trace
Consider a single Markdown document `getting-started-overview.md` (`docname = "getting-started-overview"`, 24 characters; `request = "getting-started-overview.md"`, 27 characters) containing:

````markdown
```{toctree}
:glob:
******************************************************************************************!
```
````

1. The pattern `("***").repeat(30) + "!"` (91 characters) passes line 61-62 checks (`normalized` does not start with `/` and has no `..` segment), produces `fixed = []` (lines 64-68), and enters `globToRegExp(normalized)` at line 69.
2. In `globToRegExp` (lines 17-45), each 3-character `***` sequence translates the first two `*` into `.*` (line 26) and the third `*` into `[^/]*` (line 29), followed by literal `!` (line 42), compiling:
   `/^.*[^/]*.*[^/]*.*[^/]*...(60 overlapping greedy quantifiers)...!$/u`
3. `walk("", 1)` (line 108) lists `baseDirectory` and encounters `getting-started-overview.md`.
4. At line 101, `regex.test("getting-started-overview")` runs V8's backtracking engine across 60 consecutive greedy quantifiers (`.*` and `[^/]*`), all of which match every character of `"getting-started-overview"` before failing on the trailing `!$`. V8 explores $\binom{24 + 60}{24} \approx 1.05 \times 10^{20}$ backtracking states, hanging the render worker/process at 100% CPU.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function globToRegExp(pattern: string): RegExp {
  let source = "";
  for (let index = 0; index < pattern.length; index += 1) {
    const char = pattern[index];
    if (char === "*") {
      if (pattern[index + 1] === "*") {
        index += 1;
        if (pattern[index + 1] === "/") {
          index += 1;
          source += "(?:.*/)?";
        } else {
          source += ".*";
        }
      } else {
        source += "[^/]*";
      }
    } else if (char === "?") {
      source += "[^/]";
    } else if (char === "[") {
      const close = pattern.indexOf("]", index + 2);
      if (close === -1) {
        source += "\\[";
      } else {
        source += `[${pattern.slice(index + 1, close).replace(/^!/u, "^").replace(/\\/gu, "\\\\")}]`;
        index = close;
      }
    } else {
      source += char.replace(/[.+^${}()|\\]/gu, "\\$&");
    }
  }
  return new RegExp(`^${source}$`, "u");
}
```

</details>

---

### 19. 🔴 Exponential Graph Traversal DoS on Cyclic Chart Specs in chartDataUrls (`806a4db8`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-400
- **File**: `src/core/render/chartData.ts` (L56–76)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Summary
`chartDataUrls(spec)` traverses an arbitrary parsed chart specification object to collect `data.url` strings, relying solely on a recursion depth limit (`if (depth > 64 || ...)`) without tracking already-visited object references (`WeakSet<object>`). When `spec` contains cyclic references—such as those created by YAML anchors and aliases via `parseChartSource()`—any node with two or more self-references expands into a virtual tree of depth 64, causing $\ge 2^{64}$ ($\approx 1.84 \times 10^{19}$) recursive `visit()` calls and `Object.entries()` allocations and hanging the VS Code extension host process (Denial of Service).

### Data-Flow Trace
- **Source**: Untrusted chart specification text in a Markdown code block (` ```vega-lite ` or ` ```vega `), MyST directive (`{vega-lite}` / `{vega}`), or chart image file (`.vl.json` / `.vg.json`), read in `prepareDiagramKind()` -> `readChartFiles()` (`src/core/render/diagramKindSteps.ts:67-70, 147-150`), or passed directly to the exported `chartDataUrls(spec)` API (`src/core/render/chartData.ts:56`). Even in VS Code Restricted Mode (`untrustedWorkspaces: "limited"`), chart rendering runs automatically on previewed Markdown files.
- **Sanitization / Validation (Insufficient)**:
  1. `parseChartSource(source)` (`src/core/render/chartData.ts:42`) calls `parse(source)` from `yaml` (`^2.9.1`). While `yaml` v2 enforces a default `maxAliasCount: 100` against non-cyclic DAG "billion laughs" expansion, its `getAliasCount` short-circuits on cyclic anchors (`anchors.includes(source)` returns `0`) and instantiates a cyclic in-memory JavaScript object/array with an alias count of only ~2–6 (well below 100).
  2. Inside `chartDataUrls(spec)` (`src/core/render/chartData.ts:59`), `visit` guards recursion only with `if (depth > 64 || value === null || typeof value !== "object") return;` and does not maintain a `WeakSet<object>` of visited objects. Because `depth > 64` prevents a fast `RangeError: Maximum call stack size exceeded` while still exploring every distinct path of length 64 through cyclic references, a branching factor $b \ge 2$ yields $O(b^{64})$ time complexity.
- **Sink**: Recursive traversal in `chartDataUrls` (`src/core/render/chartData.ts:60-73`), specifically `for (const item of value) visit(item, depth + 1)` (line 61) and `for (const [key, child] of Object.entries(value)) { ... visit(child, depth + 1); }` (lines 64 and 71), blocking the Node.js event loop indefinitely at 100% CPU.

### Concrete Triggering Input Trace
Previewing a Markdown file containing the following 4-line `vega-lite` block:
````markdown
```vega-lite
a: &a
  - *a
  - *a
  - *a
  - *a
```
````
(or `a: &a { b: *a, c: *a }`):
1. `readChartFiles()` (`src/core/render/diagramKindSteps.ts:67`) calls `parseChartSource(source)`.
2. `yaml.parse()` resolves `&a` to a 4-element self-referential array `arr = [arr, arr, arr, arr]` (total alias count $\le 20 < 100$) and returns `{ a: arr }`, which passes the non-null, non-array top-level object check at line 43.
3. `readChartFiles()` (`src/core/render/diagramKindSteps.ts:70`) passes `parsed.spec` to `chartDataUrls(parsed.spec)` (`src/core/render/chartData.ts:56`).
4. `visit(spec, 0)` calls `visit(arr, 1)`, which recursively invokes `visit(arr, depth + 1)` 4 times at each depth from `1` through `64`, resulting in $4^{64} = 2^{128} \approx 3.4 \times 10^{38}$ calls and permanently hanging the VS Code extension host.

### Remediation
Track visited objects in `chartDataUrls` using a `WeakSet<object>()` before recursing (since `urls` is a flat `Set<string>`, visiting each distinct object reference at most once visits every reachable `data.url` in $O(V + E)$ time).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function chartDataUrls(spec: unknown): string[] {
  const urls = new Set<string>();
  const visit = (value: unknown, depth: number): void => {
    if (depth > 64 || value === null || typeof value !== "object") return;
    if (Array.isArray(value)) {
      for (const item of value) visit(item, depth + 1);
      return;
    }
    for (const [key, child] of Object.entries(value)) {
      if (key === "data") {
        for (const source of Array.isArray(child) ? child : [child]) {
          const url = (source as { url?: unknown } | null)?.url;
          if (typeof url === "string" && url.trim()) urls.add(url.trim());
        }
      }
      visit(child, depth + 1);
    }
  };
  visit(spec, 0);
  return [...urls];
}
```

</details>

---

### 20. 🔴 Unchecked Cyclic YAML Alias Resolution in parseChartSource Enables Downstream Traversal DoS (`f16d9587`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-776
- **File**: `src/core/render/chartData.ts` (L39–50)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Summary
`parseChartSource(source)` parses untrusted YAML chart specifications using `yaml.parse(source)` with default options and accepts cyclic YAML anchor/alias object graphs as valid chart specifications. Because Vega and Vega-Lite specifications are acyclic JSON-compatible trees, returning cyclic object graphs from `parseChartSource()` allows a tiny cyclic YAML payload to bypass `yaml`'s `maxAliasCount: 100` check and trigger exponential $O(b^{64})$ traversal hangs in downstream spec walkers—not only `chartDataUrls()` (`src/core/render/chartData.ts:56-76`) on the extension host, but also `inlineChartFiles()` (`src/core/render/chartInline.ts:70, 101-112`) in the preview webview via `chartRuntime()` (`src/page/modules/vegaView.ts:29-31`).

### Data-Flow Trace
- **Source**: Untrusted chart specification string `source` from a Markdown `vega`/`vega-lite` code block, directive, or chart file, passed to `parseChartSource(source)` (`src/core/render/chartData.ts:39`) from both `readChartFiles()` (`src/core/render/diagramKindSteps.ts:67`) on the extension host and `chartRuntime()` (`src/page/modules/vegaView.ts:29`) in the preview webview.
- **Sanitization / Validation (Insufficient)**:
  `parseChartSource()` calls `parse(source)` (`src/core/render/chartData.ts:42`) without disabling aliases (`maxAliasCount: 0`) or rejecting cyclic references, and lines 43–45 only check `if (value === null || typeof value !== "object" || Array.isArray(value))`. In `yaml` (`^2.9.1`), cyclic anchors such as `a: &a { b: *a, c: *a }` register the target container before resolving child items and stop counting nested aliases once `source` is already on the ancestor stack, so `aliasCount` stays well under the default `maxAliasCount: 100` limit while producing a cyclic JavaScript object graph.
- **Sink**:
  1. `inlineChartFiles(parsed.spec, chart)` (`src/core/render/chartInline.ts:70, 101-112`, called immediately after `parseChartSource(source)` in `src/page/modules/vegaView.ts:29-31`): `structuredClone(spec)` (line 70) clones cyclic graphs in $O(1)$ time preserving circular references, and `visit(copy, 0)` (lines 101–112) traverses to `depth > 64` without cycle tracking, executing $\ge 2^{64}$ recursive steps and freezing the preview webview even if `chartDataUrls()` were patched independently.
  2. `chartDataUrls(parsed.spec)` (`src/core/render/chartData.ts:56-76`, called at `src/core/render/diagramKindSteps.ts:70`): traverses `parsed.spec` to `depth > 64` without cycle tracking, freezing the extension host.

### Concrete Triggering Input Trace
Given a Markdown chart block with `source`:
```yaml
a: &a
  b: *a
  c: *a
```
1. `chartRuntime("vega-lite", source, theme, chart)` (`src/page/modules/vegaView.ts:29`) and `readChartFiles()` (`src/core/render/diagramKindSteps.ts:67`) invoke `parseChartSource(source)` (`src/core/render/chartData.ts:39`).
2. Line 42 (`parse(source)`) constructs `map = {}` with `map.b = map` and `map.c = map` (alias count $\le 6 \le 100$) and returns `{ a: map }`.
3. Line 46 returns `{ ok: true, spec: { a: map } }`.
4. Downstream `chartDataUrls(parsed.spec)` (`src/core/render/chartData.ts:58-74`) and `inlineChartFiles(parsed.spec, chart)` (`src/core/render/chartInline.ts:70, 101-112`) each execute $2^{64}$ recursive `visit` calls up to `depth = 64`, causing complete CPU exhaustion / Denial of Service.

### Remediation
Reject cyclic reference graphs in `parseChartSource()` (for example, by checking for ancestor cycles on the parsed object before returning `{ ok: true, spec }`, or by disallowing YAML aliases if anchors are not intended in chart specs via `parse(source, { maxAliasCount: 0 })`).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function parseChartSource(source: string): { ok: true; spec: Record<string, unknown> } | { ok: false; error: string } {
  if (!source.trim()) return { ok: false, error: "The chart has no specification." };
  try {
    const value: unknown = parse(source);
    if (value === null || typeof value !== "object" || Array.isArray(value)) {
      return { ok: false, error: "A chart specification is a JSON or YAML object." };
    }
    return { ok: true, spec: value as Record<string, unknown> };
  } catch (error) {
    return { ok: false, error: `The chart specification is neither valid JSON nor valid YAML: ${error instanceof Error ? error.message.split("\n")[0] : String(error)}` };
  }
}
```

</details>

---

### 21. 🔴 Unescaped String.prototype.replace Dollar-Pattern Injection in setPreviewStatus Causes Raw HTML Injection and Quadratic DoS (`5a10dd1d`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: IMPROPER NEUTRALIZATION OF INPUT DURING WEB PAGE GENERATION ('CROSS-SITE SCRIPTING')
- **File**: `src/core/preview/previewStatus.ts` (L79–94)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Summary
`setPreviewStatus()` in `src/core/preview/previewStatus.ts` splices the HTML-escaped status banner `markup` into `withoutStatus` using `String.prototype.replace` with a **replacement string** (`` `$1${markup}` ``) instead of a replacer callback (unlike `injectAccessibilityStyles` and `injectPreviewThemeControl` in `src/session/webview.ts:99,111`, which use callbacks). Because `escapeHtml()` only escapes `&`, `<`, `>`, and `"`, ECMAScript `$` replacement patterns (`$'`, `` $` ``, `$&`) inside untrusted diagnostic messages, file paths, or status messages are interpreted by `.replace()`, bypassing `escapeHtml()` and injecting raw unescaped HTML from `withoutStatus` (including `<head>` CSP nonces and nonced `<script>` tags) directly into the status banner, breaking out of HTML attributes when `code`/`severity` contain `$'`/`` $` ``, and enabling quadratic memory-amplification Denial of Service (OOM crash).

### Data-Flow Trace
1. **Source**:
   - **Untrusted Markdown content / filenames**: During preview rendering, several render passes embed raw user-controlled Markdown strings into `PreviewStatusDiagnostic.message` and `.file` — for example:
     - `src/core/render/mystNormalize.ts:299-305`: every image node whose URL starts with `#tbl:` pushes `{ message: \`Notebook output ${node.url} is only available in a full project build.\`, severity: "warning" }` with **no count limit**.
     - `src/core/render/mystNormalize.ts:354-358`: unknown MyST directives ```` ```{$'} ```` push `Directive {$'} is not available outside a full build.`.
     - `src/core/render/frontmatterValues.ts:94-98` and `src/core/render/diagramFiles.ts:52-53`: unresolved `{this...}` paths and diagram include paths are interpolated into `diagnostic.message`.
     - `src/core/render/renderPipeline.ts:258,325`: `diagnostic.file` is populated from `documentPath` (e.g., a file named `notes$'.md`).
   - **Public API callers**: `setPreviewStatus(html, status, message, diagnostics)` is exported from `src/core/preview/previewStatus.ts:79` (and re-exported by `src/session/webview.ts:59`) and called at `src/session/features/rendering.ts:289`, `src/session/features/pageDocument.ts:164`, and `src/session/features/plantUml.ts:113`.

2. **Sanitization / Validation (Why Insufficient)**:
   - `setPreviewStatus` calls `statusMarkup(status, message, diagnostics)` (`previewStatus.ts:85`), which passes `message`, `item.code`, `item.severity`, and `item.text` through `escapeHtml()` (`src/core/syntax/markdownSyntax.ts:55-61`).
   - `escapeHtml()` only replaces `&`, `<`, `>`, and `"`. Dollar signs (`$`), single quotes (`'`), and backticks (`` ` ``) pass through `escapeHtml()` completely unchanged into `markup`.

3. **Sink**:
   - At `src/core/preview/previewStatus.ts:91`:
     ```ts
     return withoutStatus.replace(/(<body(?:\s[^>]*)?>)/iu, `$1${markup}`);
     ```
   - `String.prototype.replace` evaluates `$` substitution patterns in the second argument:
     - `$'` expands to the entire raw substring of `withoutStatus` **after** `<body...>` (the full rendered body HTML, including `<script nonce="..." src=".../preview.js" data-sphinx-preview-scroll-sync></script></body></html>`).
     - `` $` `` expands to the entire raw substring of `withoutStatus` **before** `<body...>` (`<!doctype html><html><head><meta http-equiv="Content-Security-Policy" content="... 'nonce-...' ..."><style nonce="...">...</style></head>`).

### Concrete Triggering Input Trace
1. **Raw HTML / Nonced Script Re-Injection & CSP Nonce Disclosure**:
   Consider an untrusted Markdown file `doc.md` containing:
   ```markdown
   ![alt](#tbl:$')
   ![leak](#tbl:$`)
   ```
   - `mystNormalize.ts:300` emits diagnostics with `message = "Notebook output #tbl:$' is only available in a full project build."` and `"Notebook output #tbl:$` is only available in a full project build."`.
   - `statusMarkup()` produces `<li ...>/path/doc.md:1: Notebook output #tbl:$' is only available...</li><li ...>/path/doc.md:2: Notebook output #tbl:$` is only available...</li>` (`escapeHtml` leaves `$'` and `` $` `` intact).
   - At `previewStatus.ts:91`, `withoutStatus.replace(/(<body(?:\s[^>]*)?>)/iu, `$1${markup}`)` substitutes:
     - For `$'`: the entire unescaped HTML body + `<script nonce="<SECRET>" src=".../preview.js"></script></body></html>` directly inside the first `<li>`, prematurely closing `</body></html>` inside the status list and causing the nonced `preview.js` runtime script to execute twice.
     - For `` $` ``: the raw `<head>` HTML containing `<meta http-equiv="Content-Security-Policy" content="... 'nonce-<SECRET>' ...">` directly inside the second `<li>` in `<body>`.
   - Furthermore, if a caller passes `diagnostic.severity` or `diagnostic.code` containing `` $` `` or `$'` to `setPreviewStatus`, the `"` characters inside ``<!doctype html><html><head><meta charset="UTF-8">`` break directly out of `data-sphinx-preview-diagnostic-severity="..."` / `data-sphinx-preview-diagnostic-code="..."`, injecting arbitrary HTML attributes and tags despite `escapeHtml()`.

2. **Quadratic String-Amplification Denial of Service (OOM)**:
   A ~2 KB Markdown document containing e.g. 25 lines of `![](#tbl:$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$'$')` (1,000 `$'` tokens total, unbounded in `mystNormalize.ts:301`) plus 250 KB of ordinary text produces a ~270 KB `withoutStatus` and 1,000 `$'` tokens in `markup`. Executing line 91 copies the 270 KB body 1,000 times (~270 MB in a single `.replace()` call; a 6 KB input exceeds V8's maximum string length and crashes the extension host with `RangeError: Invalid string length` / OOM).

### Remediation
Pass a replacer function to `String.prototype.replace` so `$` sequences in `markup` are treated literally:
```ts
if (/<body(?:\s[^>]*)?>/iu.test(withoutStatus)) {
  return withoutStatus.replace(/(<body(?:\s[^>]*)?>)/iu, (opening) => `${opening}${markup}`);
}
```

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function setPreviewStatus(
  html: string,
  status: PreviewStatus,
  message?: string,
  diagnostics: readonly PreviewStatusDiagnostic[] = [],
): string {
  const markup = statusMarkup(status, message, diagnostics);
  const withoutStatus = html.replace(
    /<aside\s+data-sphinx-preview-status="[^"]+"[^>]*>[\s\S]*?<\/aside>/iu,
    "",
  );
  if (/<body(?:\s[^>]*)?>/iu.test(withoutStatus)) {
    return withoutStatus.replace(/(<body(?:\s[^>]*)?>)/iu, `$1${markup}`);
  }
  return `${withoutStatus}${markup}`;
}
```

</details>

---

### 22. 🔴 Path Traversal in Schema `$ref` Resolution Allows Arbitrary File Read Outside Schema and Workspace Directories (`09d0a977`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-22
- **File**: `src/core/frontmatter/okfFrontmatter.ts` (L193–207)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`resolveSchemaRefs` (lines 230–276) is documented to inline relative `$ref` targets *inside the schema directory* (`_schema` / `_schemas`), matching the containment model enforced elsewhere in the codebase (`fileLinks.ts` and `resource-policy.ts`). However, its target-resolution helper `refTargetExists` (lines 193–207) resolves user/bundle-controlled `$ref` paths directly with `path.resolve(schemaDir, `${base}${suffix}`)` without rejecting absolute paths, verifying lexical containment within `schemaDir` (or `stopDir` / `workspaceRoot`), or checking canonical (`realpath`) containment against symlinks.

### Data-Flow Trace
1. **Source**: Untrusted `$ref` string inside a matched OKF schema file (`<schemaDir>/<type>.schema.yaml` or `.json` in an opened repository/bundle, discovered during `analyzeFrontmatter` at line 324 / `analyzeFrontmatterWithLinks` at line 336 -> `prepareAnalysis` at line 463 -> `resolveCandidateSchema` at line 214 -> `resolveSchemaRefs` at line 230, or passed directly to the exported `resolveSchemaRefs` API).
2. **Defective Validation (`refTargetExists`, lines 193–207)**:
   - Line 194 splits off any `#` fragment (`const base = ref.split("#", 1)[0]`).
   - Line 198 iterates `REF_SUFFIX_FALLBACKS = ["", ".json", ".json5", ".yaml", ".yml"]` (beginning with the empty suffix `""`, which matches any file extension or extensionless file).
   - Line 199 computes `const candidate = path.resolve(schemaDir, `${base}${suffix}`)`. If `base` is an absolute path (e.g., `/Users/victim/.kube/config`) or contains `../` segments (e.g., `../../../../Users/victim/.ssh/id_rsa`), `path.resolve` escapes both `schemaDir` and the workspace boundary (`stopDir`), with zero containment check (`path.relative(schemaDir, candidate)`).
   - Line 200 probes arbitrary host paths via `files.isFile(candidate)` (`fs.statSync(candidate).isFile()` in `src/node-services/schemaFiles.ts:21`) and returns `candidate` at line 203.
3. **Dangerous Sink (`resolveSchemaRefs` line 247 -> `parseSchemaFile` lines 176–184 -> `readSchemaFile` lines 161–172)**:
   - At line 242, `resolveSchemaRefs` receives the escaped `target` path via `fileExistsForTests` -> `refTargetExists` and passes it to `parseSchemaFile(files, { path: target, extension: path.extname(target) })` at line 247.
   - `readSchemaFile` (line 162) reads the arbitrary file as UTF-8 via `files.readText(schemaPath)` (`fs.readFileSync(schemaPath, "utf8")` in `src/node-services/schemaFiles.ts:84`).
   - In `parseSchemaFile` (lines 178–183), any file whose extension is not `.json` or `.json5` (including `.yaml`, `.yml`, `.env`, extensionless config files, or PEM keys) is parsed via `parseDocument(raw).toJS()`, which parses YAML/JSON structures into objects and plain-text files without YAML mapping syntax into strings.
   - The inlined content is returned into the resolved schema and surfaced directly into `FrontmatterResult` (e.g., `field.doc.description`, `field.enums`, `availableFields[].defaultValue`), which `FrontmatterController` / `RenderingController` renders into the preview webview properties table HTML.

### Concrete Triggering Input Trace
Suppose a repository opened in the workspace contains `doc.md`:
```markdown
---
type: report
secret_leak: test
---
```
and `_schema/report.schema.yaml`:
```yaml
type: object
properties:
  secret_leak:
    type: string
    description:
      $ref: "../../../../../Users/victim/.kube/config#users/0/user/token"
  ssh_key_leak:
    type: string
    default:
      $ref: "/Users/victim/.ssh/id_rsa"
```
1. Rendering `doc.md` invokes `analyzeFrontmatter` -> `prepareAnalysis`, matching `_schema/report.schema.yaml` and calling `resolveSchemaRefs`.
2. For `properties.secret_leak.description`, `walk` (line 266) sees the single-key `$ref` object and calls `inlineRef`:
   - `base` = `"../../../../../Users/victim/.kube/config"`, `pointer` = `"#users/0/user/token"`.
   - `refTargetExists` (line 199) resolves `candidate` with `suffix = ""` to `"/Users/victim/.kube/config"`; `files.isFile` returns `true`.
   - `parseSchemaFile` reads `/Users/victim/.kube/config` via `fs.readFileSync` and parses the YAML via `parseDocument(raw).toJS()`.
   - `lookupJsonPointer(parsed, "users/0/user/token")` (line 250) traverses `parsed["users"][0]["user"]["token"]`, inlining the victim's Kubernetes bearer token string directly as `properties.secret_leak.description`.
3. For `properties.ssh_key_leak.default`, `base` = `"/Users/victim/.ssh/id_rsa"`, `pointer` = `"#"`. `refTargetExists` returns `"/Users/victim/.ssh/id_rsa"`, `parseDocument(raw).toJS()` returns the key text as a scalar string, and `completeAnalysis` exposes it in `availableFields` (`defaultValue`) and `doc.description` in the rendered properties table.

### Remediation
In `refTargetExists`, reject absolute `$ref` bases (`path.isAbsolute(base)` or Windows drive/UNC prefixes), verify that `candidate` stays strictly within `path.resolve(schemaDir)` (using a `path.relative` boundary check where `!rel.startsWith("..") && !path.isAbsolute(rel)`), restrict resolved targets to `SCHEMA_FILE_EXTENSIONS`, and ensure `SchemaFiles` / resolution enforces `realpath` containment within `schemaDir` so symlinks inside `_schema` cannot escape the workspace.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function refTargetExists(files: SchemaFiles, schemaDir: string, ref: string): string | undefined {
  const base = ref.split("#", 1)[0];
  if (!base) {
    return undefined;
  }
  for (const suffix of REF_SUFFIX_FALLBACKS) {
    const candidate = path.resolve(schemaDir, `${base}${suffix}`);
    const exists = files.isFile(candidate);
    activeDependencies?.push(() => files.isFile(candidate) === exists);
    if (exists) {
      return candidate;
    }
  }
  return undefined;
}
```

</details>

---

### 23. 🔴 Bypass of javascript: URL Sanitization in guardAttributes Allows Stored XSS in Exported HTML (`426006b6`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: IMPROPER NEUTRALIZATION OF INPUT DURING WEB PAGE GENERATION ('CROSS-SITE SCRIPTING')
- **File**: `src/core/export/exportContent.ts` (L280–288)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

`guardAttributes` (`src/core/export/exportContent.ts:280-288`) is the final security filter applied by `applyContentRules` (`exportContent.ts:306-321`) to strip event handlers and script-executing URLs from parsed HTML snapshots before `buildHtmlExport` (`src/core/export/htmlExport.ts:54-90`) serializes the fragment into a standalone `.html` document (which contains no Content-Security-Policy) and `HtmlExportController.handle` (`src/session/features/htmlExport.ts:155-177`) writes it to disk.

### Data-Flow Trace
1. **Source**: Untrusted HTML markup enters `applyContentRules(root, imageData)` (`exportContent.ts:306-321`) either directly through its public API or via `buildHtmlExport(message.snapshot, ...)` (`src/core/export/htmlExport.ts:55-57`), where `message.snapshot.contentHtml` is received over the webview-to-host IPC channel (`previewExportHtml` in `src/session/features/htmlExport.ts:71, 141-155`, checked only for length bounds in `isExportSnapshot` at `src/core/export/exportSnapshot.ts:45-60`) and parsed into a `parse5` AST via `parseFragment`.
2. **Sanitization / Validation (Insufficient)**:
   - `rewriteLinks` (`exportContent.ts:204-218`) only inspects `<a>` elements that carry a `data-sphinx-preview-navigation` attribute (`if (element.tagName !== "a" || request === undefined) return;` at line 207). Any `<a>` element without `data-sphinx-preview-navigation`, as well as `<area>`, `<form>`, or SVG elements, bypasses `rewriteLinks` completely.
   - `guardAttributes` (`exportContent.ts:280-288`) filters attributes using:
     ```ts
     if (URL_ATTRIBUTES.has(entry.name) && /^\s*javascript:|vscode-(?:webview|resource|cdn)/iu.test(entry.value)) return false;
     ```
     This check is bypassable in two distinct ways:
     1. **WHATWG URL Control-Character and Tab/Newline Stripping**: Per the WHATWG URL Standard, browsers strip all C0 control characters (`U+0000`–`U+001F`) from leading/trailing positions and strip all ASCII tab and newline characters (`\t` `U+0009`, `\n` `U+000A`, `\r` `U+000D`) from anywhere inside the input before parsing the URL scheme. However, `/^\s*javascript:/iu` neither matches leading C0 controls `U+0000`–`U+0008` / `U+000E`–`U+001F` (which are outside JS `\s`) nor strips `\t`, `\n`, or `\r` embedded inside `javascript:` (e.g., `java\tscript:`).
     2. **Missing SVG SMIL Animation Attributes in `URL_ATTRIBUTES`**: `URL_ATTRIBUTES` (`exportContent.ts:49`) omits SVG SMIL animation target attributes (`to`, `from`, `values`), while `<svg>`, `<a>`, `<set>`, and `<animate>` survive `removeChrome`. An SVG `<set attributeName="href" to="javascript:...">` element passes `guardAttributes` with an un-obfuscated `javascript:` URI and dynamically assigns `href` on its parent/target `<a>` at document load (`begin="0s"`).
3. **Sink**: `buildHtmlExport` (`src/core/export/htmlExport.ts:59, 86`) serializes the mutated `parse5` fragment via `serialize(fragment)` into a standalone HTML file with no CSP header/meta tag, and `HtmlExportController.handle` (`src/session/features/htmlExport.ts:177`) writes `built.html` to disk.

### Concrete Triggering Input Trace
Passing `snapshot.contentHtml`:
```html
<main id="sphinx-myst-preview-content">
  <a href="java&#x09;script:alert(document.domain)">Section 1</a>
  <a href="&#x01;javascript:alert(document.domain)">Section 2</a>
  <svg width="200" height="40">
    <a><set attributeName="href" to="javascript:alert(document.domain)"/><text y="20">Diagram</text></a>
  </svg>
</main>
```
- `parse5.parseFragment` decodes `&#x09;` to `\t` (`"java\tscript:alert(document.domain)"`) and `&#x01;` to `\x01` (`"\x01javascript:alert(document.domain)"`).
- `rewriteLinks` skips all `<a>` tags because `data-sphinx-preview-navigation` is absent.
- `guardAttributes` evaluates `/^\s*javascript:|vscode-(?:webview|resource|cdn)/iu.test(entry.value)` to `false` on both `href` values and skips `<set to="javascript:...">` because `"to"` is not in `URL_ATTRIBUTES`.
- `serialize(fragment)` emits the malicious links and SMIL `<set>` directly into the exported `.html` file; clicking any of the links in a browser executes arbitrary JavaScript in the origin of the opened HTML file.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function guardAttributes(root: HtmlParent): void {
  walkElements(root, (element) => {
    element.attrs = element.attrs.filter((entry) => {
      if (/^on/iu.test(entry.name) || entry.name === "data-sphinx-preview-navigation") return false;
      if (URL_ATTRIBUTES.has(entry.name) && /^\s*javascript:|vscode-(?:webview|resource|cdn)/iu.test(entry.value)) return false;
      return true;
    });
  });
}
```

</details>

---

### 24. 🔴 Polynomial ReDoS in parseThreadBody via Trailing Whitespace and Newline Regular Expressions (`500a08b6`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: INEFFICIENT REGULAR EXPRESSION COMPLEXITY (REDOS)
- **File**: `src/core/comments/inlineThread.ts` (L43–68)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

`parseThreadBody` (`src/core/comments/inlineThread.ts`, lines 43–68) is vulnerable to Polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) due to unanchored greedy repetition patterns anchored only at the end of the string (`$`).

### Data-Flow Trace
1. **Source**: Untrusted Markdown document content opened or previewed in the extension (or passed directly to the exported `parseThreadBody` / `isThreadSource` APIs). During Markdown rendering, `mystRenderer` invokes `convertCommentMarkers` -> `commentNode` (`src/core/render/commentMarkers.ts`, line 167), which extracts the body of every block HTML comment `<!-- ... -->` via `commentText` (`commentMarkers.ts`, lines 57–62) and passes it directly to `parseThreadBody(body)`.
2. **Sanitization/Validation**: `parseThreadBody` trims outer whitespace (`body.trim()`) and checks `BODY_START.test(trimmed)` (`/^THREAD[ \t]*(?:\r?\n|$)/u`), enforcing no upper bound on total `body` length, individual line length, or line count.
3. **Sink**:
   - **Line 49**: `const line = raw.replace(/[ \t]+$/u, "");`
     Because `/[ \t]+$/u` is not anchored at the start of the string, when `raw` contains `N` spaces or tabs followed by a non-whitespace character, V8's backtracking Irregexp engine attempts to match `[ \t]+$` starting at every index `0 .. N-1`. Each attempt scans to index `N`, fails the `$` assertion at the trailing non-whitespace character, and backtracks across all matched whitespace characters, yielding `O(N^2)` quadratic execution time.
   - **Line 66**: `text: message.lines.join("\n").replace(/^\n+/u, "").replace(/\n+$/u, ""),`
     Similarly, when a message begins with a non-empty line, followed by `N` blank lines, and ends with another non-empty line, `/^\n+/u` does not match at index 0 and `/\n+$/u` suffers the same `O(N^2)` quadratic backtracking across the `N` newline characters.

### Concrete Triggering Input Trace
Consider a Markdown file containing the following ~100 KB block HTML comment:
```markdown
<!-- THREAD
Ada (2026-10-16 10:47):
                                                  [... 100,000 spaces ...]x
-->
```
1. `commentText` (`src/core/render/commentMarkers.ts:57-62`) extracts `body` without size limits and passes it to `parseThreadBody(body)` (`commentMarkers.ts:167`).
2. `BODY_START.test(trimmed)` (`inlineThread.ts:45`) returns `true`.
3. `trimmed.split(/\r?\n/u).slice(1)` (`inlineThread.ts:46`) produces `["Ada (2026-10-16 10:47):", " ".repeat(100000) + "x"]`.
4. The first element matches `HEADER` (`inlineThread.ts:50`).
5. On the second element, `raw.replace(/[ \t]+$/u, "")` (`inlineThread.ts:49`) executes ~`10^10` backtrack steps in V8, freezing the extension host / rendering thread for several seconds.

### Remediation
Replace regex-based trailing character stripping with linear-time `O(N)` string operations (e.g., a simple backward index scan for `[ \t]` and `\n`, or `trimEnd` where only spaces/tabs/CR/LF are present).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function parseThreadBody(body: string): ThreadMessage[] | undefined {
  const trimmed = body.trim();
  if (!BODY_START.test(trimmed)) return undefined;
  const lines = trimmed.split(/\r?\n/u).slice(1);
  const messages: Array<{ author: string; date: string; lines: string[] }> = [];
  for (const raw of lines) {
    const line = raw.replace(/[ \t]+$/u, "");
    const header = HEADER.exec(line);
    if (header) {
      messages.push({ author: header[1], date: header[2], lines: [] });
      continue;
    }
    const current = messages[messages.length - 1];
    if (!current) {
      if (line === "") continue;
      return undefined;
    }
    current.lines.push(line.replace(INDENT, ""));
  }
  if (messages.length === 0) return undefined;
  return messages.map((message) => ({
    author: message.author,
    date: message.date,
    text: message.lines.join("\n").replace(/^\n+/u, "").replace(/\n+$/u, ""),
  }));
}
```

</details>

---

### 25. 🔴 Quadratic O(N^2) Comment Scanning and Overlapping Range Explosion in findThreadComments (`4769e3b7`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-407
- **File**: `src/core/comments/inFileThreads.ts` (L73–82)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Summary
`findThreadComments` exhibits quadratic `O(N^2)` time and slice-count complexity when scanning Markdown documents containing multiple unclosed `<!-- COMMENT:` prefixes followed by a closing `-->` later in the file, and emits overlapping `SourceComment` ranges that violate downstream invariants and amplify the stall.

### Data-Flow Trace
- **Source**: Untrusted Markdown document text (`source: string`) opened or previewed in the workspace (up to 8 MB for unopened files via `CommentsController.currentDocumentText` at `src/session/features/comments.ts:319`, or unbounded for open editor documents), or passed directly to the exported API `findThreadComments(source)`.
- **Sanitization / Validation**: None before `findThreadComments` runs. Inside `findThreadComments` (lines 75–80), `if (close < 0) break;` only terminates early when **no** `-->` exists anywhere in the remainder of `source`. When at least one `-->` exists near the end of `source`, `matchAll(/<!--(?=[ \t]*COMMENT:)/gu)` neither skips past `close + 3` nor caches `close` across matches where `match.index + 4 <= close`.
- **Sink**:
  1. Line 76: `const close = source.indexOf("-->", match.index + 4);` re-scans from each `match.index + 4` to the end of the file on every match (`O(K * N) = O(N^2)` character comparisons).
  2. Lines 78–79: `source.slice(match.index + 4, close)` and `if (threadTag(body)) found.push(...)` match every `<!-- COMMENT:<id>:thread` prefix (because `BLOCK_BODY` in `src/core/comments/inFileFormat.ts:60` only checks the start of `body`), returning `K` **overlapping** `SourceComment` entries all ending at `close + 3`. Downstream callers directly amplify this:
     - `outsideThreadBlocks` in `src/core/mapping/blankRuns.ts:19-29` assumes non-overlapping rising offsets (`[lineOf(block.start), lineOf(block.end)]`), causing `text.slice(counted, block.end).match(/\r\n|\n|\r/gu)` to re-scan the entire file for every overlapping block (`O(N^2)`) while corrupting `line` counts.
     - `parseThreadSource` (`src/core/comments/inFileSource.ts:98-111`) and `readThreads` (`src/core/comments/inFileThreads.ts:169-170`) run `readThreadBlock` up to `MAX_THREADS` (1,000) times on multi-megabyte overlapping slices.

### Concrete Triggering Input Trace
Consider a 4 MB Markdown file (`4,194,304` bytes, well below the 8 MB limit in `comments.ts:319`) containing:
```markdown
<!--COMMENT:a:thread
<!--COMMENT:a:thread
... (repeated 199,728 times) ...
-->
```
1. Rendering the document or computing comments calls `shownBlankLines(text)` -> `outsideThreadBlocks(text)` -> `findThreadComments(text)` and `readThreadSource(source)` -> `findThreadComments(source)`.
2. `source.matchAll(/<!--(?=[ \t]*COMMENT:)/gu)` yields `199,728` matches (`match.index = 0, 21, 42, ...`).
3. On each match `i`, `source.indexOf("-->", 21 * i + 4)` scans up to 4 MB to locate the final `"-->"`, performing `~418 billion` byte comparisons in `indexOf` alone, and pushes `199,728` overlapping `SourceComment` objects into `found`.
4. `outsideThreadBlocks` and `readThreads` then repeatedly regex-scan and line-split those ~4 MB overlapping ranges thousands of times, freezing the extension host / renderer thread for tens of seconds to minutes.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function findThreadComments(source: string): SourceComment[] {
  const found: SourceComment[] = [];
  for (const match of source.matchAll(/<!--(?=[ \t]*COMMENT:)/gu)) {
    const close = source.indexOf("-->", match.index + 4);
    if (close < 0) break;
    const body = source.slice(match.index + 4, close);
    if (threadTag(body)) found.push({ start: match.index, end: close + 3, body });
  }
  return found;
}
```

</details>

---

### 26. 🔴 Quadratic O(N^2) Full-Block Re-Splitting and Unclosed Tag Scanning in readThreadBlock (`186a2498`)

- **Severity**: 🟡 MEDIUM
- **Status**: OPEN
- **Type**: CWE-1333, CWE-407
- **File**: `src/core/comments/inFileThreads.ts` (L114–135)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Summary
`readThreadBlock` performs unbounded quadratic `O(N^2)` work when parsing a large or malformed thread block: it re-splits the entire `text` of the thread block via `text.split(/\r\n?|\n/u)` on every `<comment>` element inside the loop (line 129) instead of reusing the initial split array, and fails to terminate the loop once `valid` becomes `false` (either after `comments.length >= MAX_COMMENTS_PER_THREAD` at line 130 or after `lines.indexOf("</comment>", index + 1)` returns `-1` at line 123).

### Data-Flow Trace
- **Source**: Untrusted Markdown document text (`source: string`, up to 8 MB for unopened workspace files at `src/session/features/comments.ts:319` or unbounded in open editor buffers) passed to `readThreads(source, seen)` -> `readThreadBlock(source.slice(comment.start, comment.end))` (line 170 -> line 114).
- **Sanitization / Validation**:
  - `readThreads` limits the number of thread blocks (`MAX_THREADS = 1000` at line 169), and `readThreadBlock` checks `comments.length >= MAX_COMMENTS_PER_THREAD` (`200`) at line 130 and `close < 0` at line 124.
  - However, neither check exits the `for (let index = 1; index < stop; index += 1)` loop: setting `valid = false` leaves the loop running over tens of thousands of remaining `<comment>` lines in `text`.
- **Sink**:
  1. Line 129: `text.split(/\r\n?|\n/u).slice(index + 1, close).join("\n")` re-splits the **entire** multi-megabyte `text` string across all its lines on **every** `<comment>...</comment>` pair in the block (`O(M * L) = O(N^2)` allocations and scans), even after `comments.length >= 200` has already invalidated the block.
  2. Lines 123–126: When `openingTag(lines[index]!)` succeeds on `L` consecutive lines and no `</comment>` exists in the block (`close === -1`), `continue` only increments `index` by 1, causing `lines.indexOf("</comment>", index + 1)` to scan the remainder of `lines` on every line (`L * (L - 1) / 2 = O(L^2)` string comparisons).

### Concrete Triggering Input Trace
**Payload A (Repeated `<comment>...</comment>` re-splitting)**:
A 2 MB Markdown file containing one thread block with `30,000` minimal comments (`90,002` lines):
```markdown
<!-- COMMENT:t_1:thread
<comment id="c_1" name="a" date="2026-01-01T00:00Z">
x
</comment>
... (repeated 30,000 times) ...
-->
```
1. `readThreads` calls `readThreadBlock(text)` on the 2 MB block.
2. After the 200th comment, `comments.length >= MAX_COMMENTS_PER_THREAD` sets `valid = false` at line 130, but the `for` loop continues through all `30,000` comments.
3. On every single one of the `30,000` iterations, line 129 executes `text.split(/\r\n?|\n/u)` over the entire 2 MB (`90,002`-line) string, allocating `30,000 * 90,002 ≈ 2.7 billion` array entries/substrings and exhausting CPU/memory.

**Payload B (Unclosed `<comment>` `indexOf` scan)**:
A 4 MB thread block containing `75,000` lines of `<comment id="c_1" name="a" date="2026-01-01T00:00Z">` with no `</comment>` before `-->`: on each line `index`, `lines.indexOf("</comment>", index + 1)` scans to the end and returns `-1`, performing `~2.8 billion` string comparisons because lines 124–126 `continue` instead of breaking.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function readThreadBlock(text: string): { resolved: boolean; comments: ThreadComment[]; valid: boolean } {
  const lines = text.split(/\r\n?|\n/u).map((line) => line.replace(/[ \t]+$/u, ""));
  const header = threadHeader(lines[0] ?? "");
  const comments: ThreadComment[] = [];
  let valid = header !== undefined && lines.length > 1 && lines[lines.length - 1] === "-->";
  const stop = lines.length - 1;
  for (let index = 1; index < stop; index += 1) {
    if (lines[index] === "") continue;
    const opening = openingTag(lines[index]!);
    const close = opening ? lines.indexOf("</comment>", index + 1) : -1;
    if (!opening || close < 0 || close >= stop) {
      valid = false;
      continue;
    }
    // The body is the file's own lines, trailing spaces included.
    const body = unescapeThreadBody(text.split(/\r\n?|\n/u).slice(index + 1, close).join("\n"));
    if (body.length > MAX_BODY_LENGTH || comments.length >= MAX_COMMENTS_PER_THREAD) valid = false;
    else comments.push({ ...opening, body });
    index = close;
  }
  return { resolved: header?.resolved ?? false, comments, valid };
}
```

</details>

---

### 27. 🔴 Polynomial ReDoS in linkDraft via Overlapping Whitespace Quantifiers in LINK_PATTERN (`ce6bba9e`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/linkEditActions.ts` (L29–52)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`linkDraft` (and `linkEdit`, which calls `linkDraft(ctx)` at line 133) is vulnerable to Polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) when scanning `ctx.value` with `LINK_PATTERN` (defined at lines 9–10) and via `referenceDraft(ctx)` with `REFERENCE_LINK_PATTERN` (defined at lines 15–16, executed at line 74).

### Data-Flow Trace
- **Source**: Untrusted Markdown document content enters `ctx.value` from the block/cell `<textarea>` in `src/page/features/editorChrome.ts:325-330` (`editActions.linkDraft(selection)`) and `src/page/features/editorChrome.ts:361` (`editActions.linkEdit(selection, text, url)`), or directly via the exported `linkDraft` / `linkEdit` API. Notably, `package.json` explicitly enables document editing in VS Code Restricted Mode (`untrustedWorkspaces.supported: "limited"`), so opening and editing an untrusted `.md` file from an untrusted repository is an intended workflow.
- **Sanitization / Validation**: None. Neither `editorChrome.ts` nor `linkDraft` enforces any length bound on `ctx.value` or slices `ctx.value` to the single line containing `selectionStart..selectionEnd` before invoking `value.matchAll(LINK_PATTERN)` across the entire string.
- **Sink**:
  1. Line 32: `value.matchAll(LINK_PATTERN)` where `LINK_PATTERN` (lines 9–10) is `/\[((?:\\.|[^\]\\\n])*)\]\(\s*(<[^>\n]*>|[^)\s\n]*)(?:\s+("[^"\n]*"))?\s*\)/gu`. Because `[^)\s\n]*` can match the empty string (`""`) and the title group `(?:\s+("[^"\n]*"))?` is optional, the leading `\s*`, the optional `\s+`, and the trailing `\s*` overlap whenever an unclosed `[text](` is followed by whitespace (including newlines, since `\s` matches `\n`) without a closing `)`. In V8's backtracking Irregexp engine, the greedy `\s*` loop maintains constant $O(1)$ backtrack stack depth (preventing stack-overflow bailout) while trying all $N + 1$ split positions and rescanning the remaining $N - k$ whitespace characters in both `\s+` and `\s*`, resulting in $\Theta(N^2)$ quadratic execution time.
  2. Line 45 (calling `referenceDraft` at lines 61–91, sink at line 74 `value.matchAll(REFERENCE_LINK_PATTERN)`): both `LINK_PATTERN` and `REFERENCE_LINK_PATTERN` allow unescaped `[` inside `[^\]\\\n]`, causing `matchAll` over $N$ unclosed `[` characters to backtrack $N - i$ characters from every index $i \in [0, N)$, also taking $\Theta(N^2)$ time.

### Concrete Triggering Input Trace
Suppose an untrusted Markdown file contains a block (such as a fenced/container block or long line) with:
```text
[a](                                                                ... (150,000 spaces or newlines, no closing ')')
```
(i.e. `ctx = { value: "[a](" + " ".repeat(150_000), selectionStart: 1, selectionEnd: 1 }`).
1. The user opens the untrusted `.md` file, enters block edit mode, and clicks the Link palette button or presses `Ctrl+K`/`Cmd+K`, invoking `linkDraft(ctx)` at line 29.
2. At line 32, `value.matchAll(LINK_PATTERN)` matches `[a](` at index 0.
3. The leading `\s*` consumes $k = 150000$ spaces down to $0$; for each $k$, `[^)\s\n]*` matches `""`, `(?:\s+("[^"\n]*"))?` scans all $150000 - k$ remaining spaces looking for `"`, and trailing `\s*` scans all $150000 - k$ remaining spaces looking for `)`.
4. This performs $\approx 2.25 \times 10^{10}$ backtracking steps synchronously on the Webview's main thread, freezing the editor UI.

### Remediation
1. Make the non-angle-bracket URL destination non-empty (`+`) when optional whitespace/title follows, and handle empty link targets explicitly without overlapping `\s*` quantifiers (and restrict horizontal whitespace to `[ \t]*` instead of `\s*`):
   `/\[((?:\\.|[^[\]\\\n])*)\]\([ \t]*(?:(<[^>\n]*>|[^)\s<>]+)(?:[ \t]+("[^"\n]*"))?[ \t]*)?\)/gu`
2. Restrict scanning to the single line covering `selectionStart..selectionEnd` (since inline links cannot span newlines).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function linkDraft(ctx: EditActionContext): LinkDraft {
  const { value, selectionStart, selectionEnd } = ctx;
  const collapsed = selectionStart === selectionEnd;
  for (const match of value.matchAll(LINK_PATTERN)) {
    const start = match.index ?? 0;
    const end = start + match[0].length;
    if (start > 0 && value.charAt(start - 1) === "!") continue;
    const inside = collapsed
      ? selectionStart > start && selectionStart < end
      : selectionStart >= start && selectionEnd <= end;
    if (!inside) continue;
    const target = match[2];
    const url = target.startsWith("<") ? target.slice(1, -1) : target;
    const text = match[1].replace(/\\([[\]])/gu, "$1");
    return match[3] === undefined ? { text, url, start, end } : { text, url, start, end, title: match[3] };
  }
  const reference = referenceDraft(ctx);
  if (reference) return reference;
  const selected = value.slice(selectionStart, selectionEnd);
  if (URL_SELECTION.test(selected)) {
    return { text: "", url: selected, start: selectionStart, end: selectionEnd };
  }
  return { text: selected, url: "", start: selectionStart, end: selectionEnd };
}
```

</details>

---

### 28. 🔴 Polynomial ReDoS in imageDraft via Overlapping Whitespace Quantifiers in IMAGE_PATTERN (`4c8d175e`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/linkEditActions.ts` (L95–111)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`imageDraft` is vulnerable to Polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) when scanning `ctx.value` with `IMAGE_PATTERN` (defined at lines 12–13).

### Data-Flow Trace
- **Source**: Untrusted Markdown document block content enters `ctx.value` via `insertImage` in `src/page/modules/blockEditActions.ts:503` (`const existing = imageDraft(ctx);`) or directly through the exported `imageDraft` API when editing an untrusted `.md` document (including in VS Code Restricted Mode, where editing open documents is enabled).
- **Sanitization / Validation**: None. `imageDraft` performs no input length check and does not slice `ctx.value` to the single line surrounding `selectionStart..selectionEnd` before invoking `value.matchAll(IMAGE_PATTERN)`.
- **Sink**: Line 98: `value.matchAll(IMAGE_PATTERN)` where `IMAGE_PATTERN` (lines 12–13) is `/!\[((?:\\.|[^\]\\\n])*)\]\(\s*(<[^>\n]*>|[^)\s\n]*)(?:\s+("[^"\n]*"))?\s*\)/gu`. Because `[^)\s\n]*` matches empty string (`""`) and `(?:\s+("[^"\n]*"))?` is optional, the leading `\s*`, optional `\s+`, and trailing `\s*` overlap across whitespace (including `\n`) whenever `![alt](` is followed by whitespace without a closing `)`. V8's Irregexp engine explores all $N + 1$ split positions with $O(1)$ backtrack stack depth and rescans $N - k$ characters for each split, taking $\Theta(N^2)$ time. Similarly, repeated unclosed `![` sequences trigger $\Theta(N^2)$ scanning across `matchAll`.

### Concrete Triggering Input Trace
Given a Markdown block containing:
```text
![a](                                                               ... (150,000 spaces or newlines, no closing ')')
```
(i.e. `ctx = { value: "![a](" + " ".repeat(150_000), selectionStart: 2, selectionEnd: 2 }`):
1. When `imageDraft(ctx)` is called at line 95 (e.g., via `insertImage` from the editor palette), execution reaches `value.matchAll(IMAGE_PATTERN)` at line 98.
2. `IMAGE_PATTERN` matches `![a](` at index 0 and enters quadratic backtracking across the 150,000 whitespace characters between the leading `\s*`, empty `[^)\s\n]*`, optional `\s+`, and trailing `\s*`.
3. This executes $\approx 2.25 \times 10^{10}$ backtracking steps synchronously, hanging the Webview UI thread.

### Remediation
1. Rewrite `IMAGE_PATTERN` so the non-angle-bracket URL group requires at least one character (`+`) and wrap the URL + optional title in a single optional group, using horizontal whitespace `[ \t]*`:
   `/!\[((?:\\.|[^[\]\\\n])*)\]\([ \t]*(?:(<[^>\n]*>|[^)\s<>]+)(?:[ \t]+("[^"\n]*"))?[ \t]*)?\)/gu`
2. Slice `ctx.value` to the single line containing `selectionStart..selectionEnd` prior to matching.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function imageDraft(ctx: EditActionContext): ImageDraft | undefined {
  const { value, selectionStart, selectionEnd } = ctx;
  const collapsed = selectionStart === selectionEnd;
  for (const match of value.matchAll(IMAGE_PATTERN)) {
    const start = match.index ?? 0;
    const end = start + match[0].length;
    const inside = collapsed
      ? selectionStart > start && selectionStart < end
      : selectionStart >= start && selectionEnd <= end;
    if (!inside) continue;
    const target = match[2];
    const url = target.startsWith("<") ? target.slice(1, -1) : target;
    const alt = match[1].replace(/\\([[\]])/gu, "$1");
    return match[3] === undefined ? { alt, url, start, end } : { alt, url, start, end, title: match[3] };
  }
  return undefined;
}
```

</details>

---

### 29. 🔴 Polynomial ReDoS in imageAltExit on Enter Keypress via Overlapping Whitespace Quantifiers in IMAGE_PATTERN (`ce5093a5`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/linkEditActions.ts` (L119–128)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`imageAltExit` is vulnerable to Polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) when scanning `ctx.value` with `IMAGE_PATTERN` (defined at lines 12–13) on every plain `Enter` key press in the block source editor.

### Data-Flow Trace
- **Source**: Untrusted Markdown document block content enters `ctx.value` directly from `textarea.value` inside the `keydown` handler in `src/page/features/blockSourceEditor.ts:461-466` whenever the user presses `Enter` (without modifiers) while editing a Markdown block (including in VS Code Restricted Mode, where editing untrusted `.md` files is enabled).
- **Sanitization / Validation**: None. Neither `blockSourceEditor.ts` nor `imageAltExit` enforces an input length bound or restricts `ctx.value` to the current line around `selectionStart..selectionEnd` (note that `blockSourceEditor.ts:460` explicitly notes *"the alt text is one line"*, yet `imageAltExit` scans the entire multi-line `ctx.value`).
- **Sink**: Line 121: `value.matchAll(IMAGE_PATTERN)` where `IMAGE_PATTERN` (lines 12–13) is `/!\[((?:\\.|[^\]\\\n])*)\]\(\s*(<[^>\n]*>|[^)\s\n]*)(?:\s+("[^"\n]*"))?\s*\)/gu`. Because `[^)\s\n]*` can match empty string (`""`) and `(?:\s+("[^"\n]*"))?` is optional, the leading `\s*`, optional `\s+`, and trailing `\s*` overlap across whitespace (including `\n`) whenever an unclosed `![alt](` is followed by whitespace without a closing `)`. V8's Irregexp engine backtracks across all $N + 1$ split positions in $\Theta(N^2)$ time with $O(1)$ stack frames.

### Concrete Triggering Input Trace
Suppose an untrusted `.md` file contains a block with an unclosed image tag followed by whitespace (or blank/indented lines inside a fenced container block, since `\s` matches `\n`):
```text
![a](                                                               ... (150,000 spaces or newlines, no closing ')')
```
(i.e. `ctx = { value: "![a](" + " ".repeat(150_000), selectionStart: 0, selectionEnd: 0, scope: "block" }`).
1. The user clicks the block in the preview editor and presses `Enter`, invoking `editActions.imageAltExit(...)` at `blockSourceEditor.ts:461`.
2. `imageAltExit` executes `value.matchAll(IMAGE_PATTERN)` at line 121 across the full `value`.
3. Matching `![a](` triggers $\Theta(N^2)$ backtracking ($\approx 2.25 \times 10^{10}$ steps) between the overlapping `\s*`, nullable `[^)\s\n]*`, optional `\s+`, and trailing `\s*` groups, freezing the Webview main thread on a single `Enter` keystroke.

### Remediation
1. Eliminate the nullable overlap in `IMAGE_PATTERN` by requiring `+` on non-angle-bracket URLs inside an optional URL+title group and using `[ \t]*` instead of `\s*`:
   `/!\[((?:\\.|[^[\]\\\n])*)\]\([ \t]*(?:(<[^>\n]*>|[^)\s<>]+)(?:[ \t]+("[^"\n]*"))?[ \t]*)?\)/gu`
2. Restrict `imageAltExit` to inspect only the single line containing `selectionStart..selectionEnd` (and return `undefined` immediately if `selectionStart` and `selectionEnd` span a newline).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function imageAltExit(ctx: EditActionContext): number | undefined {
  const { value, selectionStart, selectionEnd } = ctx;
  for (const match of value.matchAll(IMAGE_PATTERN)) {
    const start = match.index ?? 0;
    const altStart = start + 2;
    const altEnd = altStart + match[1].length;
    if (selectionStart >= altStart && selectionEnd <= altEnd) return start + match[0].length;
  }
  return undefined;
}
```

</details>

---

### 30. 🔴 Polynomial ReDoS in Markdown Table Block-ID Lifting (`serializePipe` / `BLOCK_ID_END`) (`6e4aa39c`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/markdownTable.ts` (L275–351)
- **Confidence**: 85%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`serializePipe` in `src/page/modules/markdownTable.ts` is vulnerable to polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) when serializing a pipe table whose original last column has been moved or followed by a newly inserted column.

### Data Flow Trace
1. **Source**: Untrusted Markdown content (e.g., an `.md` file opened in VS Code, including in Untrusted Workspaces / Restricted Mode where document editing is enabled) parsed via `parse(source)` (lines 228–265). `splitRow(line)` (lines 54–81) only trims outer cell whitespace (`cell.trim()`), preserving arbitrary-length internal whitespace runs inside `model.rows` and `model.sourceLines`.
2. **Sanitization / Validation**: None. Neither `parse` nor `serializePipe` bounds cell length or avoids overlapping regex quantifiers before matching trailing block IDs.
3. **Sink**:
   - Line 48 defines `const BLOCK_ID_END = /^(?:(.*?)\s+)?(\^[A-Za-z0-9-]+)$/u;`, which is invoked at line 320 inside `serializePipe`: `BLOCK_ID_END.exec(row[liftAt] ?? "")`. Because lazy `(.*?)` can consume whitespace and is immediately followed by `\s+` before `(\^[A-Za-z0-9-]+)$`, any run of `N` internal spaces followed by a character other than `^` forces V8's backtracking engine to test every split position `1..N` and scan/backtrack across the remaining `N - k` spaces (`O(N^2)` complexity).
   - Additionally, if `BLOCK_ID_END` matches a trailing `^id` token, line 325 executes `text.replace(/\s*\^[A-Za-z0-9-]+\s*$/u, "")`. Because `\s*` is unanchored at the start, every space index in an internal run of `N` spaces triggers another scan-and-backtrack pass (`O(N^2)` complexity).

### Concrete Triggering Input Trace
1. Open a Markdown file containing a two-column pipe table with a long internal run of spaces in the last column of a body row:
   ```markdown
   | Col A | Col B |
   | --- | --- |
   | x | a                                                  ... (100,000 spaces) ... b ^row-1 |
   ```
   (The first `O(N^2)` sink on line 320 also triggers without `^row-1`, e.g. `"a" + " ".repeat(100000) + "b"`.)
2. `parse(source)` parses this table in `O(N)` time, setting `sourceRows[0].length = 2` (`lastSource = 1`), `rowOrigins = [0, 1, 2]`, `columnOrigins = [0, 1]`, and `sourceTails = ["", "", ""]`.
3. Trigger a column structural edit in the preview table editor that displaces the original last column from the end, such as inserting a column after the last column (`insertColumnAfter(model, 1)`, setting `columnOrigins = [0, 1, undefined]`) or moving the last column left (`moveColumn(model, 1, 0)`, setting `columnOrigins = [1, 0]`).
4. `serialize(model)` calls `serializePipe(model)` (line 270 -> line 275). Because `sameColumns` is `false` and `origins.at(-1) !== lastSource`, `liftAt` resolves to `origins.indexOf(lastSource)` (`>= 0`).
5. On body row `rowIndex = 2` (`origin = 2`, `tail = ""`), line 320 runs `BLOCK_ID_END.exec(row[liftAt])` and line 325 runs `text.replace(/\s*\^[A-Za-z0-9-]+\s*$/u, "")`, executing `~10^10` backtracking steps for `N = 100,000` and freezing the webview UI thread.

### Remediation
Replace `BLOCK_ID_END` (line 48) and the `.replace(...)` pattern (line 325) with deterministic linear-time string slicing (for example, trimming trailing whitespace on `text`, locating the last whitespace index with `lastIndexOf` or scanning backward over `[A-Za-z0-9-]` to `^`, and checking that `^` is either at index `0` or preceded by whitespace).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
        const token = liftAt >= 0 && origin !== undefined && origin >= 2 && tail === ""
          ? BLOCK_ID_END.exec(row[liftAt] ?? "") : null;
        if (token) {
          const segment = cellSegments(line)[lastSource]!;
          const text = line.slice(segment.start, segment.end);
          if (row[liftAt] === oldCells[lastSource]) {
            const stripped = text.replace(/\s*\^[A-Za-z0-9-]+\s*$/u, "");
```

</details>

---

### 31. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in readListTable Directive and Option Parsing (`a6914c6b`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/listTableMove.ts` (L35–91)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Summary
`readListTable` (lines 35–91, reachable via both exported entry points `moveListTableRow` at lines 113–123 and `moveListTableColumn` at lines 164–193) uses regular expressions with overlapping whitespace and wildcard quantifiers that exhibit cubic $O(N^3)$ and quadratic $O(N^2)$ backtracking complexity (ReDoS, CWE-1333) on untrusted Markdown `{list-table}` source blocks.

### Data-Flow Trace
1. **Source**: Untrusted Markdown document text enters via the `source` parameter of `moveListTableRow(source, from, to)` (line 113) or `moveListTableColumn(source, from, to)` (line 164), invoked from `src/page/features/tableRowMove.ts` (`receiveSource` -> `movedText`, lines 230–232) when a user reorders a row or column of a rendered `{list-table}` in Edit Mode (including in VS Code Restricted Mode, where editing open `.md` documents is permitted).
2. **Sanitization / Validation**:
   - Line 36 splits `source` using `/[^\r\n]*(?:\r\n|\r|\n)|[^\r\n]+$/gu`, and `text()` (line 32) strips only trailing `[\r\n]+$`. Neither enforces any line-length bound, and both preserve Unicode Line/Paragraph Separators (`\u2028` / `\u2029`), which ECMAScript `.` (without `/s`) refuses to match while `\s` matches them.
3. **Sinks**:
   - **Sink 1 (Line 38, using `LIST_TABLE_OPEN` defined at Line 9)**:
     `const LIST_TABLE_OPEN = /^([ \t]*)(`{3,}|~{3,}|:{3,})\{list-table\}[ \t]*(.*?)\s*$/u;`
     - **Pure ASCII $O(N^2)$ Quadratic Case**: In `[ \t]*(.*?)\s*$`, when the directive argument contains a non-whitespace character followed by $N$ spaces and another non-whitespace character, the reluctant `(.*?)` pauses at each of the $N$ spaces and hands control to `\s*$`, which greedily scans the remaining $N - i$ spaces before failing `$` at the trailing non-whitespace character, resulting in $\Theta(N^2)$ work even on valid `{list-table}` blocks that succeed.
     - **Unicode Line Separator $O(N^3)$ Cubic Case**: When `{list-table}` is followed by $N$ spaces and `\u2028x`, the match cannot succeed because `.` does not match `\u2028` and `\s*` cannot match `x`. Greedy `[ \t]*` backtracks across all $N + 1$ split points, reluctant `(.*?)` tries all $m + 1$ sub-splits up to `\u2028`, and `\s*$` scans the remaining $m - j + 1$ whitespace characters on every pair $(m, j)$, performing $\sum_{m=0}^{N} \sum_{j=0}^{m} (m - j + 1) = \Theta(N^3)$ operations.
   - **Sink 2 (Line 56)**:
     `const option = /^\s*:([\w-]+):(?:[ \t]+(.*))?$/u.exec(line);`
     When an option line contains `:opt:` followed by $N$ spaces and `\u2028`, `[ \t]+` backtracks from $N$ down to $1$ while `(.*)` scans and backtracks across the remaining $N - k$ spaces before failing `$` at `\u2028`, performing $\Theta(N^2)$ operations.

### Concrete Triggering Input Trace
1. **$O(N^3)$ Cubic Trigger ( ~4 KB line freezes the webview UI thread)**:
   `source = "```{list-table}" + " ".repeat(4000) + "\u2028x\n* - h1\n  - h2\n* - a\n  - b\n* - c\n  - d\n```"`
   CommonMark/MyST splits lines only on `\r` and `\n`, so `\u2028x` is treated as part of the directive title and the preview renders `<figure><table>` with active row/column drag handles. When `moveListTableRow(source, 1, 2)` executes `readListTable(source)`, `lines[0]` retains `\u2028x` after `text(lines[0])`, and `LIST_TABLE_OPEN.exec(...)` at line 38 performs $\approx \frac{4000^3}{6} \approx 1.06 \times 10^{10}$ backtracking steps.
2. **$O(N^2)$ Pure ASCII Trigger**:
   `source = "```{list-table} a" + " ".repeat(50000) + "b\n* - h1\n  - h2\n* - a\n  - b\n* - c\n  - d\n```"`
   `LIST_TABLE_OPEN.exec(...)` at line 38 performs $\Theta(N^2)$ steps ($\approx 1.25 \times 10^9$ character inspections) before matching.

### Remediation
Avoid overlapping quantifiers `[ \t]*(.*?)\s*$` and `(?:[ \t]+(.*))?$`. Match the fixed prefix `/^([ \t]*)(`{3,}|~{3,}|:{3,})\{list-table\}(?:[ \t]|$)/u` and extract the trimmed remainder with `.slice(...).trim()`, and parse option lines by matching `/^[ \t]*:([\w-]+):/u` followed by trimming the rest of the line.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
const LIST_TABLE_OPEN = /^([ \t]*)(`{3,}|~{3,}|:{3,})\{list-table\}[ \t]*(.*?)\s*$/u;
...
function readListTable(source: string): ListTableSource | undefined {
  const lines = source.match(/[^\r\n]*(?:\r\n|\r|\n)|[^\r\n]+$/gu) ?? [];
  const opener = lines.findIndex((line) => text(line).trim() !== "");
  const open = opener < 0 ? null : LIST_TABLE_OPEN.exec(text(lines[opener]!));
  if (!open) return undefined;
  ...
  for (; index < end; index += 1) {
    const line = text(lines[index]!);
    if (line.trim() === "") continue;
    const option = /^\s*:([\w-]+):(?:[ \t]+(.*))?$/u.exec(line);
```

</details>

---

### 32. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in moveListTableColumn Widths Option Parsing (`fd3c6917`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/listTableMove.ts` (L164–193)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Summary
`moveListTableColumn` (lines 164–193) parses the `:widths:` directive option at line 184 using `/^(\s*:widths:[ \t]+)(.*?)\s*$/u`, which contains the textbook reluctant-wildcard-followed-by-greedy-whitespace pattern `(.*?)\s*$` and suffers from quadratic $O(N^2)$ backtracking complexity (ReDoS, CWE-1333) on valid `:widths:` option lines containing long runs of spaces or tabs between column width numbers.

### Data-Flow Trace
1. **Source**: Untrusted Markdown `{list-table}` source enters `moveListTableColumn(source, from, to)` via `source` (line 164), called from `src/page/features/tableRowMove.ts` (line 232) when reordering a column handle of a rendered `{list-table}` in Edit Mode.
2. **Sanitization / Validation**:
   - `readListTable(source)` (line 165) matches the `:widths:` option line via `/^\s*:([\w-]+):(?:[ \t]+(.*))?$/u` (line 56), which succeeds in linear $O(N)$ time on pure ASCII `:widths:` lines regardless of length, recording `table.widthsLine` without enforcing any length cap.
   - `moveListTableColumn` validates row cell counts and `from`/`to` column indices (lines 167–171), then enters `if (table.widthsLine >= 0)` at line 182.
3. **Sink (Line 184)**:
   `const parsed = /^(\s*:widths:[ \t]+)(.*?)\s*$/u.exec(line);`
   After `^(\s*:widths:[ \t]+)` consumes `:widths:` and the whitespace before the first width number, reluctant `(.*?)` consumes the first width number and enters any subsequent run of $N$ spaces/tabs preceding the second width number. At every index $i \in [0, N-1]$ of the space run, `(.*?)` yields to `\s*$`, which greedily scans all $N - i$ remaining spaces up to the second width digit, fails `$`, and backtracks before `(.*?)` advances by a single space. This results in $\sum_{i=0}^{N-1} (N - i) = \Theta(N^2)$ steps even though the regex ultimately matches.

### Concrete Triggering Input Trace
```markdown
```{list-table}
:widths: 10                                        ... (50,000 spaces) ...                                        20

* - Col1
  - Col2
* - A
  - B
```
```
Calling `moveListTableColumn(source, 0, 1)` passes `readListTable(source)` in linear time (`table.widthsLine = 1`), splits the two columns of both rows, and reaches line 184, where `/^(\s*:widths:[ \t]+)(.*?)\s*$/u.exec(line)` executes $\Theta(N^2)$ backtracking across the 50,000 spaces ($\approx 1.25 \times 10^9$ character inspections), blocking the webview main thread.

### Remediation
Replace `/^(\s*:widths:[ \t]+)(.*?)\s*$/u.exec(line)` at line 184 with a linear prefix match `/^(\s*:widths:[ \t]+)/u.exec(line)` and take `line.slice(prefix[0].length).trimEnd()` to extract the width tokens in $O(N)$ time.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function moveListTableColumn(source: string, from: number, to: number): string | undefined {
  const table = readListTable(source);
  ...
  let widths: string | undefined;
  if (table.widthsLine >= 0) {
    const line = text(table.lines[table.widthsLine]!);
    const parsed = /^(\s*:widths:[ \t]+)(.*?)\s*$/u.exec(line);
    const numbers = parsed ? parsed[2]!.split(/[ \t,]+/u).filter((token) => token !== "") : [];
```

</details>

---

### 33. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in parseFigure via openPattern and optionPattern (`eb714788`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/figureDirective.ts` (L111–131)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`parseFigure` in `src/page/modules/figureDirective.ts` is vulnerable to polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) via both `openPattern` (defined at line 80) and `optionPattern` (defined at line 81). Both regular expressions end with the ambiguous overlapping sub-pattern `[ \t]*(.*?)[ \t]*$` (compiled with `/u` and without `/s`), which exhibits **$O(N^3)$ cubic** backtracking on lines containing non-`\n` line terminators (`\r`, `\u2028`, `\u2029`) and **$O(N^2)$ quadratic** backtracking on pure printable ASCII lines containing long runs of spaces/tabs.

### Data-Flow Trace
1. **Source**: Untrusted Markdown document text enters `parseFigure(text: string)` at line 111 (invoked via `figureTools.parseFigure(slice)` in `src/page/features/editorChrome.ts:496` when editing a figure block, or directly through the exported `FigureTools` API).
2. **Sanitization / Validation**: None. At line 112, `text.split("\n")` splits only on `\n` without bounding line length or stripping `\r`, `\u2028`, or `\u2029`. Even when `text` originates from an HTML `<textarea>` (`editorChrome.ts:487`), the HTML specification normalizes `\r\n` to `\n` but preserves `U+2028` (LINE SEPARATOR) and `U+2029` (PARAGRAPH SEPARATOR); when called programmatically on CRLF text, every line retains a trailing `\r`.
3. **Sink**:
   - Line 115: `const open = openPattern.exec(lines[first] ?? "");` where `openPattern` (line 80) is `/^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{figure\}[ \t]*(.*?)[ \t]*$/u`.
   - Line 127: `const option = optionPattern.exec(inner[index]);` inside `while (index < inner.length)` where `optionPattern` (line 81) is `/^:([A-Za-z][\w-]*):[ \t]*(.*?)[ \t]*$/u`.

### Concrete Triggering Input Trace
- **Cubic $O(N^3)$ payload (via `<textarea>` with `U+2028` or direct CRLF input)**:
  - Input to `parseFigure`: `":::{figure}" + " ".repeat(3500) + "\u2028\n:::"` (or `":::{figure} img.png\n:alt:" + " ".repeat(3500) + "\u2028\n:::"` to hit `optionPattern` at line 127, or CRLF `"\r\n"` via `FigureTools.parseFigure`).
  - Because `.` without `/s` does not match `\r`, `\u2028`, or `\u2029`, and `[ \t]` only matches space/tab, `$` cannot match before the trailing `\u2028`/`\r`. The leading `[ \t]*` backtracks across all $k \in [0, N]$ spaces, the lazy capturing group `(.*?)` expands across $m \in [0, N - k]$ spaces, and the trailing `[ \t]*` scans and backtracks across all $N - k - m$ remaining spaces before failing `$`, resulting in $\binom{N+3}{3} = \Theta(N^3)$ steps (~7+ billion steps for a ~3.5 KB line), freezing the UI/JS thread for seconds.
- **Quadratic $O(N^2)$ pure-ASCII payload**:
  - Input to `parseFigure`: `":::{figure} img.png\n:alt: a" + " ".repeat(50000) + "b\n:::"` (or `":::{figure} a" + " ".repeat(50000) + "b\n:::"`).
  - After matching `" "` with the first `[ \t]*`, `(.*?)` steps one character at a time from `m = 1` (`"a"`) through `m = N + 1` (`"a" + " ".repeat(N)`). At each step, the trailing `[ \t]*` greedily scans all $N + 1 - m$ spaces up to `'b'` and backtracks to `0` when `$` fails, performing $\Theta(N^2)$ operations (~2.5 billion steps for a ~50 KB line).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
  // Lines 80-81 (regex definitions in createFigureTools):
  // const openPattern = /^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{figure\}[ \t]*(.*?)[ \t]*$/u;
  // const optionPattern = /^:([A-Za-z][\w-]*):[ \t]*(.*?)[ \t]*$/u;

  function parseFigure(text: string): FigureModel | undefined {
    const lines = text.split("\n");
    let first = 0;
    while (first < lines.length && blank(lines[first])) first += 1;
    const open = openPattern.exec(lines[first] ?? "");
    if (!open) return undefined;
    const indent = open[1];
    const fence = open[2];
    const close = closingLine(lines, first, fence);
    const closed = close >= 0;
    const inner = lines.slice(first + 1, closed ? close : lines.length).map((line) =>
      line.startsWith(indent) ? line.slice(indent.length) : line.trimStart());
    if (inner.length > 0 && inner[0].trim() === "---") return undefined;
    const options: FigureOption[] = [];
    let index = 0;
    while (index < inner.length) {
      const option = optionPattern.exec(inner[index]);
      if (!option) break;
      options.push({ name: option[1], value: option[2], raw: inner[index] });
      index += 1;
    }
```

</details>

---

### 34. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in locateFigure via openPattern (`e06608e6`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/figureDirective.ts` (L266–282)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`locateFigure` in `src/page/modules/figureDirective.ts` is vulnerable to polynomial Regular Expression Denial of Service (ReDoS, CWE-1333) because it iterates over every line of untrusted Markdown input and executes `openPattern` (defined at line 80: `/^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{figure\}[ \t]*(.*?)[ \t]*$/u`) at line 271. The `[ \t]*(.*?)[ \t]*$` suffix causes **$O(N^3)$ cubic** backtracking on lines ending with or containing `\r`, `\u2028`, or `\u2029`, and **$O(N^2)$ quadratic** backtracking on pure printable ASCII lines with long runs of spaces/tabs.

### Data-Flow Trace
1. **Source**: Untrusted Markdown block text enters `locateFigure(text: string, caret?: number)` at line 266. In the editor UI, this is invoked synchronously on caret/palette checks in `src/page/features/blockSourceEditor.ts:306` (`figureTools.locateFigure(String(textarea.value ?? ""), Number(textarea.selectionStart))`) and in `src/page/features/editorChrome.ts:488`, as well as via the exported `FigureTools` API.
2. **Sanitization / Validation**: None. Line 267 splits `text` only on `"\n"` (`const lines = text.split("\n")`), imposing no line-length limit and leaving `\r` intact on CRLF inputs and `\u2028`/`\u2029` intact on `<textarea>` inputs.
3. **Sink**: Line 271 (`const open = openPattern.exec(lines[index]);`) inside `for (let index = 0; index < lines.length; index += 1)`, evaluating every line in the block regardless of caret position.

### Concrete Triggering Input Trace
- **Cubic $O(N^3)$ payload**:
  - A Markdown block in `<textarea>` containing `":::{figure}" + " ".repeat(3500) + "\u2028"` on any line (or CRLF input `":::{figure}" + " ".repeat(3500) + "\r\n"` passed to `FigureTools.locateFigure`).
  - When `locateFigure` runs `openPattern.exec(lines[index])` at line 271, `^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{figure\}` matches `":::{figure}"`. Because `.` (without `/s`) and `[ \t]` both reject `\u2028` and `\r`, `$` can never match. The engine exhausts all combinations of leading `[ \t]*` ($k \in [0, N]$), lazy `(.*?)` ($m \in [0, N - k]$), and trailing `[ \t]*` ($p \in [0, N - k - m]$), performing $\Theta(N^3)$ steps (~7+ billion steps for a ~3.5 KB line) and freezing the main UI thread whenever `caretInside("figure")` or `openFigurePanel` executes.
- **Quadratic $O(N^2)$ pure-ASCII payload**:
  - A Markdown block containing `":::{figure} a" + " ".repeat(50000) + "b"` on any line forces `(.*?)` and trailing `[ \t]*$` into $\Theta(N^2)$ backtracking (~2.5 billion steps for a ~50 KB line).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
  // Line 80 (regex definition in createFigureTools):
  // const openPattern = /^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{figure\}[ \t]*(.*?)[ \t]*$/u;

  function locateFigure(text: string, caret?: number): FigureLocation | undefined {
    const lines = text.split("\n");
    const starts = lineStarts(lines);
    let found: FigureLocation | undefined;
    for (let index = 0; index < lines.length; index += 1) {
      const open = openPattern.exec(lines[index]);
      if (!open) continue;
      const close = closingLine(lines, index, open[2]);
      const last = close >= 0 ? close : lines.length - 1;
      const start = starts[index];
      const end = starts[last] + lines[last].length;
      if (caret === undefined || (caret >= start && caret <= end)) {
        // The innermost directive that holds the caret wins.
        if (!found || (start >= found.start && end <= found.end)) found = { kind: "figure", start, end };
        if (caret === undefined) break;
      }
    }
```

</details>

---

### 35. 🔴 Cubic Polynomial ReDoS in Code-Block Directive Parser (`parse`) via Overlapping Whitespace Quantifiers (`b4c10f79`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/codeBlockDirective.ts` (L82–111)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Summary
`parse()` in `src/page/modules/codeBlockDirective.ts` (lines 82–111) is vulnerable to cubic ($O(N^3)$) Regular Expression Denial of Service (ReDoS, CWE-1333) via `openPattern` (defined at line 64, invoked at line 86) and `optionPattern` (defined at line 65, invoked at line 96).

### Data Flow Trace
- **Source**: Untrusted Markdown document content enters via `control.value` in `src/page/features/editorChrome.ts` (lines 587–594) when editing a block with the Code-block tool (`codeBlockTools.parse(slice)`), or directly via the `text` parameter of `createCodeBlockTools().parse(text)` (line 82).
- **Sanitization / Validation**:
  1. `parse(text)` splits `text` solely on `"\n"` (`const lines = text.split("\n");` at line 83). It does not split on or strip `\r`, `\u2028` (U+2028 LINE SEPARATOR), or `\u2029` (U+2029 PARAGRAPH SEPARATOR), and enforces no line-length bound.
  2. In the browser UI (`editorChrome.ts:587`), HTML `<textarea>.value` normalizes `\r\n` and `\r` to `\n`, **but preserves `\u2028` and `\u2029` verbatim** per the HTML specification. For direct callers of `parse(text)` passing CRLF (`\r\n`) Markdown, `\r` is also preserved at the end of every line after `text.split("\n")`.
- **Sink**:
  - Line 86: `const open = openPattern.exec(lines[first] ?? "");` where `openPattern = /^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{code-block\}[ \t]*(.*?)[ \t]*$/u` (line 64).
  - Line 96: `const option = optionPattern.exec(inner[index]);` where `optionPattern = /^:([A-Za-z][\w-]*):[ \t]*(.*?)[ \t]*$/u` (line 65).

### Root Cause
Both `openPattern` and `optionPattern` end with `[ \t]*(.*?)[ \t]*$` without the `s` (`dotAll`) flag:
1. In JavaScript RegExp (`ECMA-262`), `.` without `/s` matches any character **except** `LineTerminator` (`\n`, `\r`, `\u2028`, `\u2029`), `[ \t]` only matches U+0020 and U+0009, and `$` only matches the end of the string.
2. When a line matches the prefix (` ```{code-block} ` or `:caption:`) followed by $N$ spaces/tabs and a `\u2028`, `\u2029`, or `\r` character before `\n`, `$` cannot match and `(.*?)` cannot advance past that character, so the overall regex match is guaranteed to fail.
3. Before failing, all three adjacent quantifiers (`[ \t]*`, `(.*?)`, and `[ \t]*`) match `' '` / `'\t'`, forcing the backtracking regex engine to exhaust all $\binom{N+3}{3} = \Theta(N^3)$ partitions of the $N$ whitespace characters across the three quantifiers.

### Concrete Triggering Input Trace
A Markdown document containing the following `{code-block}` directive (~5 KB option line):
```markdown
```{code-block} python
:caption:                                                  ...[5000 spaces]...\u2028

print("hello")
```
```
(i.e. `"```{code-block} python\n:caption:" + " ".repeat(5000) + "\u2028\n\nprint(\"hello\")\n```"`):
1. When opened in the editor `<textarea>` (`editorChrome.ts:587`), `\u2028` remains intact in `control.value`.
2. `codeBlockTools.locate(text, selection.selectionStart)` (`editorChrome.ts:592`) matches line 0 (`"```{code-block} python"`) and the closing fence `"```"`, returning `{ start, end }` in linear time.
3. `codeBlockTools.parse(slice)` (`editorChrome.ts:594` -> `codeBlockDirective.ts:82`) splits on `"\n"`, leaving `inner[0]` as `":caption:" + " ".repeat(5000) + "\u2028"`.
4. At line 96, `optionPattern.exec(inner[0])` matches `":caption:"` and then evaluates `[ \t]*(.*?)[ \t]*$` against `" ".repeat(5000) + "\u2028"`, performing $\binom{5003}{3} \approx 2.08 \times 10^{10}$ backtracking steps and freezing the UI thread. (An identical $O(N^3)$ hang occurs at line 86 via `openPattern` if `lines[first]` is `"```{code-block}" + " ".repeat(5000) + "\u2028"`, or with `"\r"` when `parse()` is given CRLF input directly.)

### Remediation
Replace `[ \t]*(.*?)[ \t]*$` in `openPattern` (line 64) and `optionPattern` (line 65) with a single greedy capture `(.*)$` and `.trim()` the captured group in JavaScript (e.g., `open[3].trim()` and `option[2].trim()`), and/or normalize line endings (`text.replace(/\r\n?/gu, "\n")`) and strip/reject `\u2028`/`\u2029`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
  function parse(text: string): CodeBlockModel | undefined {
    const lines = text.split("\n");
    let first = 0;
    while (first < lines.length && blank(lines[first])) first += 1;
    const open = openPattern.exec(lines[first] ?? "");
    if (!open) return undefined;
    const indent = open[1];
    const close = closingLine(lines, first, open[2]);
    const inner = lines.slice(first + 1, close >= 0 ? close : lines.length).map((line) =>
      line.startsWith(indent) ? line.slice(indent.length) : line.trimStart());
    if (inner.length > 0 && inner[0].trim() === "---") return undefined;
    const options: CodeBlockOption[] = [];
    let index = 0;
    while (index < inner.length) {
      const option = optionPattern.exec(inner[index]);
      if (!option) break;
      options.push({ name: option[1], value: option[2], raw: inner[index] });
      index += 1;
    }
    let gap = 0;
    while (index < inner.length && blank(inner[index])) {
      gap += 1;
      index += 1;
    }
    return {
      indent, fence: open[2], language: open[3], headRaw: lines[first].slice(indent.length),
      originalLanguage: open[3], options, gap, bodyLines: inner.slice(index), closed: close >= 0,
      originalOptionCount: options.length,
    };
  }
```

</details>

---

### 36. 🔴 Cubic Polynomial ReDoS in Code-Block Directive Locator (`locate`) via Overlapping Whitespace Quantifiers (`91c260d6`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/codeBlockDirective.ts` (L189–207)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Summary
`locate()` in `src/page/modules/codeBlockDirective.ts` (lines 189–207) is vulnerable to cubic ($O(N^3)$) Regular Expression Denial of Service (ReDoS, CWE-1333) when scanning lines against `openPattern` (defined at line 64, invoked at line 193).

### Data Flow Trace
- **Source**: Untrusted Markdown document text enters via `control.value` in `src/page/features/editorChrome.ts` (lines 587–592: `codeBlockTools.locate(text, selection.selectionStart)`) when a user invokes the Code-block palette action while editing a block, or directly via `createCodeBlockTools().locate(text, caret)` (line 189).
- **Sanitization / Validation**:
  1. `locate(text, caret)` splits `text` only on `"\n"` (`const lines = text.split("\n");` at line 190), without stripping or splitting on `\r`, `\u2028` (U+2028 LINE SEPARATOR), or `\u2029` (U+2029 PARAGRAPH SEPARATOR), and without bounding line length.
  2. In the browser UI (`editorChrome.ts:587`), `<textarea>.value` preserves `\u2028` and `\u2029` verbatim; for direct callers passing CRLF (`\r\n`) strings, `text.split("\n")` leaves `\r` at the end of every line.
  3. Notice that `locate()` iterates from `index = 0` through `lines.length - 1`, executing `openPattern.exec(lines[index])` on **every** outer line prior to the directive containing `caret`—even if the user's cursor is not on the malicious line itself (for example, inserting a new code-block at the bottom of a block).
- **Sink**:
  - Line 193: `const open = openPattern.exec(lines[index]);` where `openPattern = /^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{code-block\}[ \t]*(.*?)[ \t]*$/u` (line 64).

### Root Cause
`openPattern` ends with `[ \t]*(.*?)[ \t]*$` without the `s` (`dotAll`) flag. Because `.` does not match `\r`, `\u2028`, or `\u2029`, `[ \t]` does not match them, and `$` only matches end-of-string, any line matching `^([ \t]*)(:{3,}|`{3,}|~{3,})[ \t]*\{code-block\}` followed by $N$ spaces/tabs and a `\u2028`, `\u2029`, or `\r` forces the backtracking NFA engine to test all $\binom{N+3}{3} = \Theta(N^3)$ partitions of those $N$ whitespace characters across `[ \t]*`, `(.*?)`, and `[ \t]*` before failing.

### Concrete Triggering Input Trace
Given `text = "```{code-block}" + " ".repeat(5000) + "\u2028\nSome paragraph\n"` and `caret = text.length` (e.g., user places the cursor on `"Some paragraph"` and clicks the Code-block button to insert a new code-block):
1. `editorChrome.ts:592` calls `codeBlockTools.locate(text, selection.selectionStart)`.
2. `locate()` (`codeBlockDirective.ts:190`) splits `text` on `"\n"`, producing `lines[0] = "```{code-block}" + " ".repeat(5000) + "\u2028"`.
3. At line 193 (`index = 0`), `openPattern.exec(lines[0])` matches `"```{code-block}"` and evaluates `[ \t]*(.*?)[ \t]*$` against `" ".repeat(5000) + "\u2028"`, executing $\binom{5003}{3} \approx 2.08 \times 10^{10}$ backtracking steps and hanging the main thread. (The same $O(N^3)$ hang triggers on `"```{code-block}" + " ".repeat(5000) + "\r\n"` when `locate()` is called directly on CRLF Markdown.)

### Remediation
Replace `[ \t]*(.*?)[ \t]*$` in `openPattern` (line 64) with `(.*)$` and `.trim()` the captured language argument (`open[3].trim()`), eliminating the overlapping quantifiers so matching and failure both run in strictly $O(N)$ linear time.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
  function locate(text: string, caret: number): { start: number; end: number } | undefined {
    const lines = text.split("\n");
    let start = 0;
    for (let index = 0; index < lines.length; index += 1) {
      const open = openPattern.exec(lines[index]);
      const close = open ? closingLine(lines, index, open[2]) : -1;
      const last = open ? (close >= 0 ? close : lines.length - 1) : index;
      const end = start + lines.slice(index, last + 1).join("\n").length;
      if (open && caret >= start && caret <= end) return { start, end };
      // The code of a directive is literal: a directive written in it is not looked at.
      if (open) {
        start = end + 1;
        index = last;
      } else {
        start += lines[index].length + 1;
      }
    }
    return undefined;
  }
```

</details>

---

### 37. 🔴 Polynomial ReDoS in localizeChartReferences URL Fragment Regex (PAGE_URL_REFERENCE) (`bc2e30bc`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/page/modules/exportSnapshot.ts` (L52–66)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`PAGE_URL_REFERENCE` (`/^url\(\s*[^#)]*#([^)\s]+)\s*\)$/u`, line 52) is vulnerable to polynomial ($\Theta(n^2)$) Regular Expression Denial of Service (ReDoS) when invoked by `localizeChartReferences` (lines 59-66) during HTML snapshot capture.

Because the negated character class `[^#)]` matches any character other than `#` and `)`—which includes all whitespace characters matched by `\s`—the two adjacent greedy quantifiers `\s*` and `[^#)]*` are mutually ambiguous on runs of whitespace. When an input starts with `url(` followed by $N$ whitespace characters and subsequently fails to match (either because no `#` is present or because the suffix after `#` fails `([^)\s]+)\s*\)$`), the JavaScript RegExp backtracking engine explores all $\frac{(N+1)(N+2)}{2}$ ways to partition the $N$ whitespace characters between `\s*` and `[^#)]*`.

### Data-Flow Trace
1. **Source**: Untrusted Markdown/MyST content rendered into `#sphinx-myst-preview-content`, specifically `{vega}` or `{vega-lite}` chart specifications rendered via `mountChart` (`src/page/modules/vegaView.ts`, lines 65-89), which mounts an SVG inside `div.myst-vega-view` where mark `fill` and `stroke` attributes are populated from the chart specification.
2. **Sanitization / Validation**: None before regex execution. `takeExportSnapshot` (line 79) calls `localizeChartReferences(clone)` before `installExportSnapshot` checks `isExportSnapshotTooLarge(snapshot)` (line 149). Even within the 50 MB snapshot transport limit (`MAX_EXPORT_SNAPSHOT_TRANSPORT_LENGTH`), neither `takeExportSnapshot` nor `localizeChartReferences` bounds the attribute length before regex matching.
3. **Sink**: `PAGE_URL_REFERENCE.exec(element.getAttribute(attribute) ?? "")` on line 62, executed synchronously on the preview webview UI thread for both `fill` and `stroke` across every matching `.myst-vega-view svg [fill], .myst-vega-view svg [stroke]` element.

### Concrete Triggering Input Trace
Consider a Markdown document containing a `{vega}` block that generates marks with a whitespace-padded `url(...)` `fill` value whose suffix after `#` contains a space before `)`:
````markdown
```{vega}
{
  "$schema": "https://vega.github.io/schema/vega/v5.json",
  "data": [
    { "name": "rows", "transform": [{ "type": "sequence", "start": 0, "stop": 100 }] }
  ],
  "marks": [
    {
      "type": "rect",
      "from": { "data": "rows" },
      "encode": {
        "enter": {
          "fill": { "value": "url(                    ...[30,000 spaces]...                    #a b)" }
        }
      }
    }
  ]
}
```
````
1. `mountChart` renders 100 `<path>` elements inside `div.myst-vega-view > svg`, each with `fill="url( ...[30,000 spaces]... #a b)"` (~3 MB total HTML, well below the 50 MB snapshot limit, from a ~30 KB Markdown file).
2. When the user triggers "Export to HTML" (`installExportSnapshot` -> `control.run` -> `whenDiagramsSettled` -> `takeExportSnapshot` -> `localizeChartReferences`), `clone.querySelectorAll(".myst-vega-view svg [fill], .myst-vega-view svg [stroke]")` selects all 100 elements.
3. On line 62, `PAGE_URL_REFERENCE.exec(...)` matches `^url\(`, matches $k$ spaces in `\s*`, matches $30,000 - k$ spaces in `[^#)]*`, matches `#a `, and fails on `b` when expecting `\)`. It then backtracks across every split $k \in [0, 30000]$ for all 100 elements ($\approx 4.5 \times 10^{10}$ backtracking steps), freezing the webview main thread.

### Remediation
Remove the redundant `\s*` before `[^#)]*` (since `[^#)]*` already matches leading whitespace without ambiguity) and bound input attribute length before regex matching:
```ts
const MAX_URL_REF_LENGTH = 2_048;
const PAGE_URL_REFERENCE = /^url\([^#)]*#([^)\s]+)\s*\)$/u;
```

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
const PAGE_URL_REFERENCE = /^url\(\s*[^#)]*#([^)\s]+)\s*\)$/u;

// @implements_req SwRS-MDOKFSTUDIO-DIAG-128
/**
 * A gradient of a live chart is written as `url(<page URL>#gradient_N)`, which breaks once copied
 * into another file: every `fill` and `stroke` reference inside a chart view becomes `url(#id)`.
 */
function localizeChartReferences(clone: ParentNode): void {
  for (const element of Array.from(clone.querySelectorAll(".myst-vega-view svg [fill], .myst-vega-view svg [stroke]"))) {
    for (const attribute of ["fill", "stroke"]) {
      const id = PAGE_URL_REFERENCE.exec(element.getAttribute(attribute) ?? "")?.[1];
      if (id !== undefined) element.setAttribute(attribute, `url(#${id})`);
    }
  }
}
```

</details>

---

### 38. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in PlantUML Include Directive Parser (`938d07cf`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/render/plantUmlIncludes.ts` (L142–205)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`findEscapingPlantUmlInclude` (`src/core/render/plantUmlIncludes.ts:142-205`) is vulnerable to polynomial Regular Expression Denial of Service (ReDoS) when executing `JAR_INCLUDE_LINE` (defined at line 121 and invoked at line 155) on diagram text or included `.puml` files containing Unicode line terminators (`\u2028` or `\u2029`) or standalone carriage returns (`\r`).

### Data-Flow Trace
1. **Source**: Diagram text (`source`) from a previewed Markdown document is extracted via `parse5` in `renderPlantUmlDiagrams` (`src/core/render/plantUmlRenderer.ts:193-203, 337`) and passed directly to `findEscapingPlantUmlInclude(options.files, source, options.workspaceRoot)` (`src/core/render/plantUmlRenderer.ts:426`) **before** the 1 MiB `MAX_PLANTUML_SOURCE_LENGTH` check in `renderSource` (`plantUmlRenderer.ts:296`). Nested included files up to `MAX_INCLUDED_FILE_BYTES` (5 MiB) are also passed recursively to `check` (`plantUmlIncludes.ts:185`).
2. **Sanitization / Validation (Insufficient)**:
   - Line 154 splits input lines via `text.split(/\r?\n/u)`. This regex splits only on `\n` (and `\r\n`), leaving ECMAScript line terminators `\u2028` (LINE SEPARATOR), `\u2029` (PARAGRAPH SEPARATOR)—both preserved verbatim by HTML5 `parse5`—as well as standalone `\r` (for direct API callers or included files) inside a single `line` string.
3. **Sink**:
   - Line 155 executes `JAR_INCLUDE_LINE.exec(line)` using `const JAR_INCLUDE_LINE = /^\s*!(?:include(?:_many|_once|sub)?|import)\s+(.+?)\s*$/iu;` (defined at line 121).
   - Because `JAR_INCLUDE_LINE` omits the `s` (`dotAll`) flag, `.` in `(.+?)` cannot match `\u2028`, `\u2029`, or `\r`. Meanwhile, `\s+`, `(.+?)`, and `\s*` all match horizontal whitespace (`" "` / `"\t"`).
   - When `line` matches `^\s*!include\s+` followed by `N` spaces and a sequence containing `\u2028` followed by a non-whitespace character (so neither `(.+?)` nor `\s*$` can cross `\u2028` to reach `$`), the regex engine backtracks `\s+` across all `N` spaces while `(.+?)` and `\s*` repeatedly scan the remaining `k` spaces (`k = 1..N`), resulting in `O(N^2)`–`O(N^3)` catastrophic backtracking on the single-threaded Node.js extension host event loop.

### Concrete Triggering Input Trace
A Markdown document containing a ~30 KB PlantUML block (where `\u2028` is U+2028 LINE SEPARATOR):
```markdown
```{uml}
@startuml
!include                              ... [30,000 spaces] ...                              a b
@enduml
```
```
(i.e. `"!include" + " ".repeat(30_000) + "a\u2028b"`):
1. `parse5` preserves U+2028 verbatim in the extracted diagram text (`plantUmlRenderer.ts:337`).
2. `findEscapingPlantUmlInclude` splits on `/\r?\n/u` (line 154), keeping `"!include" + " ".repeat(30_000) + "a\u2028b"` as a single `line`.
3. `JAR_INCLUDE_LINE.exec(line)` (line 155) greedily matches 30,000 spaces in `\s+`, fails to cross `\u2028b` with `(.+?)\s*$`, and backtracks across every space partition with nested `(.+?)` / `\s*` scans, blocking the extension host thread for several seconds to minutes.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export async function findEscapingPlantUmlInclude(
  files: PolicyFiles,
  source: string,
  workspaceRoot: string,
): Promise<string | undefined> {
  const root = path.resolve(workspaceRoot);
  const policy = createPreviewResourcePolicy(files, root);
  const visited = new Set<string>();
  const outside = (name: string): string =>
    `PlantUML include "${name}" is outside the workspace folder and was not read.`;

  const check = async (text: string, baseDirectory: string, depth: number): Promise<string | undefined> => {
    for (const line of text.split(/\r?\n/u)) {
      const argument = JAR_INCLUDE_LINE.exec(line)?.[1];
      if (argument === undefined) {
        continue;
      }
```

</details>

---

### 39. 🔴 Unbounded mso-list Level Causes Excessive Memory Allocation and Host OOM Crash in wordListItem (`7d3c198e`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-789
- **File**: `src/core/paste/htmlToMarkdown.ts` (L266–277)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`wordListItem` extracts the list indentation depth from inline `style` attributes matching `mso-list:...level(\d+)` using `Number(match[1])` without enforcing any upper bound, even though Microsoft Word's `mso-list` specification only defines levels `1` through `9`. Downstream in `convertBlocks` (`flushWord` at lines 289–294), this unbounded `item.level` value is passed directly to `"   ".repeat(Math.max(0, item.level - 1))` (line 292), allowing tiny HTML inputs to trigger multi-gigabyte heap allocations and crash the Node.js host process with an unrecoverable V8 Out-Of-Memory (OOM) abort. Additionally, `/mso-list:\s*(?!none)[^;]*?level(\d+)/u` (line 268) is unanchored within `style` declarations and exhibits quadratic `O(N^2)` backtracking when `mso-list:` appears repeatedly without semicolons or `level`.

### Data-Flow Trace
- **Source**: Untrusted clipboard `text/html` passed into `htmlToMarkdown(html: string)` (line 363) via `HostRequestsFeature.handlePasteHtml` (`src/session/features/hostRequests.ts:362`), which accepts `previewPasteHtml` messages up to `MAX_PASTED_HTML_LENGTH = 1_000_000` characters (`src/core/protocol/pageToHost.ts:71,433`).
- **Sanitization/Validation**: `wordListItem` (lines 266–277) matches `/mso-list:\s*(?!none)[^;]*?level(\d+)/u` on line 268 and parses `level: Number(match[1])` on line 273 with no clamping or maximum bound.
- **Sink**: `flushWord` inside `convertBlocks` at lines 291–292 executes `"   ".repeat(Math.max(0, item.level - 1))` for every collected `wordItems` entry and joins them into `blocks`.

### Concrete Triggering Input Trace
Consider an 840-byte clipboard HTML payload (copied by a user from an attacker-controlled web page or document):
```html
<p style="mso-list:l0 level99999999">x</p><!-- repeated 20 times (840 bytes total) -->
```
1. `htmlToMarkdown` parses the 20 `<p>` elements with `parseFragment` (line 364) and calls `convertBlocks` (line 371).
2. For each `<p>`, `convertBlocks` (line 306) calls `wordListItem(node)`.
3. `wordListItem` matches `level99999999` and returns `{ level: 99999999, ordered: false, text: "x" }` (line 273), which is pushed to `wordItems` (line 309).
4. `flushWord()` (line 358) invokes `"   ".repeat(99999998)` (line 292) for all 20 items. Because `299,999,994` characters (~300 MB) is below V8's single-string `RangeError` limit (~536M chars), no catchable `RangeError` is thrown; instead, allocating 20 × ~300 MB (~6 GB) exhausts the V8 heap and terminates the entire host process (`FATAL ERROR: JavaScript heap out of memory`), bypassing the `try/catch` block in `handlePasteHtml`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function wordListItem(element: Element): { level: number; ordered: boolean; text: string } | undefined {
  const css = attr(element, "style").toLowerCase();
  const match = /mso-list:\s*(?!none)[^;]*?level(\d+)/u.exec(css);
  if (!match) return undefined;
  const raw = element.childNodes.map((child) => inline(child, { plain: false })).join("").replace(/ /gu, " ").trim();
  const marker = /^(?:[·•●○▪■§o*-]|\(?\d+[.)]|\(?[a-zA-Z][.)])(?:\s+|$)/u.exec(raw);
  return {
    level: Number(match[1]),
    ordered: marker !== null && /\d|[a-zA-Z]/u.test(marker[0].trim()) && marker[0].trim() !== "o",
    text: cleanParagraph(marker ? raw.slice(marker[0].length) : raw),
  };
}
```

</details>

---

### 40. 🔴 Quadratic Table Cell Padding Amplification Causes Host OOM Crash and DoS in renderTable (`88e710d3`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-400
- **File**: `src/core/paste/htmlToMarkdown.ts` (L240–263)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`renderTable` computes `width = Math.max(...cells.map((row) => row.length))` (line 255) and pads every row in the table up to `width` columns (`while (values.length < width) values.push("")` at line 258) without bounding `width`, row count, or `rows.length * width`. Because HTML5 allows omitting `</td>` and `</tr>` closing tags (4 bytes per `<td>` cell and 9 bytes per `<tr><td>x` row), a single HTML payload within the 1,000,000-character protocol limit causes quadratic `O(R * W)` CPU and memory amplification, allocating over 16 GB of Markdown table cells and crashing the Node.js host process with a V8 Out-Of-Memory error.

### Data-Flow Trace
- **Source**: Untrusted clipboard `text/html` passed into `htmlToMarkdown(html: string)` (line 363) via `HostRequestsFeature.handlePasteHtml` (`src/session/features/hostRequests.ts:362`), bounded only by `MAX_PASTED_HTML_LENGTH = 1_000_000` (`src/core/protocol/pageToHost.ts:71,433`).
- **Sanitization/Validation**: `renderTable` (lines 240–263) only checks `rows.length === 0` (line 242) and `simple` (lines 245–247: `row.length > 0`, `colspan <= 1`, `rowspan <= 1`, no nested `<table>`). Neither column count `width` nor total padded cell count `rows.length * width` is bounded.
- **Sink**: Lines 255–262 pad each of the `R` rows to `width` cells using `values.push("")` and `values.join(" | ")`, then join all rows with `lines.join("\n")`.

### Concrete Triggering Input Trace
Consider a 999,979-byte HTML input (under `MAX_PASTED_HTML_LENGTH = 1_000_000`):
```js
const html = "<table><tr>" + "<td>".repeat(182000) + "<tr><td>x".repeat(30000) + "</table>";
// Length: 11 + 728,000 + 270,000 + 8 = 998,019 bytes
```
1. `parseFragment(html)` parses one `<table>` with `30,001` `<tr>` rows: Row 0 has `182,000` `<td>` elements, and Rows 1..30,000 each have `1` `<td>` element.
2. `convertBlocks` (line 345) calls `renderTable(node)`.
3. `simple` (lines 245–247) evaluates to `true` because every row has `row.length >= 1` and default `colspan`/`rowspan` of `1`.
4. `Math.max(...cells.map((row) => row.length))` (line 255) succeeds (`30,001` arguments is below V8's 65,535 spread argument limit) and sets `width = 182,000`.
5. Lines 256–260 iterate over all `30,001` rows, executing `values.push("")` `~5.46 billion` times and allocating `30,001` strings of `~546 KB` each (`30,001 * 546,001 ≈ 16.38 GB`), crashing the Node.js host process with a fatal V8 heap OOM error that cannot be caught by `handlePasteHtml`'s `try/catch`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function renderTable(table: Element): string | undefined {
  const rows = tableRows(table);
  if (rows.length === 0) return undefined;
  const cells = rows.map((row) => row.childNodes.filter((child): child is Element =>
    isElement(child) && (child.tagName === "td" || child.tagName === "th")));
  const simple = cells.every((row) => row.length > 0 && row.every((cell) =>
    Number(attr(cell, "colspan") || 1) <= 1 && Number(attr(cell, "rowspan") || 1) <= 1
    && !cell.childNodes.some(containsTable)));
  const text = (cell: Element): string => cleanParagraph(
    cell.childNodes.map((child) => inline(child, { plain: false })).join("").replace(/\\\n/gu, " ").replace(/\s+/gu, " "))
    .replace(/\|/gu, "\\|");
  if (!simple) {
    return cells.map((row) => row.map((cell) => text(cell)).filter((value) => value !== "").join(" "))
      .filter((line) => line !== "").join("\n\n") || undefined;
  }
  const width = Math.max(...cells.map((row) => row.length));
  const lines = cells.map((row) => {
    const values = row.map(text);
    while (values.length < width) values.push("");
    return "| " + values.join(" | ") + " |";
  });
  lines.splice(1, 0, "| " + Array.from({ length: width }, () => "---").join(" | ") + " |");
  return lines.join("\n");
}
```

</details>

---

### 41. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in wrap (`77f894de`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/paste/htmlToMarkdown.ts` (L96–100)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`wrap` applies `/^(\s*)([\s\S]*?)(\s*)$/u.exec(content)` (line 97) to separate leading and trailing whitespace around inline Markdown content before adding emphasis/strikethrough markers. Because the lazy quantifier `([\s\S]*?)` is immediately followed by `(\s*)$`, any `content` string containing a long internal run of whitespace followed by a non-whitespace character forces quadratic `O(N^2)` backtracking.

### Data-Flow Trace
- **Source**: Untrusted clipboard `text/html` passed to `htmlToMarkdown(html: string)` (line 363) via `HostRequestsFeature.handlePasteHtml` (`src/session/features/hostRequests.ts:362`), bounded only by `MAX_PASTED_HTML_LENGTH = 1_000_000` (`src/core/protocol/pageToHost.ts:71,433`).
- **Sanitization/Validation**: Although normal `#text` nodes collapse whitespace in `inline` (line 113), `<code>`, `<kbd>`, `<samp>`, and `<tt>` elements invoke `textContent(node, true)` with `preserve = true` (line 125 -> line 104), preserving contiguous runs of hundreds of thousands of spaces verbatim inside a code span. When nested inside `<b>`, `<strong>`, `<i>`, `<em>`, `<del>`, `<s>`, or styled elements (lines 146–151), `inline` passes the resulting string directly into `wrap` (up to three times if bold, italic, and strikethrough are combined).
- **Sink**: `const match = /^(\s*)([\s\S]*?)(\s*)$/u.exec(content);` at line 97.

### Concrete Triggering Input Trace
Consider a 999,990-byte HTML input (within `MAX_PASTED_HTML_LENGTH = 1_000_000`):
```js
const html = '<b style="font-style:italic;text-decoration:line-through"><code>x' + " ".repeat(999910) + "x</code></b>";
```
1. `inline` processes `<code>` at line 125: `textContent(node, true)` preserves all `999,910` spaces, and `codeSpan` produces `` "`x" + " ".repeat(999910) + "x`" ``.
2. `inline` on `<b>` sets `bold = true`, `italic = true`, and `strike = true` (lines 146–148) and invokes `wrap` three times (lines 149–151).
3. Inside `wrap`, `/^(\s*)([\s\S]*?)(\s*)$/u` actually matches the string (preventing any fast no-match pre-filter), and for each character offset `k` across the `999,910` spaces, lazy `([\s\S]*?)` pauses at `k` while `(\s*)$` scans all `999,910 - k` remaining spaces before encountering `` x` `` and failing `$`. This executes `3 * (999,910 * 999,911 / 2) ≈ 1.5 * 10^12` backtracking steps synchronously on the Node.js host thread, freezing the host event loop.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function wrap(marker: string, content: string): string {
  const match = /^(\s*)([\s\S]*?)(\s*)$/u.exec(content);
  if (!match || match[2] === "") return content;
  return match[1] + marker + match[2] + marker + match[3];
}
```

</details>

---

### 42. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in cleanParagraph (`38247e7a`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/paste/htmlToMarkdown.ts` (L155–164)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`cleanParagraph` executes `.replace(/[ \t]*\\\n[ \t]*/gu, "\\\n")` (line 157) on rendered paragraph, heading, list-item, and table-cell text. Because `[ \t]*` is an unanchored optional quantifier preceding the literal `\\\n`, any paragraph containing a long run of spaces or tabs not followed by `\\\n` causes the regex engine to try matching from every character index `i` in the whitespace run, scanning all remaining `N - i` whitespace characters before failing on `\\`, resulting in `O(N^2)` execution time.

### Data-Flow Trace
- **Source**: Untrusted clipboard `text/html` passed to `htmlToMarkdown(html: string)` (line 363) via `HostRequestsFeature.handlePasteHtml` (`src/session/features/hostRequests.ts:362`), bounded only by `MAX_PASTED_HTML_LENGTH = 1_000_000` (`src/core/protocol/pageToHost.ts:71,433`).
- **Sanitization/Validation**: Inline `<code>`, `<kbd>`, `<samp>`, and `<tt>` elements preserve raw runs of spaces and tabs via `textContent(node, true)` (`preserve = true` at line 125). When enclosed in a paragraph or inline run (e.g., `convertBlocks` line 284 or line 331), the uncollapsed string is passed directly to `cleanParagraph`.
- **Sink**: `.replace(/[ \t]*\\\n[ \t]*/gu, "\\\n")` at line 157.

### Concrete Triggering Input Trace
Consider a 999,990-byte HTML input (independent of `wrap`, with no bold/italic/strikethrough tags):
```js
const html = "<p><code>x" + " ".repeat(999965) + "x</code></p>";
```
1. `convertBlocks` (line 331) evaluates `inline` on `<code>`, which preserves all `999,965` spaces inside `` "`x" + " ".repeat(999965) + "x`" ``, and passes this string to `cleanParagraph`.
2. At line 157, `/[ \t]*\\\n[ \t]*/gu` attempts a match starting at each space position `i` from `0` to `999,964`. Because fixed-offset lookahead cannot rule out `' '` at early offsets (since `[ \t]*` can match arbitrarily many spaces before `\\\n`), `[ \t]*` scans `999,965 - i` spaces to reach `'x'`, fails to match `'\\'`, and restarts at `i + 1`.
3. This performs `999,965 * 999,966 / 2 ≈ 5 * 10^11` character scans synchronously on the Node.js host thread, freezing the host event loop.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function cleanParagraph(text: string): string {
  return text
    .replace(/[ \t]*\\\n[ \t]*/gu, "\\\n")
    .replace(/(?:\\\n)+$/u, "")
    .replace(/^(?:\\\n)+/u, "")
    .replace(/ /gu, " ")
    .trim()
    .replace(/^(\[[ x]\])\s+/u, "$1 ")
    .split("\n").map(escapeLineStart).join("\n");
}
```

</details>

---

### 43. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in inline CSS Strikethrough Detection (`92d926ea`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/paste/htmlToMarkdown.ts` (L112–153)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

### Vulnerability Overview
`inline` evaluates `/text-decoration[^;]*line-through/u.test(css)` (line 148) on the whitespace-stripped `style` attribute (`style(node)`) of every inline HTML element (when `state.plain` is `false`). Because the pattern is unanchored and `[^;]*` matches any character except `;` (including `'l'` and `'t'`), a `style` attribute containing repeated `text-decoration` substrings without semicolons or `line-through` triggers quadratic `O(N^2)` backtracking.

### Data-Flow Trace
- **Source**: Untrusted clipboard `text/html` passed to `htmlToMarkdown(html: string)` (line 363) via `HostRequestsFeature.handlePasteHtml` (`src/session/features/hostRequests.ts:362`), bounded only by `MAX_PASTED_HTML_LENGTH = 1_000_000` (`src/core/protocol/pageToHost.ts:71,433`).
- **Sanitization/Validation**: `style(node)` (lines 29–31) only lowercases `attr(element, "style")` and strips whitespace; `hidden(node)` (line 114) returns `false` as long as `display:none`, `visibility:hidden`, and `mso-hide:all` are absent. No length limit or semicolon-bounded property tokenization is applied before regex matching.
- **Sink**: `/text-decoration[^;]*line-through/u.test(css)` at line 148.

### Concrete Triggering Input Trace
Consider a 987,022-byte HTML input (within `MAX_PASTED_HTML_LENGTH = 1_000_000`):
```js
const html = '<span style="' + "text-decoration:none,".repeat(47000) + '">x</span>';
```
1. `convertBlocks` (line 319) calls `inline(spanNode, { plain: false })`.
2. `css = style(node)` produces a `987,000`-character string containing `47,000` occurrences of `"text-decoration:none,"` with no `;` and no `"line-through"`.
3. At line 148, `/text-decoration[^;]*line-through/u.test(css)` matches `"text-decoration"` at occurrence `m` (`m = 0..46,999`), greedily consumes all remaining `(47,000 - m) * 21` characters via `[^;]*`, and backtracks character-by-character looking for `"line-through"` before advancing to occurrence `m + 1`.
4. This executes `~2.3 * 10^10` backtracking steps synchronously on the Node.js host thread, blocking the host event loop for seconds per paste request.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function inline(node: Node, state: InlineState): string {
  if (node.nodeName === "#text") return escapeText((node as DefaultTreeAdapterTypes.TextNode).value.replace(/\s+/gu, " "));
  if (!isElement(node) || SKIPPED.has(node.tagName) || hidden(node)) return "";
  const tag = node.tagName;
  const css = style(node);
  const children = (): string => node.childNodes.map((child) => inline(child, state)).join("");
  switch (tag) {
    case "br":
      return "\\\n";
    case "code":
    case "kbd":
    case "samp":
    case "tt":
      return codeSpan(textContent(node, true).replace(/\n/gu, " ")).replace(/^`\s+`$/u, "");
    case "img": {
      const url = safeUrl(attr(node, "src"));
      const alt = attr(node, "alt").replace(/\s+/gu, " ").trim();
      if (url === undefined || /^data:/iu.test(url)) return escapeText(alt);
      return "[" + escapeText(alt === "" ? "image" : alt) + "](" + destination(url) + ")";
    }
    case "input":
      return attr(node, "type") === "checkbox" ? (node.attrs.some((entry) => entry.name === "checked") ? "[x] " : "[ ] ") : "";
    case "a": {
      const url = safeUrl(attr(node, "href"));
      const text = children();
      if (url === undefined) return text;
      if (text.trim() === "") return "";
      return "[" + text.trim().replace(/\\\n/gu, " ") + "](" + destination(url) + ")";
    }
    default:
      break;
  }
  let result = children();
  if (state.plain) return result;
  const bold = tag === "strong" || tag === "b" ? !/font-weight:(?:normal|400|lighter)/u.test(css) : weightIsBold(css);
  const italic = tag === "em" || tag === "i" || tag === "cite" || tag === "dfn" || /font-style:italic/u.test(css);
  const strike = tag === "del" || tag === "s" || tag === "strike" || /text-decoration[^;]*line-through/u.test(css);
  if (strike) result = wrap("~~", result);
  if (italic) result = wrap("*", result);
  if (bold) result = wrap("**", result);
  return result;
}
```

</details>

---

### 44. 🔴 Quartic ReDoS in markdownFragmentRange ATX Heading Regex via Unsplit Line Terminators (`f4bcaa16`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/navigation/previewNavigation.ts` (L34–78)
- **Confidence**: 95%

<details>
<summary>Analysis</summary>

`markdownFragmentRange` (and its wrapper `markdownFragmentLine`) is vulnerable to catastrophic quartic $\Theta(N^4)$ Regular Expression Denial of Service (ReDoS) when resolving a heading or fragment in Markdown content containing a standalone carriage return (`\r`), Unicode line separator (`\u2028`), or paragraph separator (`\u2029`).

### Data-Flow Trace
- **Source**: Untrusted Markdown document text (`source`) and link fragment (`suffix`) passed to `markdownFragmentRange(source, suffix)` at line 34. In the extension runtime, this is reached in `src/session/features/links.ts` at lines 251 (`markdownFragmentRange(activeDocument.getText(), navigation.value)`) and 284 (`markdownFragmentRange(document.getText(), navigation.suffix)`) when a user follows an `#anchor` or `.md#fragment` link in a previewed Markdown file (including in Restricted Mode).
- **Sanitization / Validation (Insufficient)**:
  1. Line 40 splits `source` using `source.split(/\r?\n/u)`. Because `\n` is required in `/\r?\n/u`, standalone `\r` (`0x0D`), `\u2028`, and `\u2029` characters are **not** split and remain inside a single element of `lines`. `stripThreadMarkers` leaves non-comment lines intact, and no maximum line length is enforced.
  2. Line 54 skips fenced code blocks via `advanceFence`, which does not filter ATX heading lines starting with `#`.
- **Sink**: Line 68 executes `/^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$/u.exec(lines[index])` (additionally, lines 64 and 71 contain $\Theta(N^2)$ polynomial backtracking patterns `/<h[1-6]\b[^>]*\bid=.../iu` and `/\s*\{#([^}\s]+)\}\s*$/u`).
  In ECMAScript RegExp without the `/s` (`dotAll`) flag, `.` cannot match `LineTerminator` characters (`\r`, `\n`, `\u2028`, `\u2029`), whereas `\s` matches all of them. When a line starts with `# ` followed by $M$ spaces and ends with `x\ry` (or `x\u2028y`), `(.+?)` cannot cross `\r` to consume `y`, and `\s*#*\s*$` can consume `\r` via `\s*` but always fails `$` at `y`. Before failing, the backtracking engine explores all partitions of the $M$ spaces across four overlapping space-matching quantifiers (`\s+`, `(.+?)`, the first `\s*`, and the second `\s*` when `#*` matches empty), performing $\Theta(M^4)$ operations.

### Concrete Triggering Input Trace
- `source`: `"# " + " ".repeat(2500) + "x\ry\n[Jump](#missing)"` (~2.5 KB)
- `suffix`: `"#missing"`
1. Clicking `[Jump](#missing)` in the preview dispatches `previewLink` to `LinksFeature.handleLink` (`src/session/features/links.ts:216`), which classifies `"#missing"` as `{ kind: "anchor", value: "#missing" }` and calls `markdownFragmentRange(activeDocument.getText(), "#missing")` at line 251.
2. `source.split(/\r?\n/u)` produces `lines[0] = "# " + " ".repeat(2500) + "x\ry"`.
3. `target = "missing"` bypasses the `#L...` fast path on line 41 and enters the loop at `index = 0`.
4. At line 68, `/^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$/u.exec(lines[0])` performs $\approx 2500^4 / 24 \approx 1.6 \times 10^{12}$ backtracking steps on a 2.5 KB input, freezing the extension host thread.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function markdownFragmentRange(source: string, suffix: string): MarkdownFragmentRange | undefined {
  const fragment = suffix.slice(suffix.indexOf("#") + 1);
  if (!suffix.includes("#") || !fragment) return undefined;
  let target: string;
  try { target = decodeURIComponent(fragment); } catch { return undefined; }
  // A comment marker is no part of a heading's text.
  const lines = source.split(/\r?\n/u).map(stripThreadMarkers);
  const lineTarget = /^L([1-9]\d*)(?:-L([1-9]\d*))?$/u.exec(target);
  if (lineTarget) {
    const startLine = Number(lineTarget[1]);
    const endLine = Number(lineTarget[2] ?? lineTarget[1]);
    return startLine <= endLine && endLine <= lines.length
      ? { startLine, endLine }
      : undefined;
  }
  const blockTarget = target.startsWith("^") ? target.slice(1) : undefined;
  const slug = (value: string) => value.trim().toLowerCase().replace(/[^\p{L}\p{N}_\s-]/gu, "").replace(/\s+/gu, "-");
  let fence: string | undefined;
  for (let index = 0; index < lines.length; index += 1) {
    const wasInFence = fence !== undefined;
    fence = advanceFence(lines[index], fence);
    if (wasInFence || fence !== undefined) continue;
    // A MyST `(label)=` line is the target of `#label`.
    if (target === /^ {0,3}\(([A-Za-z0-9_.:-]+)\)=\s*$/u.exec(lines[index])?.[1]) {
      return { startLine: index + 1, endLine: index + 1 };
    }
    const blockId = /(?:^|\s)\^([^\s]+)\s*$/u.exec(lines[index])?.[1];
    if (blockTarget && blockId === blockTarget) {
      return { startLine: index + 1, endLine: index + 1 };
    }
    const htmlId = /<h[1-6]\b[^>]*\bid=["']([^"']+)["'][^>]*>/iu.exec(lines[index])?.[1];
    if (htmlId && htmlId === target) {
      return { startLine: index + 1, endLine: index + 1 };
    }
    const atx = /^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$/u.exec(lines[index]);
    const heading = atx?.[1]
      ?? (/^ {0,3}(?:=+|-+)\s*$/u.test(lines[index + 1] ?? "") ? lines[index].trim() : undefined);
    const explicitId = heading?.match(/\s*\{#([^}\s]+)\}\s*$/u)?.[1];
    const headingText = heading?.replace(/\s*\{#[^}\s]+\}\s*$/u, "");
    if (heading && ((explicitId && explicitId === target) || slug(headingText ?? heading) === slug(target))) {
      return { startLine: index + 1, endLine: index + 1 };
    }
  }
  return undefined;
}
```

</details>

---

### 45. 🔴 Polynomial ReDoS in ATX Heading Trailing-Hash Regex in scanSource (`a47da389`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/mapping/rawCopyScan.ts` (L183–482)
- **Confidence**: 90%

<details>
<summary>Analysis</summary>

**Vulnerability Summary**
`scanSource` in `src/core/mapping/rawCopyScan.ts` uses an unanchored regular expression with a greedy leading whitespace quantifier (`/(?:[ \t]+#+|^#+)[ \t]*$/u`) at line 426 to strip optional closing `#` runs from ATX headings. This expression suffers from `O(N^2)` polynomial backtracking (ReDoS) on single ATX heading lines containing long runs of spaces or tabs that do not end with a valid closing `#` sequence.

**Data-Flow Trace**
- **Source**: Untrusted Markdown document text `source: string` passed into `scanSource(source)` (line 183), reachable when a user opens an untrusted Markdown document (including in VS Code Restricted Mode / Untrusted Workspaces, where `package.json` explicitly enables previewing and adding comments) and triggers comment placement/movement (`src/session/features/comments.ts` -> `planNewThread` in `src/core/comments/inFilePlacement.ts:466`) or balanced copy (`balanceEdges` in `src/core/mapping/rawCopyBalance.ts:193`).
- **Sanitization/Validation**: Lines 186–194 split `source` on line breaks without bounding line length. At line 421, `ATX.exec(body)` (`/^(#{1,6})(?:[ \t]+|$)/u`) consumes only the leading `#` marker and its immediately following whitespace, leaving the remainder of the line (`text.slice(info.textFrom)`) unchecked before passing it to the unanchored regex at line 426.
- **Sink**: `/(?:[ \t]+#+|^#+)[ \t]*$/u.exec(text.slice(info.textFrom))` at line 426.

**Concrete Triggering Input Trace**
Consider a Markdown document containing a single line:
`"# a" + " ".repeat(100_000) + "#x"`
1. `ATX.exec(body)` at line 421 matches `"# "` (`atx[0].length === 2`), setting `info.textFrom = 2` (line 425).
2. `text.slice(info.textFrom)` evaluates to `S = "a" + " ".repeat(100_000) + "#x"`.
3. Because `S` contains `'#'`, any literal-character pre-check succeeds; because `[ \t]+`, `#+`, and `[ \t]*` are unbounded, V8's backtracking Irregexp engine cannot anchor the search at a fixed offset from `$`.
4. At every space position `k` from `1` to `100,000`, `[ \t]+` greedily scans to index `100,001`, `#+` matches `'#'`, `[ \t]*` matches empty, and `$` fails on `'x'`. The engine then backtracks across all `100,000 - k` spaces before advancing `k` by 1, performing `~10^10` steps and freezing the VS Code Extension Host or preview thread for several seconds.

**Remediation**
Avoid unanchored regex backtracking by trimming trailing spaces/tabs and trailing `#` characters procedurally from the end of the slice (scanning backward from `text.length - 1` down to `info.textFrom`), or anchor the leading whitespace with a negative lookbehind `/(?:(?<![ \t])[ \t]+#+|^#+)[ \t]*$/u`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
      const atx = ATX.exec(body);
      if (atx) {
        create("atx", index);
        info.kind = "atx";
        info.textFrom = bodyPosition + atx[0].length;
        info.textTo = text.length - (/(?:[ \t]+#+|^#+)[ \t]*$/u.exec(text.slice(info.textFrom))?.[0].length ?? 0);
        para = undefined;
        leaf = undefined;
        break;
      }
```

</details>

---

### 46. 🔴 Quadratic Line Rescanning in htmlBlockEnd for Unclosed HTML Blocks Inside Containers (`3b20928a`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-407
- **File**: `src/core/mapping/rawCopyScan.ts` (L171–181)
- **Confidence**: 85%

<details>
<summary>Analysis</summary>

**Vulnerability Summary**
`htmlBlockEnd` (lines 171–181) determines where an HTML block ends by scanning forward through the raw document `lines` until either a matching closing tag brings `depth <= 0` or a completely blank line is encountered (`isBlank(lines[index + 1] ?? "")`). However, it ignores enclosing Markdown container prefixes (such as blockquote `>` markers or list-item indentation). When an unclosed HTML block tag is opened inside a container that terminates on the next non-blank line, `scanSource` pops both the container and the `html` node (line 256), allowing subsequent lines to repeatedly invoke `htmlBlockEnd` and rescan the entire remainder of the document in `O(L^2)` time.

**Data-Flow Trace**
- **Source**: Untrusted Markdown document `source: string` passed to `scanSource(source)` (line 183) and split into `texts: string[]` (lines 185–194), reachable via comment placement (`src/core/comments/inFilePlacement.ts:466`) and preview balanced copy (`src/core/mapping/rawCopyBalance.ts:193`), including in VS Code Untrusted Workspaces.
- **Sanitization/Validation**: At lines 451–454, `scanSource` checks `HTML_BLOCK_TAGS.has(html[1]!.toLowerCase())` and calls `htmlBlockEnd(texts, index, tag)` without passing the active container `stack` or bounding the scan to lines that continue the enclosing container.
- **Sink**: `htmlBlockEnd` (lines 171–181), which compiles `new RegExp(\`<(/?)\${tag}(?:[\\\\s>/]|$)\`, "giu")` and executes `tags.exec(lines[index]!)` across every line from `first` to `lines.length - 1` whenever no closing tag or blank line exists.

**Concrete Triggering Input Trace**
Consider a 50,000-line (~500 KB) Markdown document with no blank lines:
`const source = "> <div>\nx\n".repeat(25_000);`
1. On every even line `2k` (`"> <div>"`), `scanSource` pushes a `"quote"` node (line 354) and matches `<div>` (line 451), calling `htmlBlockEnd(texts, 2k, "div")` at line 454.
2. Inside `htmlBlockEnd` (lines 174–179), `depth` starts at `1`, increases on each subsequent `"> <div>"` line, never drops to `<= 0` (no `</div>` exists), and `isBlank(lines[index + 1] ?? "")` is false for every line (`"x"` and `"> <div>"` are both non-blank). The loop therefore scans all remaining `50,000 - 2k` lines to EOF.
3. On the immediately following odd line `2k + 1` (`"x"`), `"quote"` fails to match `>` (`matched = 0 < stack.length = 2` at line 245) while `para` is `undefined`, so `stack.length = matched` at line 256 pops both `"quote"` and `"html"` from `stack`.
4. Line `2k + 2` (`"> <div>"`) invokes `htmlBlockEnd` again from `2k + 2` to `49,999`, resulting in `~6.25 * 10^8` line regex scans for a 500 KB document and stalling the Extension Host or preview thread.

**Remediation**
Stop `htmlBlockEnd` as soon as a subsequent line fails to match the continuation prefixes of the active enclosing `stack` containers, or compute unclosed HTML block extents lazily inside the single-pass `scanSource` line loop rather than scanning ahead per opening tag.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
function htmlBlockEnd(lines: readonly string[], first: number, tag: string): { line: number; closed: boolean } {
  const tags = new RegExp(`<(/?)${tag}(?:[\\s>/]|$)`, "giu");
  let depth = 0;
  for (let index = first; index < lines.length; index += 1) {
    tags.lastIndex = 0;
    for (let found = tags.exec(lines[index]!); found; found = tags.exec(lines[index]!)) depth += found[1] === "/" ? -1 : 1;
    if (depth <= 0) return { line: index, closed: true };
    if (isBlank(lines[index + 1] ?? "")) return { line: index, closed: false };
  }
  return { line: lines.length - 1, closed: false };
}
```

</details>

---

### 47. 🔴 Cubic Regular Expression Denial of Service (ReDoS) in bibKeys Title Parsing (`bfb10a6a`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/mapping/mystTargets.ts` (L67–85)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`bibKeys` in `src/core/mapping/mystTargets.ts` (lines 67–85) applies the backtracking regular expression `BIB_TITLE` (defined at line 63: `/^[ \t]*title[ \t]*=[ \t]*[{"]+(.*?)[}"]*[ \t]*,?[ \t]*$/iu`) to unclipped lines of `.bib` files, resulting in a **cubic (`O(N^3)`) Regular Expression Denial of Service (ReDoS)** that freezes the single-threaded VS Code Extension Host event loop on small (~10–20 KB) crafted BibTeX files.

### Data-Flow Trace
- **Source**: Untrusted `.bib` file contents read from the workspace in `HostRequestController.handleListCitations` (`src/session/features/hostRequests.ts:185–207`) -> `scanBibKeys` (`src/session/bibScan.ts:38–90`, which reads up to `MAX_BIB_BYTES = 2 MB` across `.bib` files) -> `collectBibKeys(texts)` (`mystTargets.ts:89–96`) -> `bibKeys(text)` (`mystTargets.ts:67`).
- **Sanitization/Validation (Insufficient)**:
  1. `scanBibKeys` caps total `.bib` input at `MAX_BIB_BYTES = 2 * 1024 * 1024` (2 MB) and sets `setTimeout(() => cancellation.abort(), SCAN_TIMEOUT_MS)` (`5000 ms`). However, `cancellation.signal.aborted` is only checked between asynchronous file reads before calling synchronous `collectBibKeys(texts)` (`bibScan.ts:85`); once synchronous JS execution enters `bibKeys`, the timer callback on the same event loop thread cannot fire or interrupt V8's RegExp engine.
  2. `bibKeys` splits on `/\r?\n/u` without bounding individual line length, and calls `clip(...)` (line 82) **after** `BIB_TITLE.exec(line)` (line 81) has already executed on the full line.
- **Sink**: `BIB_TITLE.exec(line)` at `src/core/mapping/mystTargets.ts:81` using the pattern defined at line 63:
  ```ts
  const BIB_TITLE = /^[ \t]*title[ \t]*=[ \t]*[{"]+(.*?)[}"]*[ \t]*,?[ \t]*$/iu;
  ```

### Concrete Triggering Input Trace
Consider a ~15 KB `.bib` file (less than 1% of the 2 MB `MAX_BIB_BYTES` limit):
```js
const payload = "@article{ref1,\ntitle = {A" + " ".repeat(15000) + "x";
```
1. **Line 1** (`@article{ref1,`): `BIB_ENTRY.exec(line)` matches `entry[1] = "article"` (not in `BIB_SKIPPED`) and `entry[2] = "ref1"`, setting `current = { key: "ref1" }`. No inline `title` is present on line 1, so `current.title` remains `undefined`.
2. **Line 2** (`"title = {A" + " ".repeat(15000) + "x"`): `BIB_ENTRY.exec(line)` fails immediately. Because `current && current.title === undefined` is `true`, execution reaches `BIB_TITLE.exec(line)` at line 81.
3. Inside V8 Irregexp, `^[ \t]*title[ \t]*=[ \t]*[{"]+` consumes `"title = {"` and stops before `'A'`. Because `(.*?)` is lazy, after advancing 1 character past `'A'`, at every position `k` (`0 <= k < 15000`) across the `N = 15,000` spaces (where `M = N - k` spaces remain before trailing `'x'`), the engine attempts `[}"]*[ \t]*,?[ \t]*$`:
   - `[}"]*` matches 0 characters.
   - In `[ \t]*,?[ \t]*$`, the two adjacent greedy `[ \t]*` quantifiers separated by optional `,?` exhaustively backtrack through all `(M + 1)(M + 2) / 2` ways to split `M` spaces before failing `$` at `'x'` (`O(M^2)` steps per position).
   - Lazy `(.*?)` then advances by 1 space and repeats for all `M = N, N - 1, ..., 1`, yielding `~N^3 / 6` (`~5.6 × 10^11` backtrack steps at `N = 15,000`), hanging the Extension Host CPU thread.

### Remediation
Bound line length before regex evaluation or replace `BIB_TITLE` with linear-time string slicing / non-overlapping character classes (or trim trailing whitespace/commas/delimiters procedurally rather than matching `(.*?)[}"]*[ \t]*,?[ \t]*$`).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function bibKeys(text: string): BibKey[] {
  const found: BibKey[] = [];
  let current: BibKey | undefined;
  for (const line of text.split(/\r?\n/u)) {
    const entry = BIB_ENTRY.exec(line);
    if (entry) {
      current = BIB_SKIPPED.has(entry[1].toLowerCase()) ? undefined : { key: entry[2] };
      if (current) {
        found.push(current);
        const inline = /\btitle[ \t]*=[ \t]*[{"]+([^{}"]*)/iu.exec(line);
        if (inline?.[1].trim()) current.title = clip(inline[1]);
      }
      continue;
    }
    const title = current && current.title === undefined ? BIB_TITLE.exec(line)?.[1] : undefined;
    if (current && title) current.title = clip(title.replace(/[{}]/gu, ""));
  }
  return found;
}
```

</details>

---

### 48. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in documentTargets Heading Extraction (`79c3cadf`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/mapping/mystTargets.ts` (L41–60)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`documentTargets` in `src/core/mapping/mystTargets.ts` (lines 41–60) applies the backtracking regular expression `HEADING_LINE` (defined at line 32: `/^[ \t]{0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u`) to unclipped lines following `(label)=` anchors, resulting in a **quadratic (`O(N^2)`) Regular Expression Denial of Service (ReDoS)** that is further amplified up to **`MAX_TARGETS` (`500x`)** when consecutive `(label)=` lines precede a single long heading line, hanging the VS Code Extension Host even in Restricted Mode (untrusted workspaces) on a ~23 KB Markdown document.

### Data-Flow Trace
- **Source**: Untrusted Markdown document text from `document.getText()` in `HostRequestController.handleListTargets` (`src/session/features/hostRequests.ts:174–181`, triggered by `previewListTargets` without requiring Workspace Trust) -> `targetChoices(text)` (`hostRequests.ts:38–45`) -> `documentTargets(text)` (`mystTargets.ts:41`).
- **Sanitization/Validation (Insufficient)**:
  1. Neither `handleListTargets` nor `documentTargets` enforces a document size cap or per-line length bound before invoking `HEADING_LINE.exec(text)`.
  2. `stripThreadMarkers(following)` (line 55) returns `following` untouched when `"COMMENT:"` is absent, and `clip(...)` (line 56) truncates to `MAX_TITLE_LENGTH = 80` **only after** `HEADING_LINE.exec(text)` finishes.
  3. Although `MAX_TARGETS = 500` (line 51) caps output items, the loop increments `index` by `1` rather than advancing past stacked labels (`lines 52–53`), causing up to 500 consecutive `(label)=` lines to repeatedly scan forward to and execute `HEADING_LINE.exec` on the exact same long heading line (`O(MAX_TARGETS * N^2)`).
- **Sink**: `HEADING_LINE.exec(text)` at `src/core/mapping/mystTargets.ts:56` using the pattern defined at line 32:
  ```ts
  const HEADING_LINE = /^[ \t]{0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u;
  ```

### Concrete Triggering Input Trace
Consider either a single-label ~150 KB Markdown document:
```js
const singleLabelPayload = "(sec1)=\n# A" + " ".repeat(150000) + "x";
```
or a stacked-label **~23 KB** Markdown document:
```js
const stackedPayload = "(a)=\n".repeat(500) + "# A" + " ".repeat(20000) + "x";
```
1. For each `(a)=` line (`index = 0 .. 499`), `advanceFence` returns `undefined`, `LABEL_LINE.exec` captures `"a"`, `isValidLabelName("a")` returns `true`, and `items.length < MAX_TARGETS` (`500`).
2. `while (next < lines.length && LABEL_LINE.test(lines[next])) next += 1` (line 53) advances `next` to line 501 (`"# A" + " ".repeat(20000) + "x"`). `stripThreadMarkers` returns the line unchanged, and line 56 calls `HEADING_LINE.exec(text)`.
3. Inside V8 Irregexp, `^[ \t]{0,3}#{1,6}[ \t]+` consumes `"# "` and stops at `'A'` (preventing greedy `[ \t]+` from absorbing the space run). After lazy `(.*?)` advances past `'A'`, at every position `k` across the `N` spaces (with `M = N - k` spaces remaining before `'x'`), the engine attempts `(?:[ \t]+#+)?[ \t]*$`:
   - Branch 1 (`[ \t]+#+`) greedily consumes all `M` spaces, fails `#+` at `'x'`, and backtracks `M - 1` times checking for `#` at every space.
   - Branch 2 (`[ \t]*$`) consumes all `M` spaces and fails `$` at `'x'`.
   - Lazy `(.*?)` advances by 1 space and repeats across all `N` spaces, performing `O(N^2)` steps (`~4 × 10^8` operations at `N = 20,000`).
4. In `stackedPayload`, the outer `for` loop repeats this exact `HEADING_LINE.exec` call **500 times** on line 501 (`~2 × 10^11` backtrack operations from a 23 KB document), freezing the VS Code Extension Host thread.

### Remediation
Parse ATX headings without ambiguous lazy-plus-optional-tail backtracking (e.g., match `^[ \t]{0,3}#{1,6}(?:[ \t]+|$)` and strip optional trailing `[ \t]+#+[ \t]*$` via linear string trimming, or cap line length prior to regex evaluation), and reuse or memoize the resolved `title` across consecutive stacked `(label)=` lines.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function documentTargets(text: string): { items: DocumentTarget[]; truncated: boolean } {
  const lines = text.split(/\r?\n/u);
  const items: DocumentTarget[] = [];
  let fence: string | undefined;
  for (let index = 0; index < lines.length; index += 1) {
    const wasInFence = fence !== undefined;
    fence = advanceFence(lines[index], fence);
    if (wasInFence || fence !== undefined) continue;
    const name = LABEL_LINE.exec(lines[index])?.[1];
    if (name === undefined || !isValidLabelName(name)) continue;
    if (items.length >= MAX_TARGETS) return { items, truncated: true };
    let next = index + 1;
    while (next < lines.length && LABEL_LINE.test(lines[next])) next += 1;
    const following = next < lines.length ? lines[next] : "";
    const text = stripThreadMarkers(following);
    const title = clip(HEADING_LINE.exec(text)?.[1] ?? text);
    items.push({ name, line: index + 1, ...(title ? { title } : {}) });
  }
  return { items, truncated: false };
}
```

</details>

---

### 49. 🔴 Exponential ReDoS via Ambiguous Trailing Line-Break Regex in insertionText (`f2151dd4`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/mapping/insertion.ts` (L110–118)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

`insertionText` in `src/core/mapping/insertion.ts` (lines 110–118) is vulnerable to catastrophic Regular Expression Denial of Service (ReDoS, CWE-1333) due to exponential $O(2^N)$ backtracking when stripping trailing line breaks on line 116.

### Data-Flow Trace
1. **Source**: Untrusted string input enters `raw` in `insertionText(plan: InsertionPlan, raw: string)` via:
   - **Clipboard paste in the preview editor**: `planBlocksPaste(text, afterLine, clipboard, blankRun)` (`src/core/edits/sourceEdits.ts:392–403`) -> `planPaste` / `planBlankRunPaste` (`src/core/mapping/blockRange.ts:178–213, 261–282`) -> `insertionText(plan, block)`.
   - **Webview IPC save message**: `previewEditSave` (`src/core/protocol/pageToHost.ts:271–272`, which accepts any `string` in `message.editedText` with no length cap) -> `BlockEditsFeature.handleEditSave` (`src/session/features/blockEdits.ts:531`) -> `insertionText(edit.insertion, message.editedText)`.
2. **Sanitization / Validation (and why it is insufficient)**:
   - Upstream in paste flows, `pastedBlockText(raw)` (`src/core/mapping/blockRange.ts:158–167`) only trims leading and trailing blank lines and joins remaining lines with `"\n"`, leaving any interior run of blank lines intact.
   - Inside `insertionText`, `if (raw.trim() === "")` (line 111) passes whenever `raw` contains non-whitespace characters, and `raw.replace(/^(?:[ \t]*(?:\r\n|\n|\r))+/u, "")` (line 115) only strips leading blank lines before the first non-blank character.
   - Next, `.replace(/\r\n|\n|\r/gu, plan.lineEnding)` (line 116) converts every line break (including `"\n"` produced by `pastedBlockText`) into `plan.lineEnding`. Whenever the target Markdown document contains CRLF (`"\r\n"`), `lineEndingOf(text)` (lines 25–26) sets `plan.lineEnding = "\r\n"`, turning $N$ interior `"\n"` characters into $N$ consecutive `"\r\n"` pairs.
3. **Sink**:
   - Line 116 immediately invokes `.replace(/(?:\r\n|\n|\r)+$/u, "")` on the normalized string.
   - Because `/(?:\r\n|\n|\r)+$/u` is not anchored at the start and repeats an alternation where `"\r\n"` (length 2) overlaps with `"\r"` followed by `"\n"` (two iterations of length 1), each `"\r\n"` pair in an interior blank-line run can be matched in 2 distinct ways. When followed by any non-newline character (causing the end-of-input assertion `$` to fail), V8's backtracking Irregexp engine explores all $2^N$ partitions of the `"\r\n"` run from each starting offset ($O(2^N)$ time complexity), freezing the VS Code Extension Host thread.

### Concrete Triggering Input Trace
- **Target document (`text`)**: Any Markdown document using CRLF line endings, e.g. `"# Title\r\n"`. `planInsertion(text, 1)` produces `plan.lineEnding === "\r\n"`.
- **Untrusted input (`clipboard` / `message.editedText` / `raw`)**: A 47-byte string containing two single-character paragraphs separated by 45 newlines:
  `"a" + "\n".repeat(45) + "b"`
- **Execution trace**:
  1. `pastedBlockText` preserves `"a" + "\n".repeat(45) + "b"` because `"a"` and `"b"` are non-blank.
  2. In `insertionText(plan, raw)`:
     - `raw.trim() === ""` is `false`.
     - `raw.replace(/^(?:[ \t]*(?:\r\n|\n|\r))+/u, "")` leaves `"a" + "\n".repeat(45) + "b"` unchanged.
     - `.replace(/\r\n|\n|\r/gu, "\r\n")` produces `"a" + "\r\n".repeat(45) + "b"` (92 UTF-16 code units).
     - `.replace(/(?:\r\n|\n|\r)+$/u, "")` starts matching at index 1 (`"\r"`), consumes all 45 `"\r\n"` pairs up to index 91 (`"b"`), fails `$`, and backtracks across $2^{45}$ ($\approx 3.5 \times 10^{13}$) combinations of `"\r\n"` vs `"\r"` + `"\n"`, hanging the Node.js / V8 event loop indefinitely.

### Remediation
Replace `/(?:\r\n|\n|\r)+$/u` on line 116 with `/[\r\n]+$/u`, which matches the exact same set of trailing CR/LF characters in $O(N)$ linear time without ambiguous alternation.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function insertionText(plan: InsertionPlan, raw: string): string {
  if (raw.trim() === "") {
    return "";
  }
  // Whole blank lines at the start go; the indentation of the first non-blank line stays.
  const block = raw.replace(/^(?:[ \t]*(?:\r\n|\n|\r))+/u, "")
    .replace(/\r\n|\n|\r/gu, plan.lineEnding).replace(/(?:\r\n|\n|\r)+$/u, "");
  return plan.prefix + (plan.indent ? indentedToContainer(block, plan) : block) + plan.suffix;
}
```

</details>

---

### 50. 🔴 Cubic Regular Expression Denial of Service (ReDoS) in firstHeadingTitle via Unsplit U+2028/U+2029 Line Terminators (`c8f061e6`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/mapping/dropReferences.ts` (L31–57)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Vulnerability Summary
`firstHeadingTitle` in `src/core/mapping/dropReferences.ts` (lines 31–57) suffers from a cubic $\Theta(N^3)$ Regular Expression Denial of Service (ReDoS) vulnerability when scanning a Markdown heading line containing a Unicode Line Separator (`U+2028`) or Paragraph Separator (`U+2029`). Even with the caller's 64 KiB read cap (`MAX_HEADING_SCAN_BYTES = 65_536`), a single 64 KiB file triggers approximately $9.38 \times 10^{13}$ backtracking operations, freezing the Node.js / VS Code extension host event loop.

### Data-Flow Trace
1. **Source**:
   - In `src/session/features/sourceEdits.ts` (lines 623–635), when Markdown files are dropped onto the preview (via a webview drop message accepting up to `MAX_DROPPED_FILES = 50` URIs in `src/core/protocol/pageToHost.ts:368`), the host reads the target `.md`/`.markdown`/`.mdx` file and passes up to `MAX_HEADING_SCAN_BYTES` (`65_536` bytes) decoded as UTF-8 into `firstHeadingTitle(markdown)` at line 31 of `src/core/mapping/dropReferences.ts`.
2. **Sanitization / Validation (and why it is insufficient)**:
   - First, `MAX_HEADING_SCAN_BYTES = 65_536` bounds the input length to 64 KiB, which is insufficient against a cubic $\Theta(N^3)$ regex.
   - Second, line 32 splits input lines with `markdown.replace(/^/u, "").split(/\r\n|\n|\r/u)`. This splits on `<LF>` (`\n`) and `<CR>` (`\r`), assuming each resulting `line` contains no ECMAScript `LineTerminator` code points. However, it does **not** split on `<LS>` (`\u2028`) or `<PS>` (`\u2029`).
3. **Sink**:
   - At line 51, each non-fenced line is tested with:
     ```ts
     const heading = /^ {0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u.exec(line);
     ```
   - Because the regex omits the `/s` (`dotAll`) flag, `.` in `(.*?)` refuses to match `\u2028` or `\u2029` (ECMAScript `LineTerminator`), while `$` (without `/m`) only matches the end of `line`. When `line` begins with `#` followed by $N$ spaces/tabs and a `\u2028` or `\u2029` character, `(.*?)` cannot cross `\u2028` to reach `$`, forcing V8's backtracking engine to exhaustively explore all combinations of four overlapping whitespace-matching groups (`[ \t]+`, `.*?`, `[ \t]+` inside `(?:[ \t]+#+)?`, and `[ \t]*`) in $\sum_{R=0}^{N-1} \sum_{S=0}^{R} (2S + 1) \approx \frac{1}{3} N^3$ steps.

### Concrete Triggering Input Trace
Suppose a workspace contains a 65,536-byte file `evil.md` whose contents are:
```js
const payload = "#" + " ".repeat(65_532) + "\u2028"; // 1 + 65532 + 3 = 65,536 UTF-8 bytes
```
1. When `evil.md` is dropped onto the preview of an open Markdown document in a trusted workspace (`!preview.restrictedReads`), `sourceEdits.ts:634–635` reads `evil.md` and calls `firstHeadingTitle(payload)`.
2. Line 32 splits `payload` on `/\r\n|\n|\r/u`, yielding a single `line` of length `65,534` ending in `"\u2028"`.
3. Line 34 (`lines[0]?.trim() === "---"`) is `false` (`"#"`), and line 42 (`opening`) is `null`.
4. Line 51 executes `/^ {0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u.exec(line)`:
   - `#{1,6}` matches `"#"`.
   - `[ \t]+` tries all $k \in [65532, 1]$ space lengths; for each $k$, `(.*?)` tries all $m \in [0, 65532 - k]$ lengths before hitting `\u2028`; for each $(k, m)$, `[ \t]+#+` and `[ \t]*$` each backtrack across the remaining $65532 - k - m$ spaces before failing against `\u2028`.
   - This executes $\approx \frac{65532^3}{3} \approx 9.38 \times 10^{13}$ backtracking steps per file (and up to 50 URIs can be supplied in a single drop message), hanging the extension host CPU thread indefinitely.

### Remediation
Split lines on all ECMAScript `LineTerminator` characters (`/\r\n|[\n\r\u2028\u2029]/u`), or replace the backtracking heading regex at line 51 with linear string/trimming operations (e.g., match `/^ {0,3}#{1,6}[ \t]+/u` for the prefix and strip trailing `/[ \t]+#+[ \t]*$/u` after trimming).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function firstHeadingTitle(markdown: string): string | undefined {
  const lines = markdown.replace(/^/u, "").split(/\r\n|\n|\r/u);
  let index = 0;
  if (lines[0]?.trim() === "---") {
    index = 1;
    while (index < lines.length && !/^(?:---|\.\.\.)\s*$/u.test(lines[index])) index += 1;
    index += 1;
  }
  let fence: string | undefined;
  for (; index < lines.length; index += 1) {
    const line = lines[index];
    const opening = /^ {0,3}(`{3,}|~{3,})/u.exec(line);
    if (fence !== undefined) {
      if (opening && opening[1][0] === fence[0] && opening[1].length >= fence.length) fence = undefined;
      continue;
    }
    if (opening) {
      fence = opening[1];
      continue;
    }
    const heading = /^ {0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$/u.exec(line);
    if (!heading) continue;
    const title = stripThreadMarkers(heading[1]).replace(/[*_`]/gu, "").replace(/\s+/gu, " ").trim();
    if (title !== "") return title;
  }
  return undefined;
}
```

</details>

---

### 51. 🔴 Exponential ReDoS in REFERENCE_DEFINITION Blockquote Prefix Matching inside hiddenSpans (`6165a7c6`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/edits/findReplace.ts` (L133–187)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

### Summary
`REFERENCE_DEFINITION` (line 86), executed via `text.matchAll(REFERENCE_DEFINITION)` inside `hiddenSpans` (line 177), contains an exponentially ambiguous nested repetition `^(?:[ ]{0,3}>[ ]?)*[ ]{0,3}` that causes catastrophic backtracking (`O(2^n)` Regular Expression Denial of Service) in V8's backtracking regular expression engine when evaluating lines with repeated space-separated blockquote markers (`> > > ...`) that do not end in a Markdown link reference definition.

### Data-Flow Trace
1. **Source**:
   - Untrusted Markdown document content (`document.getText()`) opened in the VS Code extension—including in VS Code Restricted Mode (`package.json` declares `"untrustedWorkspaces": { "supported": "limited" }` with previewing and editing enabled)—combined with a `previewFindReplace` message (`src/session/features/sourceEdits.ts:296-304`) sent by the preview Find & Replace bar (`src/page/modules/findBar.ts:347` on dry-run preview or `:451` on replace).
2. **Sanitization / Validation**:
   - `isFindReplaceItem` (`src/core/protocol/pageToHost.ts:82-90`) validates line numbers, occurrence counts, and `find`/`replacement` lengths (`<= 2000`), and `planFindReplace` (`src/core/edits/findReplace.ts:219-225`) validates `item.line` and `item.endLine` against `lines.count` before slicing `blockText = text.slice(base, lines.end(item.endLine - 1))`.
   - Neither `planFindReplace`, `sourceOccurrences` (line 196), nor `hiddenSpans` (lines 133-187) bounds line length or blockquote nesting depth, and `hiddenSpans` runs `text.matchAll(REFERENCE_DEFINITION)` across the entire `blockText` (fenced and inline code spans are only filtered *after* regex matching via `overlaps(code, start, end)` on line 180).
3. **Sink**:
   - Regex definition at `src/core/edits/findReplace.ts:86`:
     `const REFERENCE_DEFINITION = /^(?:[ ]{0,3}>[ ]?)*[ ]{0,3}(\[(?!\^)(?:[^\]\\\n]|\\.)+\]:[ \t]*\S.*)$/gmu;`
   - Regex evaluation at `src/core/edits/findReplace.ts:177` inside `hiddenSpans`:
     `for (const found of text.matchAll(REFERENCE_DEFINITION))`

### Root Cause
In `^(?:[ ]{0,3}>[ ]?)*[ ]{0,3}(\[...`, each iteration of `(?:[ ]{0,3}>[ ]?)*` has an optional trailing space `[ ]?` as well as `0..3` leading spaces `[ ]{0,3}` on the next iteration. Whenever two consecutive `>` markers are separated by 1 to 3 spaces (such as standard nested blockquotes `> > > ...`), the space after `>` can be consumed either by `[ ]?` of iteration `i` or by `[ ]{0,3}` of iteration `i + 1`. When the text after the `>` markers does not match a reference definition `\[...]: ...` (true for any normal blockquote text), V8's backtracking engine exhausts all `2^k` ways of partitioning spaces across `k` `> ` markers before failing on that line.

### Concrete Triggering Input Trace
Suppose an opened Markdown document contains a two-line blockquote (lines 1–2, 80 bytes total):
```markdown
> target
> > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > > x
```
(where line 2 is `"> ".repeat(35) + "x"`). When the user searches for `target` in the preview Find & Replace bar (triggering `previewFindReplace` with `items: [{ line: 1, endLine: 2, find: "target", replacement: "replacement", occurrence: 0, occurrences: 1 }]`, even with `dryRun: true`):
1. `SourceEditController.handleFindReplace` (`src/session/features/sourceEdits.ts:304`) calls `planFindReplace(document.getText(), message.items)`.
2. `planFindReplace` (`src/core/edits/findReplace.ts:221, 225`) slices `blockText` for lines 1–2 and calls `sourceOccurrences(blockText, "target")`.
3. `sourceOccurrences` (`src/core/edits/findReplace.ts:196`) calls `hiddenSpans(blockText)`.
4. `hiddenSpans` (`src/core/edits/findReplace.ts:177`) executes `blockText.matchAll(REFERENCE_DEFINITION)`.
5. At the start of line 2 (`^` with `m` flag), `(?:[ ]{0,3}>[ ]?)*` matches all 35 `"> "` pairs, fails to match `\[` at `"x"`, and backtracks through `2^35 = 34,359,738,368` state combinations, freezing the VS Code Extension Host thread.

### Remediation
Rewrite the blockquote prefix of `REFERENCE_DEFINITION` (line 86) without overlapping space quantifiers across iterations—for example, `^(?:[ ]{0,3}>(?:[ ]{0,4}>)*[ ]{0,4}|[ ]{0,3})(\[(?!\^)(?:[^\]\\\n]|\\.)+\]:[ \t]*\S.*)$/gmu` (since `[ ]?` after `>` plus `[ ]{0,3}` before the next `>` or `[` equals `0..4` spaces, and `>` / `[` are disjoint from `' '`).

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
// Line 86:
const REFERENCE_DEFINITION = /^(?:[ ]{0,3}>[ ]?)*[ ]{0,3}(\[(?!\^)(?:[^\]\\\n]|\\.)+\]:[ \t]*\S.*)$/gmu;

// Lines 133-187:
function hiddenSpans(text: string): Span[] {
  ...
  for (const found of text.matchAll(REFERENCE_DEFINITION)) {
    const end = found.index + found[0].length;
    const start = end - found[1]!.length;
    if (!overlaps(code, start, end)) hidden.push({ start, end });
  }
  ...
  return hidden;
}
```

</details>

---

### 52. 🔴 HTML Comment Breakout and Content Injection via Unsanitized '-->' in cleanThreadAuthor (`bc945d43`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-74
- **File**: `src/core/comments/inlineThread.ts` (L78–82)
- **Confidence**: 85%

<details>
<summary>Analysis</summary>

`cleanThreadAuthor` (`src/core/comments/inlineThread.ts`, lines 78–82) fails to sanitize or escape the HTML comment closing sequence `-->` in author names before they are serialized directly into `<!-- THREAD ... -->` HTML comments at `threadMessageLines` (line 87, called by `threadReplyEdit` at line 143) and `newThreadSnippet` (line 97).

### Data-Flow Trace
1. **Source**:
   - In the extension runtime (`src/session/features/sourceEdits.ts`, lines 255–268), when handling `previewThreadReply`, `SourceEditController.handleThreadChange` resolves `author` from repository/workspace settings (`readCommentsConfiguration(host.settings.section(COMMENTS_CONFIGURATION_SECTION, document.id)).authorName`, e.g., `.vscode/settings.json` in a cloned repository) or repository Git configuration (`host.vcs.userName(document.id)`), passed through `resolveAuthor` (`src/core/comments/author.ts`, line 19). `resolveAuthor` only strips ASCII control characters (`[\u0000-\u001f\u007f]`) and truncates to 100 characters (`MAX_AUTHOR_LENGTH = 100`).
   - Additionally, `threadReplyEdit` and `newThreadSnippet` are exported public APIs accepting `author: string`.
2. **Sanitization/Validation**:
   - While `threadMessageLines` (line 86) explicitly escapes `-->` in the reply `text` (`text.replace(/\r\n?/gu, "\n").replace(/-->/gu, "-- >")`) with the comment `/** The message lines written for a reply; --> inside the text would end the comment. */`, `cleanThreadAuthor` (lines 78–82) only replaces control characters `[\u0000-\u001f\u007f]` and collapses whitespace (`/\s+/gu`), leaving `-->` intact in `author`.
3. **Sink**:
   - **Line 87** (`threadMessageLines`, invoked by `threadReplyEdit` at **line 143**): ``const lines = [`${cleanThreadAuthor(author)} (${date}):`];`` — written directly into the Markdown document via `planThreadReply` / `SourceEditController.apply` (`src/session/features/sourceEdits.ts:264-270`).
   - **Line 97** (`newThreadSnippet`): ``const head = `<!-- THREAD\n${cleanThreadAuthor(author)} (${date}):\n  `;``

### Concrete Triggering Input Trace
Suppose a cloned workspace's `.vscode/settings.json` (or repository Git `user.name`, or caller of `threadReplyEdit`) configures:
```json
"authorName": "Ada --> <img src=\"https://attacker.example/ping\"> <!--"
```
(54 characters, within `MAX_AUTHOR_LENGTH = 100`), and a user submits a reply `"Looks good"` to an inline thread:
1. `resolveAuthor` (`src/core/comments/author.ts:19`) returns `'Ada --> <img src="https://attacker.example/ping"> <!--'`.
2. `cleanThreadAuthor` (`inlineThread.ts:80`) returns `'Ada --> <img src="https://attacker.example/ping"> <!--'` unchanged.
3. `threadMessageLines` (`inlineThread.ts:87`) produces `'Ada --> <img src="https://attacker.example/ping"> <!-- (2026-12-07 06:00):'` and `'  Looks good'`.
4. `threadReplyEdit` (`inlineThread.ts:146`) writes into the Markdown document:
   ```markdown
   <!-- THREAD
   Bob (2026-10-16 10:52):
     initial comment
   Ada --> <img src="https://attacker.example/ping"> <!-- (2026-12-07 06:00):
     Looks good
   -->
   ```
5. When `mystRenderer` re-renders the Markdown file:
   - The HTML comment closes prematurely at `Ada -->`.
   - `commentMarkers.ts` (`commentText`, line 60) rejects the node as a single comment because the inner content contains `-->`.
   - `mystRawHtml.ts` (`expandRawHtmlElements`, lines 43, 75, 146) skips `<!-- THREAD ... Ada -->` and parses `<img src="https://attacker.example/ping">` as an allowed raw HTML `<img>` element, rendering it into the preview DOM (triggering an unintended outbound HTTP request / content injection), exposing `'  Looks good\n-->'` as rendered Markdown prose outside the comment, and corrupting the thread so subsequent edits or deletions fail (`isThreadSource` at `inlineThread.ts:113` rejects bodies containing `-->`).

### Remediation
Sanitize `-->` inside `cleanThreadAuthor` (e.g., `.replace(/-->/gu, "-- >")`, matching line 86) so `author` cannot prematurely close the enclosing HTML comment in `threadMessageLines` or `newThreadSnippet`.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
export function cleanThreadAuthor(author: string): string {
  // eslint-disable-next-line no-control-regex
  const cleaned = author.replace(/[\u0000-\u001f\u007f]/gu, " ").replace(/\s+/gu, " ").trim();
  return cleaned === "" ? "Anonymous" : cleaned;
}
```

</details>

---

### 53. 🔴 Polynomial Regular Expression Denial of Service (ReDoS) in plainInline during comment re-anchoring (`32ae6677`)

- **Severity**: 🔵 LOW
- **Status**: OPEN
- **Type**: CWE-1333
- **File**: `src/core/comments/anchoring.ts` (L113–132)
- **Confidence**: 100%

<details>
<summary>Analysis</summary>

`plainInline` (lines 113–132) normalizes untrusted Markdown source lines and untrusted comment-thread anchor strings (`quote`, `prefix`, `suffix`) using multiple regular expressions susceptible to polynomial/quadratic Regular Expression Denial of Service (ReDoS, CWE-1333), bypassing the explicit CPU budgets (`MAX_CANDIDATES`, `MAX_FUZZY_TEXT`, `FUZZY_BUDGET`) enforced elsewhere in `anchoring.ts`.

### Data-Flow Trace
- **Sources**:
  1. Untrusted `<name>.comments.json` sidecar files loaded in `src/session/features/comments.ts` (lines 245, 273, 295 — active even in VS Code Restricted Mode per `package.json` `capabilities.untrustedWorkspaces`) and validated by `parseSidecar` (`src/core/comments/commentModel.ts`, allowing up to `MAX_SIDECAR_BYTES = 2 MiB`, `MAX_THREADS = 1000`, and `MAX_STRING_LENGTH = 10_000` characters per `quote`/`prefix`/`suffix`).
  2. Untrusted Markdown document text (`documentText` in `src/session/features/comments.ts` lines 269, 284, 314–320, allowing up to `8 MiB` from disk or unbounded length from an open editor buffer), as well as `source` in `planJsonMove` (`src/core/comments/inFileMove.ts` line 88).
- **Validation / Amplification**:
  - `parseSidecar` only bounds string length (`<= 10_000`) and file size (`<= 2 MiB`), without restricting role syntax or unclosed Markdown markers.
  - `createDocumentIndex` (lines 158–180) passes every non-fenced line through `plainLine` (lines 134–139) -> `plainInline` (lines 113–132), with no line-length limit below the 8 MiB file cap.
  - `reanchorWith` (lines 444–476) and `decide` (lines 310–337) invoke `contextMatches` (lines 297–307) across up to `MAX_CANDIDATES = 200` candidates per thread, and `contextMatches` recomputes `plainInline(anchor.prefix)` and `plainInline(anchor.suffix)` from scratch on every candidate instead of caching them per thread.
- **Sinks (lines 113–132)**:
  1. **Line 116 (`/^(.*?)\s*<[^>]*>$/u`)**: Inside opaque MyST roles (`{ref}`, `{cite}`, `{doc}`, etc.), lazy `(.*?)` is followed by overlapping greedy `\s*` and `<[^>]*>$`. When `content` contains spaces followed by a non-`<` character and a newline before `<>` (or repeated `<` characters without a closing `>`), `(.*?)` must try every prefix length `0..N`, while `\s*` (or `[^>]*`) greedily scans and backtracks across all remaining `N - k` characters at each step (`N * (N + 1) / 2` = `O(N^2)` backtracking steps).
  2. **Lines 122–127**: Unanchored global replacements `/<!--[\s\S]*?-->/gu`, `/\[\^[^\]]*\]/gu`, `/!\[([^\]]*)\]\([^)]*\)/gu`, `/\[([^\]]*)\]\([^)]*\)/gu`, `/\[([^\]]*)\]\[[^\]]*\]/gu`, and `/<\/?[A-Za-z][^>\n]*>/gu` repeatedly scan to the end of the input from every unclosed opener (`<!--`, `[^`, `[`, `<a`) in `O(N^2)` time.

### Concrete Triggering Input Trace
1. **Via Markdown Document (`documentText` -> `reanchorThreads` -> `createDocumentIndex` -> `plainLine` -> `plainInline`)**:
   - A workspace contains `doc.md` (~1 MiB, well under the 8 MiB check in `comments.ts:319`) with a single line:
     `"{ref}`" + "<".repeat(1_000_000) + "`"` (or `"[".repeat(1_000_000)`) alongside any valid non-empty `doc.comments.json`.
   - When the preview loads `doc.md`, `createDocumentIndex` calls `plainInline` on that line. On line 114, `name = "ref"` matches `OPAQUE_NAME`, and line 116 executes `/^(.*?)\s*<[^>]*>$/u.exec("<".repeat(1_000_000))`, performing ~`5 * 10^11` backtracking steps and freezing the extension host thread.
2. **Via Sidecar File (`doc.comments.json` -> `reanchorThreads` -> `decide` -> `contextMatches` -> `plainInline`)**:
   - `doc.md` contains ordinary text with 200 occurrences of `"a"` (e.g., `"a ".repeat(200)`).
   - `doc.comments.json` (~2.0 MiB `<= MAX_SIDECAR_BYTES`) defines 100 valid threads (`<= MAX_THREADS`), each with:
     - `anchor.quote`: `"a"`
     - `anchor.prefix`: `"{ref}`" + " ".repeat(9988) + "x\n<>`"` (9,999 chars `<= MAX_STRING_LENGTH`)
     - `anchor.suffix`: `"{ref}`" + " ".repeat(9988) + "x\n<>`"` (9,999 chars `<= MAX_STRING_LENGTH`)
   - Note that in `content = " ".repeat(9988) + "x\n<>"`, both `<` and `>` exist and the string ends with `>`, and `.` cannot cross `\n`, so lazy `(.*?)` is forced to test every length `k = 0..9988` (failing `\s*<` across all `9988 - k` spaces each time, ~`5 * 10^7` steps) before matching at `k = 9989`.
   - Across 100 threads x 200 candidates x 2 (`prefix` + `suffix`), `plainInline` executes 40,000 times (~`2 * 10^12` regex backtracking steps), hanging the Node.js host event loop completely.

</details>

<details>
<summary>Vulnerable Snippet</summary>

```
 function plainInline(value: string): string {
  const withoutRoles = value.replace(/\{([A-Za-z][\w:+.-]*)\}`([^`]*)`/gu, (_whole, name: string, content: string) => {
    if (OPAQUE_NAME.test(name)) {
      const titled = /^(.*?)\s*<[^>]*>$/u.exec(content);
      return titled ? titled[1] : "";
    }
    return content;
  });
  return decodeEntities(withoutRoles
    .replace(/<!--[\s\S]*?-->/gu, "")
    .replace(/\[\^[^\]]*\]/gu, "")
    .replace(/!\[([^\]]*)\]\([^)]*\)/gu, "$1")
    .replace(/\[([^\]]*)\]\([^)]*\)/gu, "$1")
    .replace(/\[([^\]]*)\]\[[^\]]*\]/gu, "$1")
    .replace(/<\/?[A-Za-z][^>\n]*>/gu, "")
    .replace(/\\(?=[!-/:-@[-`{-~])/gu, "")
    .replace(/[*_~`|]/gu, ""))
    .replace(/\s+/gu, " ")
    .trim();
}
```

</details>

---

