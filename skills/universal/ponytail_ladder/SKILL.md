<!-- Inspired-by, not copied: original text written for Jason, adopted 2026-12-26 at his approval. Concept credited to DietrichGebert/ponytail ("laziest senior dev" YAGNI ladder), surfaced via Dustin's (d123d) public stack list (~/workspace/pstack-tests/dustin-stack.md). No upstream prose copied; upstream license was not in the local snapshots, so nothing was reproduced. Invoke-only. Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), and outward-facing actions need his explicit approval. Laziness never cuts validation, security, or those gates. -->

# Ponytail ladder

Before writing code, climb down this ladder and stop at the first rung that solves the actual problem. The best change is usually the one you don't make.

## The ladder

1. **Skip it.** Does this need to exist at all? If the requirement is speculative, hypothetical, or "might need later" — don't build it. Say so and stop.
2. **Reuse what's here.** Existing function, module, pattern, or dependency already in the codebase. Search before writing; a second implementation of the same thing is a bug farm.
3. **Standard library.** The language's stdlib before any new dependency. A new dependency is a permanent maintenance and supply-chain cost for a one-time convenience.
4. **Native platform.** What the OS, browser, database, or framework already does natively before hand-rolling it.
5. **One line / smallest diff.** If it must be written, write the minimum that passes: smallest surface, fewest files, no new abstraction for a single caller.
6. **Minimum viable change.** Only then build the thing — scoped to the stated problem, nothing adjacent "while you're in there."

## Rules

- Name the rung you stopped at and why the rungs above it didn't apply. One sentence each; if you can't, you skipped the ladder.
- No abstraction until the third real caller. No config option until someone needs the second value. No framework for one use.
- Deleting code beats adding it. If the fix is removing a special case, that's the fix.
- Prefer boring, readable code over clever code at the same size.

## Never cut, at any rung

- Input validation and error handling on real failure paths.
- Security checks, auth, permission gates, and secret handling.
- Tests for the behavior you changed, and verification that the change actually works.
- Jason's approval gates: merge authority, spending, sending, publishing, dispatch. "Lazy" is about code size, never about skipping approval.
- Correctness for the stated requirement. Minimum means minimum that fully solves it, not a partial solve dressed as simplicity.

If the smallest change would be fragile, insecure, or wrong, climb back up and say why — that trade-off is Jason's call when it's material.
