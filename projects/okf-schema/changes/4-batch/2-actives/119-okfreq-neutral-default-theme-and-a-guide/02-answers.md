# Answers

## Decisions (2026-12-17, relayed by the Chief of Staff, the user's words translated)

- studio-share-Q33: "Yes, the default theme must be neutral." No warm tint; a host should override as few variables as possible; keep the `--okfreq-*` names. This changes the CR-118 decision that kept Studio's ink, link and focus colours.
- "You must write documentation on how to use these chunks, and mention it in a reference in the skill": human docs in `docs/source/` for the chunks, the manifest, the variables and classes, how a host embeds and overrides; the skill's `references/embedding.md` is routed from `SKILL.md`, complete and shipped.
- "Do that, then we do the official release": this CR is part of 0.20.0.
- Destination: running batch batch-02 ("everything before the release"), first of the three CRs.

## Facts (2026-12-17)

- On main 48d40f0 the defaults keep warm values: `--okfreq-ink:#2b2a27`, `--okfreq-link:#a14e32`, `--okfreq-focus:#b05a3c`, `--okfreq-area-apart:#78716c`. The backgrounds and greys are already neutral (bg #ffffff, paper #fafafa, soft #595959, line #d9d9d9, faint #cccccc, code-bg #f2f2f2, quote-bg #f5f5f5, alt #8c8c8c).
- Studio's trial on 48d40f0 (agent data): Studio sets eight variables on `.okfreq-report` and `.okfreq-report.search` (bg, paper, soft, line, faint, code-bg, quote-bg, alt) and gets 0 to 0.68% screenshot differences. With neutral ink, link and focus it will also set those three. Its dark settings must come after its cream block.
- `docs/source/reference/okfreq-report-formats.md`, `requirements-report.md`, `okfreq-cli.md` and the tutorial mention `--html-chunks`; no how-to guide covers an embedding. `skills/okfreq/references/embedding.md` (519 lines) exists and `SKILL.md` routes to it.

## Answers (2026-12-17, the user in this session)

- studio-share-Q36: B. Text black, links and focus ring dark grey #333. (Option A was near-black text with blue #1d4ed8 links and focus.) Following studio-share-Q33, every other warm default, such as the map apart colour, becomes neutral too.

## Answers to the spec-writer's questions (2026-12-17, the user in this session)

- studio-share-Q37 (path 1 colour): B. `--okfreq-p1` (`#a14e32`) becomes a neutral grey too: no warm default is left. It must stay clearly distinct from `--okfreq-alt` (`#8c8c8c`, dashed optional steps), for example a darker grey such as `#555555`, and keep the contrast the map needs. (Option A kept it terracotta as a colour with a meaning.)
- studio-share-Q38 (focus setting): A. This CR wires the focus ring to `--okfreq-focus` (no rule reads it today; the ring uses the scope colour `var(--okfreq-c)`), default `#333333`, so a host's focus setting applies (promised by studio-share-Q35).
- studio-share-Q39 (apart grey): A. Any neutral grey meeting the constraints (R = G = B, at least 4.5:1, distinct from the other greys); `#737373` on the light pages and a grey such as `#8f8f8f` in the Read the Docs dark mode are fine.

## Answers to the second spec-writer run (2026-12-17)

- studio-share-Q42 (the user): A. The focus ring of okf-schema's own site header and footer (`site.css`, outside `.okfreq-report`) also becomes `#333333`, so the whole page has one ring colour.
- Dark apart grey: the rule of studio-share-Q39 wins. `#8f8f8f` is too close to the dark optional-step grey `#8e8e8e`, so the coder picks a grey that meets every constraint, such as `#a6a6a6`. No new question: Q39 A already said "any neutral grey meeting the constraints".

## Approval (2026-12-17)

- neutral-theme-Q1 A: the user approved the Change Specification (`03-change-spec.md`, run 3)
  as written.
