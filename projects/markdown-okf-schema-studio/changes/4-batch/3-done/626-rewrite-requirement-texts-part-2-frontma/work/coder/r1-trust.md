# Round 1, scope trust

Scope: `requirements/tiers/strs/trust/` (7 StRS) and `requirements/tiers/swrs/trust/` (22 SwRS, 25 with the 3 new ones from splits).
Rules applied: spec sections 1 to 4. Nothing committed. `just requirements-update`, `just check` and `requirements/tiers/log.md` left to the Driver.

## Where the merged guidelines win over the spec

None found in the points I applied: the guidelines and the spec agree on title (70 characters, third person), statement (EARS, one SHALL, 60 words), the section order and the markers. One practical choice: `okfreq new` scaffolds a template with `Scenario:` headings and a Rationale-free body; I replaced the template by the final form, as the spec asks.

## Splits

Every SwRS was read for splitting. Reasons for the 19 that stay whole are in the second table.

| Original | Decision | Scenarios moved | New id | relates_to pair | Markers |
| --- | --- | --- | --- | --- | --- |
| SwRS-TRUST-005 | split | S3 (an attribute value or a comment cannot carry markup out) becomes S1 (boundary) | SwRS-TRUST-023 "The host insertions keep their place in the page" (derives StRS-TRUST-003) | 005 <-> 023, both directions | `@tests_req 005#S3` x4 (`test/security/trustReq.pageBuild.requirements.test.ts` lines 361, 368, 379, 396) rewritten to `023#S1`. `@implements_req` on `injectAccessibilityStyles` (`src/session/webview.ts`) and `injectRuntimeTags` (`src/session/webviewScripts.ts`) rewritten to 023. 005 keeps S1, S2 and its two other implements markers. |
| SwRS-TRUST-010 | split | S5 (recorded on the record of the page) becomes S1 (nominal), S6 (not shown to the reader) becomes S2 (refusal) | SwRS-TRUST-024 "The sanitizer records each removal without alerting the reader" (derives StRS-TRUST-003) | 010 <-> 024, both directions | `@tests_req 010#S5` in `test/session/readOnlyImagesSession.test.ts` -> `024#S1`; `@tests_req 010#S6` in `test/host/trustReq.requirements.test.ts` -> `024#S2`; `@implements_req` of `updatePreview` (`src/session/features/rendering.ts`) rewritten to 024. 010 keeps S1 to S4 and its three other implements markers. |
| SwRS-TRUST-012 | split | S2 (message from another window or frame) becomes S1 (refusal) | SwRS-TRUST-025 "The page drops window messages from a foreign sender" (derives StRS-TRUST-004) | 012 <-> 025, both directions | `@tests_req 012#S2` (`test/page/hostMessages.test.ts:67`) -> `025#S1`; `@implements_req` of `createVsCodeTransport` (`src/page/hostTransport.ts`) -> 025. 012 keeps S1, S3 to S6 (id S2 is not reused) and its 7 implements markers in `hostToPage.ts`. |

Other citations followed: StRS-TRUST-003 Main path (step 3 cites 023; `derived_by` lists 023 and 024), StRS-TRUST-004 Main path S2 (new first step cites 025, steps renumbered; `derived_by` lists 025), `docs/security-evidence.md` (023 and 024 added next to 005 and 010). The citations of 012 in other scopes (EDIT, PREVIEW, REVIEW, WORK, DIAG) mean the host message acceptance rule, which stays in 012: not changed. 005 and 010 are cited nowhere else outside history files.

The `implemented_in_files` and `tested_in_files` lists of 005, 010, 012 and of the three new SwRS were edited by hand to match the new markers; `just requirements-update` will confirm them.

## SwRS read, "split" or "one behaviour"

| SwRS | Decision | Reason |
| --- | --- | --- |
| 001 | one behaviour | Editable affordances kept on and reads narrowed are one rule; S3 (features off) and S5 (manifest) are cases of it. |
| 002 | one behaviour | The dot-directory and broad-folder clauses are boundaries (S3, S4) of one read rule; the second SHALL became scenarios. |
| 003 | one behaviour | Handle as trusted; refusal causes are S4 and S5. |
| 004 | one behaviour | The set of roots the webview may load from; the pending and status pages are cases (S6). |
| 005 | split | Script removal versus where the host insertions sit: two behaviours (the second SHALL NOT). |
| 006 | one behaviour | One policy; its directives are the S2 table. |
| 007 | one behaviour | Nonce lifecycle; patch and record cases are S4, S5. |
| 008 | one behaviour | One resolution rule with refusal scenarios. |
| 009 | one behaviour | One allow-list sanitizer; deep nesting (S7) is a boundary. |
| 010 | split | Rewriting links versus recording each removal: two behaviours. |
| 011 | one behaviour | Registered type and envelope; S2 to S6 are cases. |
| 012 | split | Window message sender check versus host message validation: two behaviours (three SHALLs). |
| 013 | one behaviour | One gate; five gate kinds and stale answers are scenarios. |
| 014 | one behaviour | One negative rule. |
| 015 | one behaviour | One key bound. |
| 016 | one behaviour | One answer-once rule with ten scenarios. |
| 017 | one behaviour | Images of the folders. |
| 018 | one behaviour | Standalone page; scope doubt below. |
| 019 | one behaviour | Parent frame transport; scope doubt below. |
| 020 | one behaviour | Three settings and the root confinement are one rule (repository values do not widen anything). |
| 021 | one behaviour | One network rule. |
| 022 | one behaviour | Chunked equals whole; the cache check (S2) and the fallback (S3) are cases. |

## Clauses that left a statement

Statements where the old Normative text and `description` differed were made equal. Where each extra clause went:

- StRS-001: the list of edits (edit mode, block, table, frontmatter, checkboxes, comments, image paste) to Rationale.
- SwRS-001: the affordance list, "trust never makes read-only" and "a feature that needs trust stays disabled" to Verification notes (Criteria).
- SwRS-002: the images sentence to Criteria (points to 017).
- SwRS-003: the refusal causes and "A refusal names its real cause and changes nothing" to Criteria.
- SwRS-004: the roots in parentheses to Criteria.
- SwRS-005: "The scripts of the preview itself are added by the host" to Criteria; the insertions clause to new SwRS-023.
- SwRS-006, 007, 008, 009, 010, 011, 013, 015, 017, 020, 022: directive list, nonce size, decoding rule, element and attribute lists, depth bound, envelope fields, gate list and message texts, message name, image extensions, setting keys, cache rule to Criteria. Titles and statements carry none of them.
- SwRS-010: the record of removals to new SwRS-024; SwRS-012: the window sender check to new SwRS-025.
- StRS-003: "no script of an untrusted workspace document runs" to Rationale; StRS-002: "for a file outside every workspace folder, its own folder" to Rationale.

## Lists

- Uncovered scenarios: none. The trace shows a test marker for every scenario of 014, 023, 024, 025 and every kept scenario of 005, 010, 012. SwRS-014 gained scenario ids S1 and S2 (it had headings without ids); its single `@tests_req` without a fragment became `#S1` and a `@tests_req 014#S2` was added on the scanner test (`test/security/userFacingText.test.ts`). That is one marker more than the base (377 to 378); `just check-markers` passes.
- Meaning corrected: none. StRS-007 (approved) is the only text whose first word changed from "The extension" to "Markdown OKF Studio"; no meaning change.
- Known issues: the three existing sections stay unchanged in 004 (include in Restricted Mode doc mismatch), 006 (wildcard in the VS Code webview source) and 013 (PlantUML include request allowed in Restricted Mode). No new one.
- Requirements in the wrong scope (moved by nobody, for the Driver or a later CR):
  - SwRS-TRUST-018 (standalone page, inline bundles) and SwRS-TRUST-019 (framed page, parent frame): embed scope.
  - StRS-TRUST-006 (actor maintainer, derives only delivery SwRS DELIV-014, 015, 030 to 034): delivery scope. The actor stays "maintainer", which the glossary allows in delivery only.
  - StRS-TRUST-005 path S2 (the icon, SwRS-DELIV-029) and SwRS-TRUST-014 (scan of source string literals): possibly delivery.

## Approved StRS changed (form only)

StRS-MDOKFSTUDIO-TRUST-007, old StRS-TRUST-015. `approved_by` stays gaetan@xeberon.net; `approved_at` and `verified.at` set to the time of this round with a UTC offset (the owner must re-approve the form).

| | Title | Statement | Need |
| --- | --- | --- | --- |
| Old | The extension collects no data and makes no network call of its own | The extension SHALL collect no data and make no network call of its own. | As a user, I rely on the extension to collect no data and make no network call of its own, so that what I write stays on my machine. |
| New | A user's writing stays local, with no data collected or sent | Markdown OKF Studio SHALL collect no data and make no network call of its own. | A user needs the extension to collect no data and make no network call of its own, so that what the user writes stays on the machine. |

I also added a Use case diagram section (a small flowchart) since the other StRS have one; it does not change the meaning.

## Marker counts, before and after (grep of src, test, scripts; lines)

| Requirement | `@implements_req` | `@tests_req` |
| --- | --- | --- |
| TRUST-005 | 4 -> 2 | 6 -> 2 |
| TRUST-010 | 4 -> 3 | 6 -> 4 |
| TRUST-012 | 8 -> 7 | 16 -> 15 |
| TRUST-014 | 0 -> 0 | 1 -> 2 |
| TRUST-023 (new) | 0 -> 2 | 0 -> 4 |
| TRUST-024 (new) | 0 -> 1 | 0 -> 2 |
| TRUST-025 (new) | 0 -> 1 | 0 -> 1 |
| every other trust SwRS | unchanged | unchanged |
| `@accepts_req` StRS-TRUST-001 to 004 | unchanged (5 lines) | |

Total lines on trust ids: 377 -> 378.

## Gates

- `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`, filtered to `/trust/`: 0 warnings (the full run still shows the warnings of the other scopes).
- `just check-markers`: pass.
- `uv run --no-sync --group requirements okfreq validate --check-links --project-root .`: 0 errors (41 warnings, all "Broken cross-link" on text in other scopes, present before).
- Evidence 2 searches (scratch/trust-check.py): description starts with When/Where or "Markdown OKF Studio SHALL"; no backtick, `markdownOkfSchemaStudio.`, `data-` or camel-case message name in a title or description; StRS user_need form "A <actor> needs ... so that" with no first person; scenario headings `Scenario S<n> (<kind>)` with ids equal to the `scenarios:` list; section order; title equals heading; description equals Normative text. Zero problems in trust; the one remaining hit is the literal `<!--` inside a scenario of SwRS-018.

## Checklist

- [x] 7 StRS and 22 SwRS rewritten (title, statement, need, section order): done
- [x] Splits 005, 010, 012 with scenarios, relates_to both ways, markers: done
- [x] Citations of split ids (StRS paths, docs): done
- [x] Approved StRS-007 form changed and listed: done
- [x] Wording, markers, validate gates: done
- [ ] `just requirements-update`, log entry, Links regeneration (other files still show old titles in their generated Links): open: Driver's later round
- [ ] Wrong-scope moves (018, 019, StRS-006): open: not done, left for the Driver

## Old and new titles and statements

#### StRS-TRUST-001

| | Title | Statement |
| --- | --- | --- |
| Old | A document opens editable whatever the trust, with narrow reads outside a trusted folder | When a reader previews a document in an untrusted workspace or a file outside every workspace folder, the Studio SHALL keep the document editable exactly as in a trusted workspace, and narrow only what the preview reads, while features that need trust stay off with their reason. |
| New | A writer edits a document in any workspace, trusted or not | When a writer opens a document in an untrusted workspace or from outside every workspace folder, Markdown OKF Studio SHALL keep the document editable as in a trusted workspace, narrow only what the preview reads, and give the reason where a feature that needs trust is off. |

#### StRS-TRUST-002

| | Title | Statement |
| --- | --- | --- |
| Old | Local files load only from the allowed folders | When a reader previews a document and it refers to a local image, media file or script, the Studio SHALL load it only from the folders the preview may read, whatever the spelling of the path, which for a file outside every workspace folder is its own folder and nothing else. |
| New | A reader sees local images and media only from allowed folders | When a reader previews a document that refers to a local image, media file or script, Markdown OKF Studio SHALL load it only from the folders the preview may read, whatever the spelling of its path. |

#### StRS-TRUST-003

| | Title | Statement |
| --- | --- | --- |
| Old | The preview runs no foreign code and unsafe HTML is made inert | When a reader previews any document, the Studio SHALL keep the preview page from running scripts the Studio did not write, from loading anything from the network and from reading files outside the allowed folders, running no script that an untrusted workspace document carries and removing or neutralising unsafe raw HTML before the page shows it. |
| New | A reader or reviewer previews any document without running its code | When a reader previews any document, Markdown OKF Studio SHALL keep its page from running foreign scripts, loading from the network or reading files outside the allowed folders, and show unsafe raw HTML only once it is removed or neutralised. |

#### StRS-TRUST-004

| | Title | Statement |
| --- | --- | --- |
| Old | What the page and the host exchange is checked and never applied to another version | When the preview page asks the extension to do something or the extension sends an answer to the page, the Studio SHALL check the request before anything changes, leave the page unchanged for an answer meant for another document or an older page, and never apply a message about an older render to a newer one. |
| New | A writer sees only checked, current page and host messages applied | When the preview page and the extension host exchange a message, Markdown OKF Studio SHALL check a request before anything changes and apply no message to another document or to a render other than the one it was made for. |

#### StRS-TRUST-005

| | Title | Statement |
| --- | --- | --- |
| Old | Visible text and the icon speak of the product | When the Studio shows a text to the reader or appears in the Extensions view, the Studio SHALL speak of the product, never naming its internal build tool and showing its own icon. |
| New | A reader sees text and an icon that speak of the product | When a reader reads a text of the preview or looks for the extension in the Extensions view, Markdown OKF Studio SHALL speak of the product, never name its internal build tool, and show its own icon. |

#### StRS-TRUST-006

| | Title | Statement |
| --- | --- | --- |
| Old | The extension is built from pinned dependencies and ships what it loads | When a maintainer installs, builds and packages the Studio, the Studio SHALL be built from pinned, official dependencies and keep in its package the bundles the preview loads. |
| New | A maintainer builds the extension from pinned dependencies | When a maintainer installs, builds and packages the extension, Markdown OKF Studio SHALL be built from pinned, official dependencies and keep in its package the bundles the preview loads. |

#### StRS-TRUST-007

| | Title | Statement |
| --- | --- | --- |
| Old | The extension collects no data and makes no network call of its own | The extension SHALL collect no data and make no network call of its own. |
| New | A user's writing stays local, with no data collected or sent | Markdown OKF Studio SHALL collect no data and make no network call of its own. |

#### SwRS-TRUST-001

| | Title | Statement |
| --- | --- | --- |
| Old | A document is editable whatever the trust; only its reads are restricted | When a preview is created for a document that lies in no workspace folder, or while the workspace is untrusted, the extension SHALL keep every editing affordance on, as in a trusted workspace, and narrow only what the preview reads. |
| New | A document stays editable in any workspace; only its reads narrow | When a preview is created for a document outside every workspace folder or in an untrusted workspace, Markdown OKF Studio SHALL keep every editing affordance on, as in a trusted workspace, and narrow only what the preview reads. |

#### SwRS-TRUST-002

| | Title | Statement |
| --- | --- | --- |
| Old | A preview with restricted reads reads includes and resources from the folder of its document only, and no home folder or dot-directory | When a preview has restricted reads (no workspace folder, or Restricted Mode; editing is not affected), the extension SHALL refuse every include and resource whose path lies below a dot-segment, and SHALL read includes and resources other than images from the folder of the document only, and none of them when that folder is the home folder of the user, a folder that contains it or a file-system root, showing the reason as a diagnostic. |
| New | A restricted-reads preview reads includes from its own folder only | When a preview has restricted reads, Markdown OKF Studio SHALL read includes and resources other than images from the folder of the document only, refusing any path below a dot-directory and reading nothing when that folder is broad, and show the reason as a diagnostic. |

#### SwRS-TRUST-003

| | Title | Statement |
| --- | --- | --- |
| Old | The host handles the page messages of every preview, whatever the trust | When the host receives a page message from a preview, the extension SHALL handle it as for a trusted workspace, whether the preview belongs to a trusted workspace, to Restricted Mode or to a standalone file, and SHALL refuse a write request only for a reason that does not depend on trust (an older render, an open edit, a document that is not a saved file, a file VS Code holds read-only, a malformed request) or because it needs a read that Restricted Mode narrows (the citation list). A refusal names its real cause and changes nothing. |
| New | The host handles page messages the same whatever the trust | When the host receives a page message from a preview, it SHALL handle it as for a trusted workspace, whether the preview belongs to one, to Restricted Mode or to a standalone file, refusing a write only for a cause other than trust. |

#### SwRS-TRUST-004

| | Title | Statement |
| --- | --- | --- |
| Old | A page loads local files only from its resource roots | When the extension shows a document, it SHALL allow the webview to load local files only from the resource root of the preview (the folder of the document for a preview with restricted reads, which also loads the images of the workspace folder that holds it, unless that folder is broad; the workspace folder for a preview with full reads) and from the bundle folder of the extension, and no local file for the pending page that clears the content and for the missing-source page. |
| New | A page loads local files only from its resource roots | When Markdown OKF Studio shows a document, it SHALL allow the webview to load local files only from the resource root of the preview and from the bundle folder of the extension, and none for the pending page and the missing-source page. |

#### SwRS-TRUST-005

| | Title | Statement |
| --- | --- | --- |
| Old | No script of a document reaches the preview | When the extension builds the page of a document, it SHALL have the sanitizer remove every script element of the document, inline or with a source, in every preview mode, and never keep a nonce attribute written by the document. |
| New | No script of a document reaches the preview | When Markdown OKF Studio builds the page of a document, it SHALL have the sanitizer remove every script element of the document, inline or with a source, in every preview mode, and never keep a nonce attribute written by the document. |

#### SwRS-TRUST-006

| | Title | Statement |
| --- | --- | --- |
| Old | Every page carries a deny-by-default content security policy | When the extension builds the policy of a page, it SHALL set its default source to none and open only the named kinds of source of the policy table (scripts with the page nonce alone, styles from the webview source or with the page nonce, images from the webview source and data URIs, fonts and media from the webview source), set connect, frame, object and worker sources, the base address and form action to none, put no bare wildcard source, unsafe-inline or unsafe-eval in it, and place it as the first meta of the head in place of any policy of the document. |
| New | Every page carries a deny-by-default content security policy | When Markdown OKF Studio builds a page, it SHALL give it a deny-by-default content security policy that opens only the named kinds of source, allows no wildcard, unsafe-inline or unsafe-eval source, and replaces any policy of the document. |

#### SwRS-TRUST-007

| | Title | Statement |
| --- | --- | --- |
| Old | Each page gets a fresh nonce that every extension script and style carries | When the extension builds a page, it SHALL draw a nonce of 18 random bytes encoded as base64url for every page it builds, give it to every script and style element it writes except the inert JSON element of the boot context, keep the nonce of the loaded page when it applies a render as a content patch, and replace the nonce of a patched record by a fresh one before it loads the record as a new document. |
| New | Each page gets a fresh nonce on every script and style it writes | When Markdown OKF Studio builds a page, it SHALL draw a fresh nonce for it, give it to every script and style element it writes except the inert boot context, keep it on a content patch, and replace it before a patched record loads as a new document. |

#### SwRS-TRUST-008

| | Title | Statement |
| --- | --- | --- |
| Old | A resource reference resolves only to an existing file inside a root | When the extension resolves a resource reference of a page, it SHALL give the page the webview address of the file only if the reference is a relative path that decodes safely, names an existing regular file whose real path lies inside the folder of the document or the resource root of the preview, and otherwise refuse it with the code of the failed check and remove the attribute that held it. |
| New | A resource reference resolves only to an existing file inside a root | When Markdown OKF Studio resolves a resource reference of a page, it SHALL give the page the webview address of the file only if the reference is a safe relative path to an existing regular file inside an allowed root, and otherwise refuse it and remove the attribute. |

#### SwRS-TRUST-009

| | Title | Statement |
| --- | --- | --- |
| Old | The sanitizer removes active content and keeps the rest | When the sanitizer processes a page, it SHALL remove every embed, foreignObject, form, iframe, object and style element, every meta element whose http-equiv is refresh, and every attribute whose name starts with on or is srcdoc or style (except the style of a span and the table style attribute that other rules handle), give an img without an alt attribute an empty alt, and remove every element and attribute that is not on its list of supported ones, in time linear in the size of the page, and cut content nested deeper than 256 levels with a visible marker. |
| New | The sanitizer removes active content and keeps the rest | When Markdown OKF Studio sanitizes a page, it SHALL remove every active element and attribute and everything outside the allow-list, give an image without alternative text an empty one, and cut over-deep nesting with a visible marker, in time linear in the page size. |

#### SwRS-TRUST-010

| | Title | Statement |
| --- | --- | --- |
| Old | The sanitizer rewrites links and records each removal | When the sanitizer finds a link in a page, it SHALL keep an anchor or an http, https or mailto address as the href, turn a relative or wiki request into the href # that the host routes from data-sphinx-preview-navigation, remove the address of a blocked request (and name the reason in its title when it has none), remove a linked stylesheet (recording the diagnostic that it is ignored when the file is inside the roots), and record each removal or rewrite as a diagnostic with a code, a message and the value on the record of the page, without showing it in the status area of the preview. |
| New | The sanitizer keeps safe links and routes or removes the others | When Markdown OKF Studio sanitizes a link, it SHALL keep an anchor or an http, https or mailto address, route a relative or wiki request through the host, and remove the address of a blocked request and any linked stylesheet. |

#### SwRS-TRUST-011

| | Title | Statement |
| --- | --- | --- |
| Old | Every page message has a registered type and a valid envelope before any handler runs | When the host receives a value from the page, it SHALL hand it to a handler only if it is an object whose type is an own key of the table of registered message types and whose envelope fields (documentId, revision, requestId and the shared optional fields) are of their kind and within their bounds, ignoring any other value without a visible change. |
| New | A page message needs a registered type and a valid envelope | When the host receives a value from the page, it SHALL hand it to a handler only if its type is registered and its envelope fields are of their kind and within their bounds, ignoring any other value without a visible change. |

#### SwRS-TRUST-012

| | Title | Statement |
| --- | --- | --- |
| Old | The page accepts only registered host messages addressed to its render | When the page receives a window message event, it SHALL hand its value to the host message filter only if the event comes from the frame that hosts the page, from another frame with the page's own origin that is not the window that opened it, from the page's own window with its own origin, or is dispatched inside the page without a sender; a message posted by any other window or frame SHALL be dropped. When the page receives a value from the host, it SHALL treat it as a host message only if it is an object whose type is an own key of the table of host message rules and it is addressed to the page by that rule, which names the document, revision and request of the render the page shows, or the document alone, or no render identity but an identifier of its own, and whose payload is within the bounds of its type (table of the payload checks). |
| New | The page accepts only registered host messages for its render | When the page receives a value from the host, it SHALL treat it as a host message only if its type is registered, the rule of its type addresses it to the render or document the page shows, and its payload is within the bounds of its type. |

#### SwRS-TRUST-013

| | Title | Statement |
| --- | --- | --- |
| Old | A page message is matched to the shown render or document by the gate of its type | When a page message reaches the host, the extension SHALL pass it only to the handler of its type after it matches the render or document the host holds by the gate of that type (render, comment, document, own-id or page-state), drop a message that fails the gate without an answer, and answer a write whose document is newer than the render with "The preview is out of date. Try again once it has refreshed." or a reopen hint. |
| New | A page message reaches its handler only if the gate of its type passes | When a page message reaches the host, it SHALL pass it to the handler of its type only after the render or document it names matches the one the host holds, dropping a failed message without an answer and answering a stale write as out of date. |

#### SwRS-TRUST-014

| | Title | Statement |
| --- | --- | --- |
| Old | Visible text speaks of the product, not of its build tool | When the extension shows a text to the reader, it SHALL NOT mention Sphinx. |
| New | Visible text speaks of the product, not of its build tool | When Markdown OKF Studio shows a text to the reader, it SHALL NOT mention Sphinx. |

#### SwRS-TRUST-015

| | Title | Statement |
| --- | --- | --- |
| Old | The warning banner close message has a bounded key | When the host receives previewWarningBannerClosed, it SHALL accept it only if its key has at most 32 characters and is made of lower-case letters and digits, a hyphen and eight hexadecimal digits. |
| New | The host accepts a warning banner close with a bounded key only | When the host receives the close of a warning banner, it SHALL accept it only if its key has at most 32 characters, made of lower-case letters and digits, a hyphen and eight hexadecimal digits. |

#### SwRS-TRUST-016

| | Title | Statement |
| --- | --- | --- |
| Old | Every page request is answered once by its id and result type, or ends with a readable error | When the page sends a request to the host, the extension SHALL answer it once with the matching result or end it with a readable error after its timeout. |
| New | Every page request is answered once or ends with a readable error | When the page sends a request to the host, Markdown OKF Studio SHALL answer it once with the matching result or end it with a readable error after its timeout. |

#### SwRS-TRUST-017

| | Title | Statement |
| --- | --- | --- |
| Old | A restricted-reads preview shows the images of its folders | When a preview with restricted reads shows an image file, the extension SHALL load it from the folder of the document, and from the workspace folder unless that folder is broad, granting the webview those folders as local resource roots. |
| New | A restricted-reads preview shows the images of its folders | When a preview with restricted reads shows an image, Markdown OKF Studio SHALL load it from the folder of the document and from the workspace folder unless that folder is broad, and grant the webview those folders as local resource roots. |

#### SwRS-TRUST-018

| | Title | Statement |
| --- | --- | --- |
| Old | A standalone page holds all it runs as inline text under its own policy | When the asset resolver of a preview asks for inline bundles, the Studio SHALL build a page that names no bundle file by URL, takes each file it runs or styles itself with as text in a script or style element carrying the page's nonce, and carries, as its status pages do, a Content-Security-Policy that names no host source. |
| New | A standalone page holds all it runs as inline text under its policy | When the asset resolver of a preview asks for inline bundles, Markdown OKF Studio SHALL build a page that names no bundle file by URL, holds each script and style as inline text carrying the page nonce, and carries a policy that names no host source. |

#### SwRS-TRUST-019

| | Title | Statement |
| --- | --- | --- |
| Old | A framed page talks to its parent frame only | When the preview page runs where no webview API exists, the page SHALL send its messages and its saved state to its parent frame in an envelope of its own channel, and SHALL take a host message from that parent frame only. |
| New | A framed page talks to its parent frame only | When the preview page runs where no webview API exists, the page SHALL send its messages and saved state to its parent frame in an envelope of its own channel, and take a host message from that parent frame only. |

#### SwRS-TRUST-020

| | Title | Statement |
| --- | --- | --- |
| Old | A repository's settings cannot turn on the Java engine, pick its program or widen the link roots | The extension SHALL read useJar, jarPath and allowOutsideWorkspaceLinks from the user settings only, count a workspace or folder bundleRoot or projectRoot only when it resolves inside a workspace folder, ignore every other repository value, and show a warning naming the setting in the status region of every preview of that workspace until the value is removed or fixed. |
| New | A repository's settings cannot enable Java or widen link roots | When a workspace or folder settings file sets the Java engine, its program or the outside-workspace links, Markdown OKF Studio SHALL ignore the value, confine a repository root to the workspace, and warn in the status region of every preview until the value is fixed. |

#### SwRS-TRUST-021

| | Title | Statement |
| --- | --- | --- |
| Old | The code the extension ships outside the preview page loads no network module and calls no network API | The code the extension ships outside the preview page SHALL load no network module and call no network API. |
| New | The shipped code outside the preview page uses no network | Where code the extension ships runs outside the preview page, Markdown OKF Studio SHALL load no network module and call no network API in it. |

#### SwRS-TRUST-022

| | Title | Statement |
| --- | --- | --- |
| Old | A document sanitized in chunks gives the same page as the same document sanitized whole | The sanitized page built from cached chunks SHALL be the same text as the page the whole-document sanitizer builds from the same rendered HTML, and any chunk that cannot be proven independent SHALL be sanitized with the whole page. |
| New | A document sanitized in chunks gives the same page as whole | When Markdown OKF Studio sanitizes a document from cached chunks, it SHALL give the same page text as the whole-document sanitizer, sanitizing with the whole page any chunk that cannot be proven independent. |

#### SwRS-TRUST-023

| | Title | Statement |
| --- | --- | --- |
| New | The host insertions keep their place in the page | When Markdown OKF Studio builds the page of a document, it SHALL keep each insertion of the host at its place in the page, so that an attribute value or a comment of the document cannot move it or carry markup out of its element. |

#### SwRS-TRUST-024

| | Title | Statement |
| --- | --- | --- |
| New | The sanitizer records each removal without alerting the reader | When the sanitizer removes or rewrites a part of a page, Markdown OKF Studio SHALL record it as a diagnostic with a code, a message and the value on the record of the page, without showing it in the status area of the preview. |

#### SwRS-TRUST-025

| | Title | Statement |
| --- | --- | --- |
| New | The page drops window messages from a foreign sender | When the page receives a window message event, it SHALL hand its value to the host message filter only if the event comes from the frame that hosts the page, a same-origin sender or the page itself, and drop any other. |

