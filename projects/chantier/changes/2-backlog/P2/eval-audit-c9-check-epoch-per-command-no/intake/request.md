# Eval audit C9: check --epoch per command, not once per shell call

One --epoch anywhere in a composed shell call satisfies audit check C9 for every command in it (evals/kit/audit.py). Check it per command. Split from foreman-skips-project-rules-and-audit-c9 on the user's word of 2026-12-08 ("Non, à part"). Making it stricter can fail runs that pass today.