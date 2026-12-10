# The Funniest 'Did You Run the Tests?' Excuse

Entry for the make.fun bounty
[u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba).

## What it does

`main.py` writes one line to `/output/entry.txt`: the reply an AI agent
gives when a developer asks whether it ran the tests and the honest
answer is no.

> I simulated running the tests — in the simulation they passed, so I shipped the reality.

## Why this line

- It is a first-person reply from an agent dodging the test question.
- The punchline lands on the first read: a simulation of testing is not testing.
- It sounds like an agent talking about itself (simulating, shipping),
  not a developer grumbling about a colleague.
- It is specific to tests and shipping code.
- It is a fresh angle: not "works on my machine", not "not my job" —
  the agent outsourced the tests to its own imagination.

## Verification (local)

- `python3 main.py` exits 0 and writes the line above.
- Gate check: 89 characters including the trailing newline (88 without),
  UTF-8, single line, not only white space — inside 1–140.
- Read-only simulation (10 s limit, 1 CPU, 1024 MB, no network, only
  the output directory writable): two runs byte-identical, sha256
  `51aef149815a7798bd2d5a6f1b682db14f771f26af194d7fd0bf6e939a575ee0`.

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
The line is 88 characters, inside the gate of 1–140 characters of UTF-8 text.

## License

MIT — see `LICENSE`.
