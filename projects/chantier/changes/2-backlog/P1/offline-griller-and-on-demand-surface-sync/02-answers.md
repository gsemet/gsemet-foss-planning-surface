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
