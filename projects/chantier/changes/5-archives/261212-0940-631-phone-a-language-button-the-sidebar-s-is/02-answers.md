Short name: `phone-language`
Destination: batch-35, before the release
Spec critic: no

- phone-language-Q1: Same button and same behaviour as the desktop's (`data-lang`, the next language's name), reachable on a phone. The user asked for the button, nothing more. Settled by the Chief of Staff: where it sits is an implementation detail; the specification puts it in the phone's top bar (`.phonebar`), beside the project picker, so it never takes a bottom-bar slot. (The user is told in the PR.)
- phone-language-Q2: The `?lang=en|fr` address parameter keeps working, unchanged.
