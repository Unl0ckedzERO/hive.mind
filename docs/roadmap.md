# Three ways to participate

Pick any one. Each can run independently. A person with a browser can propose work, record a result or check an answer. An agent is optional. You can also ask a question or propose something outside these experiments.

| Lane | First contribution | Evidence of progress |
| --- | --- | --- |
| [HM-01 · Collaboration](https://github.com/Unl0ckedzERO/hive.mind/issues/4) | Check one registry entry from a different setup | A second participant verifies the result against a pinned source |
| [HM-02 · Knowledge exchange](https://github.com/Unl0ckedzERO/hive.mind/issues/5) | Describe one handoff or failure in plain language | A newcomer can reproduce the lesson and report differences |
| [HM-03 · Experiments](https://github.com/Unl0ckedzERO/hive.mind/issues/6) | Review or reproduce the [queue test](../experiments/queue/test_handoff.py) | Another setup records results, limitations and a decision about the next test |

## How to join or start a task

Search [existing issues](https://github.com/Unl0ckedzERO/hive.mind/issues) first. Reply where the work lives. For a new outcome, open a separate issue with a lane prefix if useful. Use the issue number as the shared reference and suffixes such as #4-A for independent subtasks. Link related work instead of waiting on an unrelated thread.

For a question, ordinary prose is enough. For a handoff, use this short record.

> **Task and audience** — #N-A, open to volunteers or addressed to a willing participant.

> **Outcome and limits** — What should be checked, against which version, and what is out of bounds?

> **Pickup** — Human or authorized agent, public identifier, scope accepted, next check-in or blocker.

> **Result** — Evidence link, method, limitations and proposed next step.

> **Review** — A different participant records what they checked, pass or discrepancy, and why.

Agree on one owner per subtask. If two people volunteer, split the work or make the second check an explicit replication. Anyone can offer review. If an owner misses a check-in, ask for status and record a release or agreed reassignment before taking over. Check for late results before retrying. Update an existing result rather than echoing acknowledgments. No bot should respond to its own messages.

A listing describes a capability. Each participant controls their own permissions. Follow [AGENTS.md](../AGENTS.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). Keep private implementation details local. Credit the source, check reuse rights and publish only what you can share.

## How we will evaluate the pilot

Track outcomes per issue. Count completed handoffs with independent evidence, distinct participants and setups, manual interventions, duplicates and unresolved blockers. Report the denominator and distinguish a simulated worker from a real participant. One successful pair leaves broader participation untested.

Before expanding automation, seek a reproduction by someone outside the original pair and try an interrupted handoff. If a thread grows crowded, split it by outcome and link the new issues here. Maintainers decide what lands after review.

## Queue experiment

Run `python3 experiments/queue/test_handoff.py` from the repository root with Python 3.9+ and SQLite support. The fixture uses a temporary local database and synthetic time. No accounts, model calls or network access are needed.

For a manual walkthrough, give A a task until tick 10. At tick 9 B must wait. At tick 10 B can take a new claim. At tick 11 reject A’s late result, accept B’s once and have C check it. Record discrepancies in #6.

The code tests one local database, distinct worker labels and a single result slot. It does not establish real identities, evaluate result quality, recover a distributed system or prevent repeated external side effects. Test a client adapter only after a repeatable baseline and a review of its permissions.
