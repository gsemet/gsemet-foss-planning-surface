# CR-573: before and after

Before: the base, 6152bb78360644cb838daf26f8c6c24393915daa (`git archive 6152bb78` into a temporary folder). After: the head, b203573d6e4106cf16fcbd825a102b4744a089e4 (the worktree).

| pair | shows | reproduce |
| --- | --- | --- |
| before-after.txt | J14 and C9 as `claude_checks` reports them, on prepared one-command steering transcripts, foreman and direct mode | `python -B probe.py <base>/evals/kit <worktree>/evals/kit <temp dir>` |
| run8.txt | J14 and C9 on the shell commands of run 8's Foreman transcript (id 484b5b39), counts only | `python -B run8.py <base>/evals/kit <worktree>/evals/kit <transcript>` |
| extra.txt | head only: use shapes, body shapes, and a robustness pass over local transcripts (counts only) | `python -B extra.py <worktree>/evals/kit <transcripts root>` |
| gaps.txt | head only: the description's other statements and known gaps | `python -B gaps.py <worktree>/evals/kit` |

No image: the change has no UI.
