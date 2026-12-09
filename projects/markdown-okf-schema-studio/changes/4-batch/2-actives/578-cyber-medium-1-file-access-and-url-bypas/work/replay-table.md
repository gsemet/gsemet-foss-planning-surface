# CR-578 Evidence 0: replay of the page-splice vectors (spec section 1, step 1)

Replayed at `main` 0269b5f0 (the parent commit, before any change), with parse5 8.1.1 from the lock
file (`just dev` ran; `node_modules/parse5/package.json` says 8.1.1). Path of each vector:
`renderPreviewDocument` (built-in PlantUML engine), then `buildPreviewWebviewHtml` with the scroll
context on, then `setPreviewStatus`, then parse5. A vector "reaches the page" when the parsed result
has an `img` element, or when one of the four host insertions is not at its place. The scripts are
in `work/scratch/replay.cjs` (run with `node --import ./scripts/register-myst-patches.mjs`).

| # | Vector (a Markdown file, as written) | `img` element | Style last in head | Toolbar first in body (status above it) | Runtime scripts last in body | Reaches the page |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `<meta name="a" content="</head><img src=x>">` then a heading | 0 | yes, one | yes | yes | no |
| 2 | `<meta name="a" content="<body><img src=x>">` | 0 | yes, one | yes | yes | no |
| 3 | `<meta name="a" content="</body><img src=x>">` | 0 | yes, one | yes | yes | no |
| 4 | first line `<!-- </head><img src=x> -->` | 0 | yes, one | yes | yes | no |
| 5 | first line `<!-- <body><img src=x> -->` | 0 | yes, one | yes | yes | no |
| 6 | last line `<!-- </body><img src=x> -->` (trailing comment) | 0 | yes, one | yes | yes | no |
| E1 | extra: `<a title="</body><img src=x>">x</a>` | 0 | yes, one | yes | yes | no |
| E2 | extra: `<span title="<body><img src=x>">x</span>` | 0 | yes, one | yes | yes | no |
| E3 | extra: `<a title="</head><img src=x>">x</a>` | 0 | yes, one | yes | yes | no |
| E4 | extra: inline `text <!-- </body><img src=x> --> more` | 0 | yes, one | yes | yes | no |
| E5 | extra: a multi-line comment holding `</body><img src=x>` | 0 | yes, one | yes | yes | no |

Why none reaches the page (observed, not assumed):

- The Markdown renderer drops a raw `<meta>` (alone on a line, inline or inside a `<div>`) before the
  sanitizer sees it: the rendered fragment of vectors 1 to 3 is the heading only. A raw `<title>` is
  dropped the same way.
- It turns every HTML comment (block, inline, multi-line, in a `<details>`) into a comment chip whose
  text is escaped (`&#x3C;/body>`); a comment inside an SVG or a raw table is dropped. So no raw
  comment reaches the sanitizer, and the body never holds one.
- The document's content only ever lands inside `<main>`, in the body; the head holds only the
  host's own elements.
- parse5 8.1.1 serializes `<` and `>` of an attribute value as `&lt;` and `&gt;` (E1 to E3 give
  `title="&lt;/body&gt;&lt;img src=x&gt;"`), so no attribute value can hold a fake tag.

Side observation, a hand-made page (not the shipped pipeline; `work/scratch/hand.cjs`): the sanitizer
keeps comments and `<meta>` elements it is given. With a head holding two comments with `</head>` and
`<body>` and a trailing comment with `</body>`, the host's style, toolbar and status land inside those
comments (the first `</head>` and `<body>` of the text), and the runtime scripts too. No live element
came out (the parsed page has no `img`), because the text spliced in sits inside the comment and the
status text is escaped. This is not reachable from a document today (see above), so it is not a
vulnerability of the shipped build; the guard tests of section 9 would catch a change of the Markdown
renderer, of the sanitizer or of parse5 that makes it reachable.

**Result: no vector reaches the page. Step 2a applies**: no `htmlTagScan.ts`, the four splices
unchanged except `setPreviewStatus` (section 2); the end-to-end guards of
`trustReq.pageBuild.requirements.test.ts` and the TRUST-011 scenario S3 are kept.
