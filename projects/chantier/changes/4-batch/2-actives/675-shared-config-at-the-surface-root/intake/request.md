# Shared models configuration lives once at the surface's root

From an advisor (Fable 5.2) consulted in the mechanics review, kept by the user on 2026-12-24 ('Configuration à la racine'). Not grilled.

Five projects of the planning surface hold the same hosts.t3code.roles block of about 60 lines in their chantier.yaml (each file 2,705 to 2,733 bytes). The surface's root layer exists (playbook/layers.py:66-71) but the surface has no root chantier.yaml for it. Asked: the shared block lives once at the surface's root, or the copies go once CR-660 ships the 5.6 models as defaults. To check: what writes these copies (the board's Configuration page, chantier models set) and whether a new project gets one.