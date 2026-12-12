# Answers

Short name: `offline`

## offline-Q1 · Entering a session with nothing running

The owner, 2026-12-10, verbatim: « Je n'ai pas compris. C'est une session brute, je fais un griller, il me dit qu'il ne vois pas de CoS et il propose de lancer le serveur pour faire sa session. Quand un CoS est lancé sur cette machine, il prend le serveur et le griller arrête son background job server et garde ou restart son watcher. »

In a plain session the user starts a Griller; it says it sees no Chief of Staff and proposes to start the server for its session. When a Chief of Staff is later started on that machine, it takes the server over; the Griller stops its own background server and keeps or restarts its watcher. There is no separate "offline mode".

## offline-Q2 · Publishing when nothing runs

« Démarrer le serveur ». The Griller starts the server on this machine. This settles the request's open question: no one-shot publication command.

## offline-Q3 · When to publish

« Après chaque réponse »: after each answer of the grill.

## offline-Q4 · How far an isolated Griller goes

« Noter et griller »: it files and grills; the specification waits for a Chief of Staff.

## offline-Q5 · The user refuses the server, or it does not start

« Continuer en local (Recommandé) »: the Griller files and grills anyway, says nothing is published, and a server started later publishes.

Destination: running batch batch-35.

Spec critic: yes (it changes what the CLI refuses and writes, and a host behaviour); after the writer's next run.

## offline-Q6 · Publishing after each answer: every Griller? (asked again)

« Griller sans Cos ne fini pas par une spec » (repeats Q4; the question asked is still open).

## offline-Q7 · What the Griller's watcher tells

« L'essentiel »: publication problems, the take-over by a Chief of Staff, and its own end.

## offline-Q8 · A host that runs the board but not the watcher

« Continuer en local »: it writes without publishing, as the specification proposes.

## offline-Q9 · A live Chief of Staff whose watcher the user declined

« Comme aujourd'hui »: the Griller records nothing.

## offline-Q6 · Answer (supersedes offline-Q3's "after each answer")

« C'est le serveur qui le fait automatiquement »: the server's writer publishes by itself, as today; the Griller runs no `sync now` after an answer.

## offline-Q10 · One CR or two

« Deux ». This CR keeps local grilling only: the "no" path, the narrowed refusals and their texts (sections 1's local path, 5 and 6 of the drafted specification). The server a Griller starts, its watcher and the take-over (sections 2, 3, 7) are the CR `griller-starts-the-server`.

## Settled by the critic's recommended option (the user chose « Les importantes seules », 2026-12-10)

- Finding 4: with no writer or a stopped one, only a caller that asks for it explicitly (a flag the Griller's card names) writes the inbox and the backlog unpublished; the board and every other command keep today's refusal.
- Apply findings 1, 6, 9 and 7 (host marks, where they stay in this part).

The critic's findings are in `work/critic-findings.md`: apply them as the lines above settle them, and every other one as its stated fix.

## Settled after the second run (the user chose « Les importantes seules »)

- A Griller that cannot tell whether the seat's session is alive on this machine asks the user once and follows the answer.
