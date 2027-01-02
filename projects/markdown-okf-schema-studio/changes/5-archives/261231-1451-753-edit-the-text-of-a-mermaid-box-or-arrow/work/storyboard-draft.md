---
title: Feature clip edit-mermaid-text
status: draft
date: 2026-12-30
---

# Feature clip: edit-mermaid-text

One continuous shot in one VS Code window, Studio alone in reading mode at full width (so that the
diagram reads at 960 px). **The agent is scripted.** No real AI agent runs in the take: the scenario
writes the Markdown file on disk, the way an external agent would.

Trial pictures are not taken yet: they need the built extension, and follow before the take.

## Clip

| Field | Content |
| --- | --- |
| Length | 18 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 15 fps |
| Outputs | silent, loops; MP4, WebM, GIF 960 px |
| Cards | none |
| Logo | top right |
| Stage | `order.md`: a heading and one Mermaid flowchart, left to right, of an order: "Cart" to "Check order" to "Check and pay" to "Payment OK?" (arrows "paid" and "refused"), "Prepare parcel", "Ship", "Notify buyer", "Cancel order". About 8 boxes and 8 arrows, 4 of them labelled. |

Why more than 12 s: the clip shows two ways of changing a diagram, one through a comment with an
agent's answer and one by direct edit.

## 1. A loaded diagram

| Field | Content |
| --- | --- |
| Time | 0.0 to 3.0 s |
| Shot *(filmed)* | The diagram, whole and readable, no pointer action yet. |
| Text 1 *(on screen)* | A diagram in your **Markdown** file |

## 2. A structural change, by comment

| Field | Content |
| --- | --- |
| Time | 3.0 to 11.0 s |
| Shot *(filmed)* | The pointer clicks the box "Check and pay", then **Comment**, types "Split this into two steps: check stock, then pay." and saves. The scripted agent writes the file: the box becomes "Check stock" then "Pay", the thread is gone, and the diagram is redrawn. |
| Text 2 *(on screen)* | **Comment** a box: the agent restructures it |
| Badge save *(on screen)* | Ctrl+Enter / ⌘Enter |

## 3. A text change, directly

| Field | Content |
| --- | --- |
| Time | 11.0 to 18.0 s |
| Shot *(filmed)* | The pointer double-clicks the box "Notify buyer"; the field opens over it; "Email the tracking link" replaces the text; **Enter**. The diagram is redrawn with the new text. |
| Text 3 *(on screen)* | **Double-click** to reword it yourself |
| Badge enter *(on screen)* | Enter / Enter |

Expected result, the scenario's check: `order.md` on disk holds "Check stock" and "Pay" in place of
"Check and pay", "Email the tracking link" in place of "Notify buyer", no comment marker or thread
block, and no other change to the diagram.

## Review notes

- Not filmed: editing an arrow label (the same gesture), Escape, a refusal.
- Alternative layout: the raw file on the left and Studio on the right, as in `comment-thread-in-file`.
  It shows the text changing in the file, but the diagram gets half the width.
