# Overlap cases on the okfreq use case maps (for the okfreq request)

Source: work/ci-51050749502.log, job viewer-graph, Linux CI at head 3df3e5e (okf-schema 0.20 site), test
"every use case map ... at 1280 px" and "... at 800 px" (the overlap clause, removed by round 3 of CR-660).
The two lists (1280 px and 800 px) are identical: 18 cases each.
Check used: text boxes widened by 5 % on each side; overlap over 0.5 px; "runs past the map" = text box outside the SVG by more than 0.5 px.

## 4 labels overlapping a state circle

| Page (StRS) | Label |
| --- | --- |
| editing/StRS-MDOKFSTUDIO-EDIT-015 | `SwRS-MDOKFSTUDIO-EDIT-118` |
| preview/StRS-MDOKFSTUDIO-PREVIEW-005 | `SwRS-MDOKFSTUDIO-PREVIEW-017` |
| tables/StRS-MDOKFSTUDIO-TABLE-001 | `SwRS-MDOKFSTUDIO-TABLE-021` |
| tables/StRS-MDOKFSTUDIO-TABLE-005 | `SwRS-MDOKFSTUDIO-TABLE-022` |

## 14 texts running past the map (12 pages)

| Page (StRS) | Text (first words of the line, as measured) |
| --- | --- |
| delivery/StRS-MDOKFSTUDIO-DELIV-007 | `and saves a new comment` |
| editing/StRS-MDOKFSTUDIO-EDIT-002 | `document in reading mode` |
| editing/StRS-MDOKFSTUDIO-EDIT-006 | `document has extra blank` |
| editing/StRS-MDOKFSTUDIO-EDIT-006 | `document where the blank` |
| editing/StRS-MDOKFSTUDIO-EDIT-011 | `A new preview opens with` |
| frontmatter/StRS-MDOKFSTUDIO-FM-003 | `The type of the document` |
| frontmatter/StRS-MDOKFSTUDIO-FM-006 | `The key has its new name` |
| preview/StRS-MDOKFSTUDIO-PREVIEW-003 | `The preview shows a good` |
| preview/StRS-MDOKFSTUDIO-PREVIEW-006 | `A document opens in read` |
| preview/StRS-MDOKFSTUDIO-PREVIEW-012 | `The preview page has the` |
| review/StRS-MDOKFSTUDIO-REVIEW-003 | `A document is renamed or` |
| review/StRS-MDOKFSTUDIO-REVIEW-004 | `A document holds an HTML` |
| tables/StRS-MDOKFSTUDIO-TABLE-002 | `mode with a handle above` |
| trust/StRS-MDOKFSTUDIO-TRUST-004 | `The page sends a message` |

Note: with Windows fonts only EDIT-015 shows (`SwRS-MDOKFSTUDIO-EDIT-118` over a state circle by 1.2 px); the other 17 cases are Linux fonts only.
