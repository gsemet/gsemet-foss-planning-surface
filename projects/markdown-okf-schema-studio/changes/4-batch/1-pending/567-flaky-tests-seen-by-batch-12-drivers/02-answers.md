# Answers

Owner, 2026-12-07: "Ok pour les 2 items de l'inbox, traite les dans le batch".

Chief of Staff, scope:
1. First priority: `trust-001-s1-restricted-edit` ("the file does not hold the edit", run 47708805986 at 0210e91). Find out with evidence whether it is a product bug or a test fault; a product bug is fixed here, never hidden behind a test wait.
2. Leave out `checkbox-toggle` (CR-564) and `readerScrollInChromium` (CR-560), already in the batch.
3. The others (`preview-editing`, `stock-coexistence`, clip-kit `makeRepository` EPERM on Windows, `commentInContainerInChromium` image timeout): fix those whose cause can be shown from logs or code; for the rest add failure diagnostics only, and say so.

Chief of Staff, on the writer's questions:
4. Proof for a real fix: the targeted test repeated at least 20 times (locally or with `just ci-stress` where the test is in its plan), plus one green heavy run on the branch.
5. The stem index walking the top folders of `/tmp` is out of scope here; it goes to the inbox as its own item.
