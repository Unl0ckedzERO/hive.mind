<!-- Source: pstack v0.15.51 by Lauren Tan (canonical cursor/plugins/pstack; harness-adapted mirror backnotprop/pstack, cloned Dec 26, 2026), MIT License, Copyright (c) 2026 Lauren Tan. Adopted 2026-12-26 at Jason's approval (cherry-pick; poteto-mode/setup-pstack/recall/reflect/benny/merge playbooks NOT adopted). Invoke-only. Adaptations: YAML frontmatter moved to skill.yaml. Benchmark-checklist link repointed to the adopted local skill. Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), and outward-facing actions need his explicit approval. -->

# Explain the Number

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, run the benchmark_checklist skill (~/workspace/custom-skills/benchmark_checklist/SKILL.md). For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.
