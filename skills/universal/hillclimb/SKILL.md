<!-- Source: pstack v0.15.51 by Lauren Tan (canonical cursor/plugins/pstack, skills/poteto-mode/playbooks/hillclimb.md; harness-adapted mirror backnotprop/pstack, cloned Dec 26, 2026), MIT License, Copyright (c) 2026 Lauren Tan. Adopted 2026-12-26 at Jason's approval (deferred-skill trial, ~/workspace/pstack-tests/REPORT.md; poteto-mode itself NOT adopted). Invoke-only. Adaptations: playbook adapted to a standalone skill; model tiering per attempt (cheap model for scoped attempts, frontier model for hypothesis generation, replacing the upstream frontier-model-per-attempt default); performance mantras and principle references inlined as summaries; benchmark-checklist and show-me-your-work references repointed to the local benchmark_checklist and show_me_your_work skills; commit/PR steps bounded by Jason's per-repo authority (draft PR at most, never merged by this skill); unattended running only inside a run Jason approved, bounded by the stop predicate and any cost cap he set; reverts limited to the attempt's own diff (never a destructive reset of pre-existing work). Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), and outward-facing actions need his explicit approval. -->

# Hillclimb

Use for sustained, iterative improvement of one measurable thing against a target. A one-off fix is a bug fix or a perf issue, not this loop. Invoke-only.

**You own the metric and the experiment's integrity. Supervise and review. Delegate the attempts.**

Core discipline: one change, one measurement, keep or revert. Never stack untested changes, and never claim a win from code inspection. Verify against the real artifact: the measured number and the gate result, not a proxy or a self-report.

## Model tiering

Attempts are small, scoped diffs, so tier the models instead of running everything at the top:

- **Hypothesis generation and plateau pivots: frontier model.** Naming the mechanism, ordering the queue, and rethinking the category on a stall are where reasoning quality pays.
- **Each attempt: the cheapest model adequate for the scoped diff**, with a tight scope and the frozen harness command. Escalate an attempt's tier only when the diff is genuinely hard, not by default.
- **Measurement, gating, and logging: deterministic scripts where possible**, no model at all. The coordinator reviews each diff and verdict rather than typing it, which also keeps bulk output out of the main context.

State the tiering and the expected cost per iteration up front. If Jason set a cost or iteration cap, it binds the loop alongside the stop predicate.

## The loop

1. **Ground the workload and architecture before choosing the metric.** Trace the target, name the realistic workload dimensions that can move the result (data size, history, state, concurrency), and select a case that reproduces the user's complaint. If no case reproduces it, fix the repro instead of hillclimbing. Then fix one metric, the direction that counts as better, and a checkable stop predicate that pairs a target with a floor on attempts so a lucky early win can't end the run (the example "at least 50% better than baseline and at least 10 iterations" is this shape). Use Jason's numbers when given, otherwise agree them with him before iterating.
2. **Build the measurement harness, prove its sensitivity, then freeze it.** Build the tool that measures instead of measuring by hand; the harness is the artifact a reviewer can rerun. Run contrasting realistic workloads and confirm the target case reproduces the symptom while easier cases separate as expected. If the harness cannot distinguish them, revise the workload or metric. Vet the harness with the local `benchmark_checklist` skill (`~/workspace/custom-skills/benchmark_checklist/`) before you freeze it, and make it print its error count and a count of the work done. Once frozen, one repeatable command emits the metric, sampled enough to clear the noise (median of N, not a single run). Record the baseline metric and a green run of the regression gate (the tests that must keep passing) before any change. Changing the frozen harness mid-run invalidates comparisons; if it must change, re-baseline and log why.
3. **Open the decision log** via the local `show_me_your_work` skill (`~/workspace/custom-skills/show_me_your_work/`). One row per attempt: id, hypothesis, change, before, after, delta, tests, verdict (kept or reverted), note. Read it before each attempt so rejected ideas are not retried blind. Keep it out of the tree (gitignored or in the run's workspace) unless a reviewer needs the trail committed, and then only within granted authority. The coordinator is the log's single writer; parallel attempts report rows back instead of writing concurrently.
4. **Ground each hypothesis in the architecture model from step 1**, so it names a specific mechanism ("defer X off the boot path because it blocks first paint"), not "try memoizing something". For a perf metric, order hypotheses by the performance mantras, cheapest first, borrowing only their order and not any stop rule attached to them elsewhere:
   1. Don't do it. Stop work whose result nothing uses rather than cheapening it.
   2. Do it, but don't do it again.
   3. Do it less.
   4. Do it later.
   5. Do it when they're not looking.
   6. Do it concurrently.
   7. Do it cheaper.
5. **Loop, one hypothesis per iteration:**
   - Hand the change to a subagent on the cheap tier (see Model tiering) with a tight scope: the hypothesis, the files in bounds, the frozen harness command, the gate command. Supervise and review the diff rather than typing it. When several independent hypotheses are live, fan them to parallel subagents, each in its own isolated worktree or directory so no two attempts share mutable state; merge results only where they are read, one verdict at a time.
   - Before the attempt touches anything, record the starting state (branch, commit, dirty files) so the attempt's own diff is separable from pre-existing work. Never revert, reset, or clean away changes the attempt did not make.
   - Measure before and after with the frozen harness, and run the regression gate.
   - Accept only when the metric moves past noise and the gate stays green. Otherwise revert the attempt's change in full. A tweak that "might help" is not kept.
   - One commit per accepted fix, staging only the files the attempt changed (`git add <files>`, never `-A`), and only where Jason's authority for that repo covers committing; otherwise leave accepted changes uncommitted on an isolated branch or in the workspace and say so. Log the row either way, kept or reverted.
   - Each iteration ends in a check before the next begins: sequence work into small units that each end in a verifiable state, and do not advance until the current one is decided. An unattended loop runs only inside a schedule or run Jason approved, stops at the predicate or cap, and never widens its own scope, spend, or permissions to keep going.
6. **Push past the first plateau.** On a stall, several rejects in a row, pivot category, combine near-misses, re-read the source, or try something more radical before concluding the hill is climbed; this is a frontier-model step. Correctness and simplicity outrank the number: revert a win that breaks behavior, and keep a simplification that holds the number, biasing toward deletion and the smallest change that solves the problem.
7. **Stop when the predicate is met**, or when the remaining ideas are marginal and not worth their cost. Don't relax the predicate to meet it, and don't quit while cheap untried hypotheses remain. If you are stuck, surface it instead of spinning.
8. **Hand off the accepted commits** stacked in the order they landed. Open a draft PR only within the authority Jason granted for that repo; this skill never merges, and merging stays his call or a separately granted scoped authority. If no PR authority exists, report the branch and commits for his decision.

Guardrail notes: a hillclimb metric never authorizes live trading, real-money spend, sending, publishing, or dispatch to move the number. Simulated/paper measurement only where that is the standing bound. If improving the metric would require any of those, stop and surface it as Jason's decision.

**Reply:** the metric and target, baseline to final with the percent delta, iterations run (kept vs reverted), each accepted fix on one line, the decision log path, model tiers used and cost if known, and the best idea you would try next if pushed further.
