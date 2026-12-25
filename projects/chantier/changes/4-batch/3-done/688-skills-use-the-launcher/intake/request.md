# The skills run the CLI through the launcher

From the Griller's review of chantier's mechanics, 2026-12-23, kept by the user (proposal A2). Not grilled.

The launcher skills/chantier/scripts/chantier.py ships since v0.19.0 (commit 68d5b791) and picks the mode (dev or plugin) itself. None of the skills uses it: skills/chantier, chief-of-staff, griller and configure each still carry the $CHANTIER paragraph of about 2.3 KB (griller/SKILL.md is 3,208 bytes in all), read at every session start, in every project.

Asked: the skills call the launcher and the paragraph goes. To check first: that the allow rule preflight's P10 names still matches the launcher's command, and what the dev-mode sync (sync-checkout.md, --sync) keeps in the skill.